---
module: infra/sidecar/idempotent-producer
type: library
owner: god-node
depends: []
consumers: [infra/sidecar/chassis]
related: [rules:rule:idempotent-consumption, knowledge:arch:distributed-patterns]
last-verified: 2026-12-21T12:01:29Z
---

# aethon-idempotent-producer

Transport-agnostic publish-side idempotency guard. Every message published
through the aethon pipeline must carry a valid `trace_id`. This package
enforces that contract at the publish boundary via callback injection --
the caller provides a `publish_fn`, the library validates and enriches the
message before invoking it. Zero transport knowledge, zero runtime dependencies.

## Install

This package is part of the aethon sidecar family. Clone it beside the other packages with the one-command bootstrap in the [aethon-chassis README](https://github.com/concrain/aethon-chassis#workspace-layout), then add it to your `pixi.toml` as a path dependency:

```toml
[pypi-dependencies]
aethon-idempotent-producer = { path = "../idempotent-producer", editable = true }
```

Or take it through the chassis, which re-exports every sidecar from one install:

```toml
[pypi-dependencies]
aethon-chassis = { path = "../chassis", editable = true }
```

Source: https://github.com/concrain/aethon-idempotent-producer

## What breaks without this?

Without this package, any producer can publish a message without a `trace_id`.
The consumer-side dedup key (`seen:processed:{story_id}:{trace_id}`) becomes
meaningless when `trace_id` is empty -- all messages for a story collide on
the same key. The guard is abstract: it validates and enriches a dict, then
delegates to whatever `publish_fn` the caller provides (RabbitMQ, Redis
Streams, or any future transport).

## How do I use it?

```python
from aethon_idempotent_producer import publish_with_trace_id, validate_message


# Option 1: publish_with_trace_id (recommended)
# Generates a uuid4 trace_id if missing, validates, then publishes.
def my_publish_fn(msg: dict) -> None:
    channel.basic_publish(exchange="", routing_key="q", body=json.dumps(msg))


published = publish_with_trace_id(
    message={"story_id": "DEV-42", "event_type": "Worker1Dispatched"},
    publish_fn=my_publish_fn,
)
# published["trace_id"] is now a valid uuid4 string.
# The original message dict is never mutated.


# Option 2: validate_message (manual validation)
# Use when you already have a trace_id and want to validate before publish.
msg = {"story_id": "DEV-42", "trace_id": "abc-123"}
validate_message(msg)  # Raises if invalid
my_publish_fn(msg)
```

## How does it work?

```mermaid
flowchart TD
    INPUT[message dict] --> COPY[Shallow copy]
    COPY --> TRACE{trace_id<br/>present and non-empty?}
    TRACE -- No --> GEN[Generate uuid4]
    TRACE -- Yes --> KEEP[Keep existing]
    GEN --> VALIDATE
    KEEP --> VALIDATE
    VALIDATE[validate_message] --> CHK_FIELDS{story_id and trace_id<br/>present, string, non-empty?}
    CHK_FIELDS -- Invalid --> RAISE[Raise KeyError / TypeError / ValueError]
    CHK_FIELDS -- Valid --> PUBLISH[publish_fn callback]
    PUBLISH --> RETURN[Return published copy]
```

`aethon-chassis` re-exports `publish_with_trace_id` and `validate_message`
directly (`src/aethon_chassis/__init__.py`), so services typically call this
package through the chassis import rather than depending on it directly.

## API summary

| Symbol | Type | Description |
|--------|------|-------------|
| `publish_with_trace_id(message, publish_fn)` | function | Copy message, ensure `trace_id`, validate, publish. Returns the published copy. |
| `validate_message(message)` | function | Validate required fields (`story_id`, `trace_id`) are present, string-typed, and non-empty. |

## Error handling

| Scenario | Exception | Description |
|----------|-----------|-------------|
| Missing `story_id` or `trace_id` | `KeyError` | Required field not in message dict |
| Non-string field value | `TypeError` | Field value is not `str` (e.g., `int`, `None`) |
| Empty string field value | `ValueError` | Field value is `""` |

`publish_with_trace_id` auto-generates `trace_id` when missing or empty, so
only `story_id` validation errors propagate in normal usage. The original
message dict is never mutated -- a shallow copy is used.

## Configuration

| Constant | Value | Description |
|----------|-------|-------------|
| `_REQUIRED_FIELDS` | `("story_id", "trace_id")` | Fields validated before publish |

## Dependencies

**Zero runtime dependencies.** Uses only Python standard library (`copy`, `uuid`).

- Python 3.13 (pinned via `pixi.toml`)

## References

- ADR-059: Idempotent consumer gate design
- HANDOFF-02: Implementation handoff
- Companion package: `aethon-idempotent-consumer` (consume-side guards)
- Graphify report: `graphify-out/GRAPH_REPORT.md`


Last verified: 2026-08-24

## License

MIT. See [LICENSE](LICENSE).
