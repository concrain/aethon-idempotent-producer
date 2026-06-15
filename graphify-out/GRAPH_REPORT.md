# Graph Report - idempotent-producer  (2026-06-15)

## Corpus Check
- 5 files · ~1,112 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 49 nodes · 64 edges · 9 communities (4 shown, 5 thin omitted)
- Extraction: 73% EXTRACTED · 27% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `dd7893f9`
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

## God Nodes (most connected - your core abstractions)
1. `publish_with_trace_id()` - 13 edges
2. `validate_message()` - 12 edges
3. `TestPublishWithTraceId` - 11 edges
4. `TestValidateMessage` - 10 edges
5. `aethon-idempotent-producer` - 9 edges
6. `Tests for aethon_idempotent_producer.publisher.` - 2 edges
7. `aethon-idempotent-producer: publish-side idempotency guards.` - 2 edges
8. `Changelog` - 2 edges
9. `[0.1.0] - 2026-05-31` - 2 edges
10. `How do I use it?` - 2 edges

## Surprising Connections (you probably didn't know these)
- `publish_with_trace_id()` --calls--> `validate_message()`  [EXTRACTED]
  src/aethon_idempotent_producer/publisher.py → src/aethon_idempotent_producer/publisher.py  _Bridges community 2 → community 3_

## Communities (9 total, 5 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.17
Nodes (11): aethon-idempotent-producer, API summary, code:python (from aethon_idempotent_producer import publish_with_trace_id), code:mermaid (flowchart TD), Configuration, Dependencies, Error handling, How do I use it? (+3 more)

### Community 2 - "Community 2"
Cohesion: 0.29
Nodes (3): Validate message schema before publish.      Checks:     - All required fields p, Validate message schema before publish.      Checks:     - All required fields p, validate_message()

### Community 3 - "Community 3"
Cohesion: 0.33
Nodes (3): publish_with_trace_id(), Copy message, ensure trace_id, validate, and publish.      Args:         message, Copy message, ensure trace_id, validate, and publish.      Args:         message

### Community 5 - "Community 5"
Cohesion: 0.5
Nodes (3): [0.1.0] - 2026-05-31, Added, Changelog

## Knowledge Gaps
- **14 isolated node(s):** `Publish-side idempotency: trace_id generation + schema validation.  Every messag`, `Validate message schema before publish.      Checks:     - All required fields p`, `Copy message, ensure trace_id, validate, and publish.      Args:         message`, `Added`, `What breaks without this?` (+9 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `publish_with_trace_id()` connect `Community 3` to `Community 8`, `Community 1`, `Community 2`?**
  _High betweenness centrality (0.176) - this node is a cross-community bridge._
- **Why does `validate_message()` connect `Community 2` to `Community 8`, `Community 3`, `Community 4`?**
  _High betweenness centrality (0.167) - this node is a cross-community bridge._
- **Why does `TestPublishWithTraceId` connect `Community 1` to `Community 3`, `Community 7`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `publish_with_trace_id()` (e.g. with `.test_generates_uuid4_when_missing()` and `.test_generates_uuid4_when_empty()`) actually correct?**
  _`publish_with_trace_id()` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 8 inferred relationships involving `validate_message()` (e.g. with `.test_valid_message()` and `.test_missing_story_id()`) actually correct?**
  _`validate_message()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Publish-side idempotency: trace_id generation + schema validation.  Every messag`, `Validate message schema before publish.      Checks:     - All required fields p`, `Copy message, ensure trace_id, validate, and publish.      Args:         message` to the rest of the system?**
  _14 weakly-connected nodes found - possible documentation gaps or missing edges._