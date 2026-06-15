"""Unit tests for AsyncTemplateMethod ABC — async variant."""

from __future__ import annotations

from typing import Any

import pytest

from aethon_template_pattern import AsyncTemplateMethod


class AsyncRecordingTemplate(AsyncTemplateMethod):
    """Concrete async implementation that records call order for verification."""

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.teardown_error: BaseException | None = "UNSET"  # type: ignore[assignment]

    async def setup(self, ctx: dict[str, Any]) -> None:
        self.calls.append("setup")
        ctx["setup_done"] = True

    async def execute(self, ctx: dict[str, Any]) -> Any:
        self.calls.append("execute")
        return ctx.get("return_value", "default_result")

    async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
        self.calls.append("teardown")
        self.teardown_error = error


class AsyncFailingExecuteTemplate(AsyncTemplateMethod):
    """Async template whose execute raises RuntimeError."""

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.teardown_error: BaseException | None = "UNSET"  # type: ignore[assignment]

    async def setup(self, ctx: dict[str, Any]) -> None:
        self.calls.append("setup")

    async def execute(self, ctx: dict[str, Any]) -> Any:
        self.calls.append("execute")
        raise RuntimeError("execute failed")

    async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
        self.calls.append("teardown")
        self.teardown_error = error


class TestAsyncTemplateMethodSequence:
    """Test 1: full sequence order — setup, execute, teardown called in order."""

    @pytest.mark.asyncio
    async def test_calls_in_order(self) -> None:
        t = AsyncRecordingTemplate()
        await t()
        assert t.calls == ["setup", "execute", "teardown"]


class TestAsyncTeardownOnError:
    """Test 2: teardown is called even when execute raises."""

    @pytest.mark.asyncio
    async def test_teardown_called_on_execute_error(self) -> None:
        t = AsyncFailingExecuteTemplate()
        with pytest.raises(RuntimeError, match="execute failed"):
            await t()
        assert "teardown" in t.calls
        assert t.calls == ["setup", "execute", "teardown"]


class TestAsyncErrorPropagation:
    """Test 3: the original exception from execute propagates after teardown."""

    @pytest.mark.asyncio
    async def test_exception_propagates(self) -> None:
        t = AsyncFailingExecuteTemplate()
        with pytest.raises(RuntimeError, match="execute failed"):
            await t()
        assert isinstance(t.teardown_error, RuntimeError)
        assert str(t.teardown_error) == "execute failed"


class TestAsyncReturnValue:
    """Test 4: return value from execute is forwarded by __call__."""

    @pytest.mark.asyncio
    async def test_return_value_forwarded(self) -> None:
        t = AsyncRecordingTemplate()
        result = await t({"return_value": 42})
        assert result == 42

    @pytest.mark.asyncio
    async def test_default_return_value(self) -> None:
        t = AsyncRecordingTemplate()
        result = await t()
        assert result == "default_result"


class TestAsyncDefaultCtx:
    """Test 5: calling with no ctx creates an empty dict."""

    @pytest.mark.asyncio
    async def test_none_ctx_becomes_empty_dict(self) -> None:
        t = AsyncRecordingTemplate()
        await t()
        assert t.calls == ["setup", "execute", "teardown"]


class TestAsyncCtxSharing:
    """Test 6: ctx is shared across setup, execute, and teardown."""

    @pytest.mark.asyncio
    async def test_ctx_visible_across_steps(self) -> None:

        class SharedCtxAsyncTemplate(AsyncTemplateMethod):
            def __init__(self) -> None:
                self.ctx_snapshots: list[dict[str, Any]] = []

            async def setup(self, ctx: dict[str, Any]) -> None:
                ctx["from_setup"] = True
                self.ctx_snapshots.append(dict(ctx))

            async def execute(self, ctx: dict[str, Any]) -> Any:
                assert ctx["from_setup"] is True
                ctx["from_execute"] = True
                self.ctx_snapshots.append(dict(ctx))
                return None

            async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                assert ctx["from_setup"] is True
                assert ctx["from_execute"] is True
                ctx["from_teardown"] = True
                self.ctx_snapshots.append(dict(ctx))

        t = SharedCtxAsyncTemplate()
        await t()
        assert len(t.ctx_snapshots) == 3
        assert "from_setup" in t.ctx_snapshots[0]
        assert "from_execute" in t.ctx_snapshots[1]
        assert "from_teardown" in t.ctx_snapshots[2]


