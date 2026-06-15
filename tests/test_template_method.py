"""Unit tests for TemplateMethod ABC — sync variant."""

from __future__ import annotations

from typing import Any

import pytest

from aethon_template_pattern import TemplateMethod


class RecordingTemplate(TemplateMethod):
    """Concrete implementation that records call order for verification."""

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.teardown_error: BaseException | None = "UNSET"  # type: ignore[assignment]

    def setup(self, ctx: dict[str, Any]) -> None:
        self.calls.append("setup")
        ctx["setup_done"] = True

    def execute(self, ctx: dict[str, Any]) -> Any:
        self.calls.append("execute")
        return ctx.get("return_value", "default_result")

    def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
        self.calls.append("teardown")
        self.teardown_error = error


class FailingExecuteTemplate(TemplateMethod):
    """Template whose execute raises RuntimeError."""

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.teardown_error: BaseException | None = "UNSET"  # type: ignore[assignment]

    def setup(self, ctx: dict[str, Any]) -> None:
        self.calls.append("setup")

    def execute(self, ctx: dict[str, Any]) -> Any:
        self.calls.append("execute")
        raise RuntimeError("execute failed")

    def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
        self.calls.append("teardown")
        self.teardown_error = error


class TestTemplateMethodSequence:
    """Test 1: full sequence order — setup, execute, teardown called in order."""

    def test_calls_in_order(self) -> None:
        t = RecordingTemplate()
        t()
        assert t.calls == ["setup", "execute", "teardown"]


class TestTeardownOnError:
    """Test 2: teardown is called even when execute raises."""

    def test_teardown_called_on_execute_error(self) -> None:
        t = FailingExecuteTemplate()
        with pytest.raises(RuntimeError, match="execute failed"):
            t()
        assert "teardown" in t.calls
        assert t.calls == ["setup", "execute", "teardown"]


class TestErrorPropagation:
    """Test 3: the original exception from execute propagates after teardown."""

    def test_exception_propagates(self) -> None:
        t = FailingExecuteTemplate()
        with pytest.raises(RuntimeError, match="execute failed"):
            t()
        # Teardown received the error
        assert isinstance(t.teardown_error, RuntimeError)
        assert str(t.teardown_error) == "execute failed"


class TestReturnValue:
    """Test 4: return value from execute is forwarded by __call__."""

    def test_return_value_forwarded(self) -> None:
        t = RecordingTemplate()
        result = t({"return_value": 42})
        assert result == 42

    def test_default_return_value(self) -> None:
        t = RecordingTemplate()
        result = t()
        assert result == "default_result"


class TestDefaultCtx:
    """Test 5: calling with no ctx creates an empty dict."""

    def test_none_ctx_becomes_empty_dict(self) -> None:
        t = RecordingTemplate()
        t()
        # setup wrote to ctx — proves it got a dict
        assert t.calls == ["setup", "execute", "teardown"]


class TestCtxSharing:
    """Test 6: ctx is shared across setup, execute, and teardown."""

    def test_ctx_visible_across_steps(self) -> None:

        class SharedCtxTemplate(TemplateMethod):
            def __init__(self) -> None:
                self.ctx_snapshots: list[dict[str, Any]] = []

            def setup(self, ctx: dict[str, Any]) -> None:
                ctx["from_setup"] = True
                self.ctx_snapshots.append(dict(ctx))

            def execute(self, ctx: dict[str, Any]) -> Any:
                assert ctx["from_setup"] is True
                ctx["from_execute"] = True
                self.ctx_snapshots.append(dict(ctx))
                return None

            def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                assert ctx["from_setup"] is True
                assert ctx["from_execute"] is True
                ctx["from_teardown"] = True
                self.ctx_snapshots.append(dict(ctx))

        t = SharedCtxTemplate()
        t()
        assert len(t.ctx_snapshots) == 3
        assert "from_setup" in t.ctx_snapshots[0]
        assert "from_execute" in t.ctx_snapshots[1]
        assert "from_teardown" in t.ctx_snapshots[2]


