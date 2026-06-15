# Graph Report - template-pattern  (2026-06-15)

## Corpus Check
- 9 files · ~2,609 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 156 nodes · 178 edges · 28 communities (12 shown, 16 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `34d527e3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 0|Community 0]]
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 4|Community 4]]
- [[_COMMUNITY_Community 5|Community 5]]
- [[_COMMUNITY_Community 6|Community 6]]
- [[_COMMUNITY_Community 7|Community 7]]
- [[_COMMUNITY_Community 8|Community 8]]
- [[_COMMUNITY_Community 9|Community 9]]
- [[_COMMUNITY_Community 10|Community 10]]
- [[_COMMUNITY_Community 11|Community 11]]
- [[_COMMUNITY_Community 12|Community 12]]
- [[_COMMUNITY_Community 13|Community 13]]
- [[_COMMUNITY_Community 14|Community 14]]
- [[_COMMUNITY_Community 15|Community 15]]
- [[_COMMUNITY_Community 16|Community 16]]
- [[_COMMUNITY_Community 17|Community 17]]
- [[_COMMUNITY_Community 18|Community 18]]
- [[_COMMUNITY_Community 20|Community 20]]
- [[_COMMUNITY_Community 21|Community 21]]
- [[_COMMUNITY_Community 22|Community 22]]
- [[_COMMUNITY_Community 23|Community 23]]
- [[_COMMUNITY_Community 24|Community 24]]
- [[_COMMUNITY_Community 25|Community 25]]
- [[_COMMUNITY_Community 26|Community 26]]

## God Nodes (most connected - your core abstractions)
1. `AsyncRecordingTemplate` - 12 edges
2. `RecordingTemplate` - 12 edges
3. `AsyncFailingExecuteTemplate` - 9 edges
4. `FailingExecuteTemplate` - 9 edges
5. `aethon-template-pattern` - 9 edges
6. `TestAsyncSubclassCannotSkipSteps` - 5 edges
7. `TestSubclassCannotSkipSteps` - 5 edges
8. `AsyncTemplateMethod` - 5 edges
9. `TemplateMethod` - 5 edges
10. `TestReturnValue` - 4 edges

## Surprising Connections (you probably didn't know these)
- `AsyncRecordingTemplate` --inherits--> `AsyncTemplateMethod`  [EXTRACTED]
  tests/test_async_template_method.py →   _Bridges community 4 → community 7_
- `RecordingTemplate` --inherits--> `TemplateMethod`  [EXTRACTED]
  tests/test_template_method.py →   _Bridges community 0 → community 2_
- `TemplateMethod` --inherits--> `ABC`  [EXTRACTED]
  /Users/concrain/aethon/infra/api/template-pattern/src/aethon_template_pattern/base.py →   _Bridges community 5 → community 3_

## Communities (28 total, 16 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.07
Nodes (17): Unit tests for TemplateMethod ABC — sync variant., Test 6: ctx is shared across setup, execute, and teardown., Concrete implementation that records call order for verification., Test 7: a subclass that does not implement all methods cannot be instantiated., Test 8: teardown receives error=None when execute succeeds., Test 9: when setup raises, teardown is NOT called (no resources to clean)., Test 1: full sequence order — setup, execute, teardown called in order., Test 4: return value from execute is forwarded by __call__. (+9 more)

### Community 1 - "Community 1"
Cohesion: 0.12
Nodes (15): aethon-template-pattern, code:toml (# pixi.toml), code:python (from aethon_chassis import TemplateMethod, AsyncTemplateMeth), code:python (from aethon_template_pattern import TemplateMethod), code:python (from aethon_template_pattern import AsyncTemplateMethod), code:mermaid (graph TD), code:block6 (graphify-out/GRAPH_REPORT.md), Configuration (+7 more)

### Community 2 - "Community 2"
Cohesion: 0.15
Nodes (7): TemplateMethod, FailingExecuteTemplate, Template whose execute raises RuntimeError., Test 2: teardown is called even when execute raises., Test 3: the original exception from execute propagates after teardown., TestErrorPropagation, TestTeardownOnError

### Community 3 - "Community 3"
Cohesion: 0.26
Nodes (8): execute(), Template Method pattern — sync ABC with setup/execute/teardown guarantee., Abstract base for the Template Method pattern.      Subclasses implement ``setup, Run the template: setup -> execute -> teardown (guaranteed).          Parameters, setup(), teardown(), TemplateMethod, aethon-template-pattern — Template Method pattern with setup/execute/teardown gu

### Community 4 - "Community 4"
Cohesion: 0.18
Nodes (7): AsyncRecordingTemplate, Concrete async implementation that records call order for verification., test_calls_in_order(), test_default_return_value(), test_none_ctx_becomes_empty_dict(), test_return_value_forwarded(), test_teardown_error_is_none_on_success()

### Community 5 - "Community 5"
Cohesion: 0.35
Nodes (8): ABC, AsyncTemplateMethod, execute(), Template Method pattern — async ABC with setup/execute/teardown guarantee., Async variant of the Template Method pattern.      Subclasses implement ``setup`, Run the template: setup -> execute -> teardown (guaranteed).          Parameters, setup(), teardown()

### Community 6 - "Community 6"
Cohesion: 0.2
Nodes (5): Unit tests for AsyncTemplateMethod ABC — async variant., Test 10: when teardown raises and execute succeeded, teardown exception propagat, Test 4: return value from execute is forwarded by __call__., TestAsyncReturnValue, TestAsyncTeardownRaises

### Community 7 - "Community 7"
Cohesion: 0.22
Nodes (5): AsyncTemplateMethod, AsyncFailingExecuteTemplate, Async template whose execute raises RuntimeError., test_exception_propagates(), test_teardown_called_on_execute_error()

### Community 9 - "Community 9"
Cohesion: 0.4
Nodes (3): Test 10: when teardown raises and execute succeeded, teardown exception propagat, When both execute and teardown raise, teardown exception propagates;         exe, TestTeardownRaises

### Community 10 - "Community 10"
Cohesion: 0.4
Nodes (4): [0.1.0] -- 2026-06-14, Added, Changelog, Fixed

## Knowledge Gaps
- **50 isolated node(s):** `Unit tests for AsyncTemplateMethod ABC — async variant.`, `Concrete async implementation that records call order for verification.`, `Async template whose execute raises RuntimeError.`, `Test 1: full sequence order — setup, execute, teardown called in order.`, `Test 2: teardown is called even when execute raises.` (+45 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RecordingTemplate` connect `Community 0` to `Community 2`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Why does `FailingExecuteTemplate` connect `Community 2` to `Community 0`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Why does `AsyncRecordingTemplate` connect `Community 4` to `Community 6`, `Community 7`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **What connects `Unit tests for AsyncTemplateMethod ABC — async variant.`, `Concrete async implementation that records call order for verification.`, `Async template whose execute raises RuntimeError.` to the rest of the system?**
  _50 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.07 - nodes in this community are weakly interconnected._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.12 - nodes in this community are weakly interconnected._