class TestAsyncSubclassCannotSkipSteps:
    """Test 7: a subclass that does not implement all methods cannot be instantiated."""

    def test_missing_setup_raises_type_error(self) -> None:
        class IncompleteAsyncTemplate(AsyncTemplateMethod):  # type: ignore[abstract]
            async def execute(self, ctx: dict[str, Any]) -> Any:
                return None

            async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                pass

        with pytest.raises(TypeError):
            IncompleteAsyncTemplate()  # type: ignore[abstract]

    def test_missing_execute_raises_type_error(self) -> None:
        class IncompleteAsyncTemplate(AsyncTemplateMethod):  # type: ignore[abstract]
            async def setup(self, ctx: dict[str, Any]) -> None:
                pass

            async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                pass

        with pytest.raises(TypeError):
            IncompleteAsyncTemplate()  # type: ignore[abstract]

    def test_missing_teardown_raises_type_error(self) -> None:
        class IncompleteAsyncTemplate(AsyncTemplateMethod):  # type: ignore[abstract]
            async def setup(self, ctx: dict[str, Any]) -> None:
                pass

            async def execute(self, ctx: dict[str, Any]) -> Any:
                return None

        with pytest.raises(TypeError):
            IncompleteAsyncTemplate()  # type: ignore[abstract]


class TestAsyncTeardownReceivesNoneOnSuccess:
    """Test 8: teardown receives error=None when execute succeeds."""

    @pytest.mark.asyncio
    async def test_teardown_error_is_none_on_success(self) -> None:
        t = AsyncRecordingTemplate()
        await t()
        assert t.teardown_error is None


class TestAsyncSetupRaises:
    """Test 9: when setup raises, teardown is NOT called (no resources to clean)."""

    @pytest.mark.asyncio
    async def test_teardown_not_called_on_setup_error(self) -> None:
        class FailingSetupAsyncTemplate(AsyncTemplateMethod):
            def __init__(self) -> None:
                self.calls: list[str] = []

            async def setup(self, ctx: dict[str, Any]) -> None:
                self.calls.append("setup")
                raise RuntimeError("setup failed")

            async def execute(self, ctx: dict[str, Any]) -> Any:
                self.calls.append("execute")
                return None

            async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                self.calls.append("teardown")

        t = FailingSetupAsyncTemplate()
        with pytest.raises(RuntimeError, match="setup failed"):
            await t()
        assert t.calls == ["setup"]
        assert "teardown" not in t.calls
        assert "execute" not in t.calls


class TestAsyncTeardownRaises:
    """Test 10: when teardown raises and execute succeeded, teardown exception propagates."""

    @pytest.mark.asyncio
    async def test_teardown_exception_propagates_on_success(self) -> None:
        class FailingTeardownAsyncTemplate(AsyncTemplateMethod):
            def __init__(self) -> None:
                self.calls: list[str] = []

            async def setup(self, ctx: dict[str, Any]) -> None:
                self.calls.append("setup")

            async def execute(self, ctx: dict[str, Any]) -> Any:
                self.calls.append("execute")
                return "ok"

            async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                self.calls.append("teardown")
                raise RuntimeError("teardown failed")

        t = FailingTeardownAsyncTemplate()
        with pytest.raises(RuntimeError, match="teardown failed"):
            await t()
        assert t.calls == ["setup", "execute", "teardown"]

    @pytest.mark.asyncio
    async def test_both_raise_teardown_wins(self) -> None:
        """When both execute and teardown raise, teardown exception propagates;
        execute exception is available via __context__."""

        class BothFailAsyncTemplate(AsyncTemplateMethod):
            def __init__(self) -> None:
                self.calls: list[str] = []

            async def setup(self, ctx: dict[str, Any]) -> None:
                self.calls.append("setup")

            async def execute(self, ctx: dict[str, Any]) -> Any:
                self.calls.append("execute")
                raise ValueError("execute failed")

            async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                self.calls.append("teardown")
                raise RuntimeError("teardown failed")

        t = BothFailAsyncTemplate()
        with pytest.raises(RuntimeError, match="teardown failed") as exc_info:
            await t()
        assert t.calls == ["setup", "execute", "teardown"]
        assert isinstance(exc_info.value.__context__, ValueError)
        assert str(exc_info.value.__context__) == "execute failed"
