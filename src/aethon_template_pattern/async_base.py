"""Template Method pattern — async ABC with setup/execute/teardown guarantee."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class AsyncTemplateMethod(ABC):
    """Async variant of the Template Method pattern.

    Subclasses implement ``setup``, ``execute``, and ``teardown`` as
    coroutines. The ``__call__`` coroutine enforces the sequence::

        await setup(ctx) -> await execute(ctx) -> await teardown(ctx, error=None)

    If ``execute`` raises, ``teardown`` is still awaited (try/finally)
    with the caught exception, and the exception is re-raised after
    teardown completes.
    """

    @abstractmethod
    async def setup(self, ctx: dict[str, Any]) -> None:
        """Prepare resources. Called before execute."""

    @abstractmethod
    async def execute(self, ctx: dict[str, Any]) -> Any:
        """Run the core logic. Return value is forwarded by __call__."""

    @abstractmethod
    async def teardown(self, ctx: dict[str, Any], error: BaseException | None) -> None:
        """Clean up resources. Always called — even when execute raises.

        Parameters
        ----------
        ctx:
            The shared context dict.
        error:
            The exception raised by ``execute``, or ``None`` on success.
        """

    async def __call__(self, ctx: dict[str, Any] | None = None) -> Any:
        """Run the template: setup -> execute -> teardown (guaranteed).

        Parameters
        ----------
        ctx:
            Optional shared context dict. A new empty dict is created
            when ``None`` is passed.

        Returns
        -------
        The return value of ``execute``.

        Raises
        ------
        Any exception raised by ``execute`` — after teardown completes.
        """
        if ctx is None:
            ctx = {}

        await self.setup(ctx)
        error: BaseException | None = None
        try:
            result = await self.execute(ctx)
        except BaseException as exc:
            error = exc
            raise
        finally:
            await self.teardown(ctx, error)

        return result
