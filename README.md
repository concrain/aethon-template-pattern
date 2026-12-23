# aethon-template-pattern

A tiny, tested Template Method base class: `setup → execute → teardown`, with teardown guaranteed by `try/finally`. Sync and async.

![Python 3.13](https://img.shields.io/badge/python-3.13-blue) ![pixi](https://img.shields.io/badge/built%20with-pixi-yellow) ![coverage 100%](https://img.shields.io/badge/coverage-100%25-brightgreen) ![MIT](https://img.shields.io/badge/license-MIT-green)

## Why

Every operation that acquires something (a connection, a lock, a temp dir), does work, and must release it ends up re-implementing the same `try/finally` block, and sooner or later one of them forgets the `finally`. This package is that block, written once, with the error-path behaviour pinned down by tests.

## Install

```toml
# pixi.toml
[pypi-dependencies]
aethon-template-pattern = { path = "../template-pattern", editable = true }
```

Part of the [aethon sidecar family](https://github.com/concrain/aethon-chassis); the chassis README has a one-command bootstrap that clones every package into the expected layout. No runtime dependencies.

## Quick start

```python
from aethon_template_pattern import TemplateMethod

class Query(TemplateMethod):
    def setup(self, ctx):
        ctx["conn"] = open_connection()

    def execute(self, ctx):
        return ctx["conn"].query("SELECT 1")

    def teardown(self, ctx, error):
        ctx["conn"].close()

result = Query()()        # setup → execute → teardown, always
```

Async is the same contract with `await`:

```python
from aethon_template_pattern import AsyncTemplateMethod

class AsyncQuery(AsyncTemplateMethod):
    async def setup(self, ctx): ...
    async def execute(self, ctx): ...
    async def teardown(self, ctx, error): ...

result = await AsyncQuery()()
```

## How it works

```mermaid
flowchart LR
    call["op()"] --> setup --> execute
    execute -- ok --> td1["teardown(ctx, None)"] --> ret[return result]
    execute -- raises --> td2["teardown(ctx, error)"] --> rr[re-raise]
```

`ctx` is a plain dict created per call and handed to all three steps. `teardown` receives the exception from `execute` (or `None`) so it can decide what to clean up.

## Behaviour on errors

| Scenario | What happens |
|---|---|
| `execute` succeeds | `teardown(ctx, None)` runs, result is returned |
| `execute` raises | `teardown(ctx, error)` runs, then the exception is re-raised |
| `setup` raises | `teardown` is **not** called (nothing was set up); exception propagates |
| `teardown` raises after a successful `execute` | the teardown exception propagates |
| both `execute` and `teardown` raise | the teardown exception propagates; the original is on `__context__` |
| a step is not implemented | `TypeError` at instantiation, as with any ABC |

## API

| Symbol | Kind | Notes |
|---|---|---|
| `TemplateMethod` | ABC | `setup(ctx)`, `execute(ctx) -> T`, `teardown(ctx, error)`; call the instance to run |
| `AsyncTemplateMethod` | ABC | same three methods as coroutines; `await instance()` |

## Development

```bash
pixi install
pixi run test        # pytest, coverage gate
pixi run lint        # ruff
pixi run typecheck   # pyright
```

## License

MIT. See [LICENSE](LICENSE).
