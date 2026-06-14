# aethon-template-pattern

Template Method pattern -- ABC with setup/execute/teardown sequence and try/finally teardown guarantee.

## What breaks without this?

Any service that needs a structured lifecycle (setup resources, run logic, guarantee cleanup) must re-implement the try/finally boilerplate every time. This package provides the pattern once, tested, with both sync and async variants.

## Install

```toml
# pixi.toml
[pypi-dependencies]
aethon-template-pattern = { path = "../template-pattern", editable = true }
```

Or via the chassis (recommended):

```python
from aethon_chassis import TemplateMethod, AsyncTemplateMethod
```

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
| `teardown` raises | Original exception from `execute` propagates (teardown error lost) |
| Missing abstract method | `TypeError` at instantiation -- cannot skip steps |

## Configuration

No configuration required. Pure pattern -- no env vars, no external dependencies.

## Graphify

```
graphify-out/GRAPH_REPORT.md
```
