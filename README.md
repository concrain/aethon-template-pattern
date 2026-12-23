---
module: infra/sidecar/template-pattern
type: library
owner: god-node
depends: []
consumers: [infra/sidecar/chassis]
related: [rules:rule:test-coverage-gates]
last-verified: 2026-12-21T12:12:36Z
---

# aethon-template-pattern

Template Method pattern -- ABC with setup/execute/teardown sequence and try/finally teardown guarantee.

## What breaks without this?

Any service that needs a structured lifecycle (setup resources, run logic, guarantee cleanup) must re-implement the try/finally boilerplate every time. This package provides the pattern once, tested, with both sync and async variants.

## Install

This package is part of the aethon sidecar family. Clone it beside the other packages with the one-command bootstrap in the [aethon-chassis README](https://github.com/concrain/aethon-chassis#workspace-layout), then add it to your `pixi.toml` as a path dependency:

```toml
[pypi-dependencies]
aethon-template-pattern = { path = "../template-pattern", editable = true }
```

Or take it through the chassis, which re-exports every sidecar from one install:

```toml
[pypi-dependencies]
aethon-chassis = { path = "../chassis", editable = true }
```

Source: https://github.com/concrain/aethon-template-pattern

## Public API

| Symbol | Type | Description |
|--------|------|-------------|
| `TemplateMethod` | ABC | Sync template method with setup/execute/teardown guarantee |
| `AsyncTemplateMethod` | ABC | Async variant with the same contract |

## Usage

```python
from aethon_template_pattern import TemplateMethod

class MyOperation(TemplateMethod):
    def setup(self, ctx):
        ctx["conn"] = open_connection()

    def execute(self, ctx):
        return ctx["conn"].query("SELECT 1")

    def teardown(self, ctx, error):
        ctx["conn"].close()

result = MyOperation()()  # setup -> execute -> teardown (guaranteed)
```

Async variant:

```python
from aethon_template_pattern import AsyncTemplateMethod

class MyAsyncOperation(AsyncTemplateMethod):
    async def setup(self, ctx):
        ctx["conn"] = await open_connection()

    async def execute(self, ctx):
        return await ctx["conn"].query("SELECT 1")

    async def teardown(self, ctx, error):
        await ctx["conn"].close()

result = await MyAsyncOperation()()
```

## How it works

```mermaid
graph TD
    A[caller] -->|"__call__(ctx)"| B[TemplateMethod]
    B --> C[setup]
    C --> D[execute]
    D --> E{error?}
    E -->|no| F["teardown(ctx, None)"]
    E -->|yes| G["teardown(ctx, error)"]
    G --> H[re-raise]
    F --> I[return result]

    subgraph aethon-chassis
        J[re-export] --> B
    end
```

## Error handling

| Scenario | Behavior |
|----------|----------|
| `execute` succeeds | `teardown(ctx, None)` called, result returned |
| `execute` raises | `teardown(ctx, error)` called, exception re-raised |
| `setup` raises | `teardown` is NOT called (resources were never set up), exception propagates |
| `teardown` raises (execute OK) | Teardown exception propagates |
| Both `execute` and `teardown` raise | Teardown exception propagates; execute exception is available via `__context__` |
| Missing abstract method | `TypeError` at instantiation -- cannot skip steps |

## Configuration

No configuration required. Pure pattern -- no env vars, no external dependencies.

## Graphify

```
graphify-out/GRAPH_REPORT.md
```


Last verified: 2026-08-24

## License

MIT. See [LICENSE](LICENSE).