class TestSubclassCannotSkipSteps:
    """Test 7: a subclass that does not implement all methods cannot be instantiated."""

    def test_missing_setup_raises_type_error(self) -> None:
        class IncompleteTemplate(TemplateMethod):  # type: ignore[abstract]
            def execute(self, ctx: dict[str, Any]) -> Any:
                return None

            def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                pass

        with pytest.raises(TypeError):
            IncompleteTemplate()  # type: ignore[abstract]

    def test_missing_execute_raises_type_error(self) -> None:
        class IncompleteTemplate(TemplateMethod):  # type: ignore[abstract]
            def setup(self, ctx: dict[str, Any]) -> None:
                pass

            def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                pass

        with pytest.raises(TypeError):
            IncompleteTemplate()  # type: ignore[abstract]

    def test_missing_teardown_raises_type_error(self) -> None:
        class IncompleteTemplate(TemplateMethod):  # type: ignore[abstract]
            def setup(self, ctx: dict[str, Any]) -> None:
                pass

            def execute(self, ctx: dict[str, Any]) -> Any:
                return None

        with pytest.raises(TypeError):
            IncompleteTemplate()  # type: ignore[abstract]


class TestTeardownReceivesNoneOnSuccess:
    """Test 8: teardown receives error=None when execute succeeds."""

    def test_teardown_error_is_none_on_success(self) -> None:
        t = RecordingTemplate()
        t()
        assert t.teardown_error is None


class TestSetupRaises:
    """Test 9: when setup raises, teardown is NOT called (no resources to clean)."""

    def test_teardown_not_called_on_setup_error(self) -> None:
        class FailingSetupTemplate(TemplateMethod):
            def __init__(self) -> None:
                self.calls: list[str] = []

            def setup(self, ctx: dict[str, Any]) -> None:
                self.calls.append("setup")
                raise RuntimeError("setup failed")

            def execute(self, ctx: dict[str, Any]) -> Any:
                self.calls.append("execute")
                return None

            def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                self.calls.append("teardown")

        t = FailingSetupTemplate()
        with pytest.raises(RuntimeError, match="setup failed"):
            t()
        assert t.calls == ["setup"]
        assert "teardown" not in t.calls
        assert "execute" not in t.calls


class TestTeardownRaises:
    """Test 10: when teardown raises and execute succeeded, teardown exception propagates."""

    def test_teardown_exception_propagates_on_success(self) -> None:
        class FailingTeardownTemplate(TemplateMethod):
            def __init__(self) -> None:
                self.calls: list[str] = []

            def setup(self, ctx: dict[str, Any]) -> None:
                self.calls.append("setup")

            def execute(self, ctx: dict[str, Any]) -> Any:
                self.calls.append("execute")
                return "ok"

            def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                self.calls.append("teardown")
                raise RuntimeError("teardown failed")

        t = FailingTeardownTemplate()
        with pytest.raises(RuntimeError, match="teardown failed"):
            t()
        assert t.calls == ["setup", "execute", "teardown"]

    def test_both_raise_teardown_wins(self) -> None:
        """When both execute and teardown raise, teardown exception propagates;
        execute exception is available via __context__."""

        class BothFailTemplate(TemplateMethod):
            def __init__(self) -> None:
                self.calls: list[str] = []

            def setup(self, ctx: dict[str, Any]) -> None:
                self.calls.append("setup")

            def execute(self, ctx: dict[str, Any]) -> Any:
                self.calls.append("execute")
                raise ValueError("execute failed")

            def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
                self.calls.append("teardown")
                raise RuntimeError("teardown failed")

        t = BothFailTemplate()
        with pytest.raises(RuntimeError, match="teardown failed") as exc_info:
            t()
        assert t.calls == ["setup", "execute", "teardown"]
        assert isinstance(exc_info.value.__context__, ValueError)
        assert str(exc_info.value.__context__) == "execute failed"
