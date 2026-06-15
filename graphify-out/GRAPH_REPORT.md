# Graph Report - idempotent-producer  (2026-05-31)

## Corpus Check
- 3 files · ~556 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 29 nodes · 44 edges · 7 communities (0 shown, 7 thin omitted)
- Extraction: 61% EXTRACTED · 39% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `04698c70`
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

## God Nodes (most connected - your core abstractions)
1. `publish_with_trace_id()` - 12 edges
2. `validate_message()` - 11 edges
3. `TestPublishWithTraceId` - 10 edges
4. `TestValidateMessage` - 9 edges
5. `Tests for aethon_idempotent_producer.publisher.` - 1 edges
6. `aethon-idempotent-producer: publish-side idempotency guards.` - 1 edges
7. `Publish-side idempotency: trace_id generation + schema validation.  Every messag` - 1 edges
8. `Validate message schema before publish.      Checks:     - All required fields p` - 1 edges
9. `Copy message, ensure trace_id, validate, and publish.      Args:         message` - 1 edges

## Surprising Connections (you probably didn't know these)
- `publish_with_trace_id()` --calls--> `validate_message()`  [EXTRACTED]
  src/aethon_idempotent_producer/publisher.py → src/aethon_idempotent_producer/publisher.py  _Bridges community 3 → community 1_

## Communities (7 total, 7 thin omitted)

## Knowledge Gaps
- **5 isolated node(s):** `Tests for aethon_idempotent_producer.publisher.`, `aethon-idempotent-producer: publish-side idempotency guards.`, `Publish-side idempotency: trace_id generation + schema validation.  Every messag`, `Validate message schema before publish.      Checks:     - All required fields p`, `Copy message, ensure trace_id, validate, and publish.      Args:         message`
  These have ≤1 connection - possible missing edges or undocumented components.
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `publish_with_trace_id()` connect `Community 1` to `Community 2`, `Community 3`, `Community 6`?**
  _High betweenness centrality (0.416) - this node is a cross-community bridge._
- **Why does `validate_message()` connect `Community 3` to `Community 0`, `Community 1`, `Community 6`?**
  _High betweenness centrality (0.394) - this node is a cross-community bridge._
- **Why does `TestPublishWithTraceId` connect `Community 2` to `Community 1`, `Community 4`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `publish_with_trace_id()` (e.g. with `.test_generates_uuid4_when_missing()` and `.test_generates_uuid4_when_empty()`) actually correct?**
  _`publish_with_trace_id()` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 8 inferred relationships involving `validate_message()` (e.g. with `.test_valid_message()` and `.test_missing_story_id()`) actually correct?**
  _`validate_message()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Tests for aethon_idempotent_producer.publisher.`, `aethon-idempotent-producer: publish-side idempotency guards.`, `Publish-side idempotency: trace_id generation + schema validation.  Every messag` to the rest of the system?**
  _5 weakly-connected nodes found - possible documentation gaps or missing edges._