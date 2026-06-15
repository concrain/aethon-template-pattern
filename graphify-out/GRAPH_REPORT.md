# Graph Report - template-pattern  (2026-06-14)

## Corpus Check
- 9 files · ~2,039 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 134 nodes · 146 edges · 16 communities (8 shown, 8 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `20725994`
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
- [[_COMMUNITY_Community 10|Community 10]]
- [[_COMMUNITY_Community 11|Community 11]]
- [[_COMMUNITY_Community 12|Community 12]]
- [[_COMMUNITY_Community 13|Community 13]]
- [[_COMMUNITY_Community 14|Community 14]]
- [[_COMMUNITY_Community 15|Community 15]]

## God Nodes (most connected - your core abstractions)
1. `AsyncRecordingTemplate` - 12 edges
2. `RecordingTemplate` - 12 edges
3. `AsyncFailingExecuteTemplate` - 9 edges
4. `FailingExecuteTemplate` - 9 edges
5. `aethon-template-pattern` - 9 edges
6. `TestAsyncSubclassCannotSkipSteps` - 5 edges
7. `TestSubclassCannotSkipSteps` - 5 edges
8. `TestReturnValue` - 4 edges
9. `AsyncTemplateMethod` - 4 edges
10. `TemplateMethod` - 4 edges

## Surprising Connections (you probably didn't know these)
- `AsyncRecordingTemplate` --inherits--> `AsyncTemplateMethod`  [EXTRACTED]
  tests/test_async_template_method.py →   _Bridges community 1 → community 5_
- `RecordingTemplate` --inherits--> `TemplateMethod`  [EXTRACTED]
  tests/test_template_method.py →   _Bridges community 0 → community 4_

## Communities (16 total, 8 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.08
Nodes (15): Unit tests for TemplateMethod ABC — sync variant., Test 6: ctx is shared across setup, execute, and teardown., Concrete implementation that records call order for verification., Test 7: a subclass that does not implement all methods cannot be instantiated., Test 8: teardown receives error=None when execute succeeds., Test 1: full sequence order — setup, execute, teardown called in order., Test 4: return value from execute is forwarded by __call__., Test 5: calling with no ctx creates an empty dict. (+7 more)

### Community 1 - "Community 1"
Cohesion: 0.08
Nodes (22): AsyncRecordingTemplate, Unit tests for AsyncTemplateMethod ABC — async variant., Test 5: calling with no ctx creates an empty dict., Test 6: ctx is shared across setup, execute, and teardown., Concrete async implementation that records call order for verification., Test 8: teardown receives error=None when execute succeeds., Test 1: full sequence order — setup, execute, teardown called in order., Test 2: teardown is called even when execute raises. (+14 more)

### Community 2 - "Community 2"
Cohesion: 0.14
Nodes (16): ABC, AsyncTemplateMethod, execute(), Template Method pattern — async ABC with setup/execute/teardown guarantee., Async variant of the Template Method pattern.      Subclasses implement ``setup`, Run the template: setup -> execute -> teardown (guaranteed).          Parameters, setup(), teardown() (+8 more)

### Community 3 - "Community 3"
Cohesion: 0.12
Nodes (15): aethon-template-pattern, code:toml (# pixi.toml), code:python (from aethon_chassis import TemplateMethod, AsyncTemplateMeth), code:python (from aethon_template_pattern import TemplateMethod), code:python (from aethon_template_pattern import AsyncTemplateMethod), code:mermaid (graph TD), code:block6 (graphify-out/GRAPH_REPORT.md), Configuration (+7 more)

### Community 4 - "Community 4"
Cohesion: 0.15
Nodes (7): TemplateMethod, FailingExecuteTemplate, Template whose execute raises RuntimeError., Test 2: teardown is called even when execute raises., Test 3: the original exception from execute propagates after teardown., TestErrorPropagation, TestTeardownOnError

### Community 5 - "Community 5"
Cohesion: 0.22
Nodes (5): AsyncTemplateMethod, AsyncFailingExecuteTemplate, Async template whose execute raises RuntimeError., test_exception_propagates(), test_teardown_called_on_execute_error()

### Community 7 - "Community 7"
Cohesion: 0.5
Nodes (3): [0.1.0] -- 2026-06-14, Added, Changelog

## Knowledge Gaps
- **47 isolated node(s):** `conftest.py — add src/ to sys.path so tests resolve the package.`, `Unit tests for AsyncTemplateMethod ABC — async variant.`, `Concrete async implementation that records call order for verification.`, `Async template whose execute raises RuntimeError.`, `Test 1: full sequence order — setup, execute, teardown called in order.` (+42 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RecordingTemplate` connect `Community 0` to `Community 4`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Why does `FailingExecuteTemplate` connect `Community 4` to `Community 0`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Why does `AsyncRecordingTemplate` connect `Community 1` to `Community 5`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **What connects `conftest.py — add src/ to sys.path so tests resolve the package.`, `Unit tests for AsyncTemplateMethod ABC — async variant.`, `Concrete async implementation that records call order for verification.` to the rest of the system?**
  _47 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.08 - nodes in this community are weakly interconnected._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.08 - nodes in this community are weakly interconnected._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.14 - nodes in this community are weakly interconnected._