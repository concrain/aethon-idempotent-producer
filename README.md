# aethon-idempotent-producer

A stateless publish-side guard: every outgoing message gets a `trace_id` and is validated before it reaches your transport. Transport-agnostic (you pass the publish function), standard library only.

![Python 3.13](https://img.shields.io/badge/python-3.13-blue) ![pixi](https://img.shields.io/badge/built%20with-pixi-yellow) ![MIT](https://img.shields.io/badge/license-MIT-green)

## What this solves

Consumer-side deduplication only works if every message carries a unique id. One producer that forgets the `trace_id` makes every message for that key collide, and the bug shows up far away from its cause. Enforcing the contract at the publish boundary is cheaper than debugging it at the consume boundary. This is the companion of [aethon-idempotent-consumer](https://github.com/concrain/aethon-idempotent-consumer).

## Install

```toml
# pixi.toml
[pypi-dependencies]
aethon-idempotent-producer = { path = "../idempotent-producer", editable = true }
```

Part of the [aethon sidecar family](https://github.com/concrain/aethon-chassis); the chassis README has a one-command bootstrap that clones every package into the expected layout.

## Quick start

```python
import json
from aethon_idempotent_producer import publish_with_trace_id, validate_message

def publish(msg: dict) -> None:
    channel.basic_publish(exchange="", routing_key="orders", body=json.dumps(msg))

sent = publish_with_trace_id(
    {"story_id": "ORD-42", "event_type": "OrderPlaced"},
    publish_fn=publish,
)
sent["trace_id"]        # a uuid4, added because the input had none

# Already have a trace_id? Validate and publish yourself.
validate_message({"story_id": "ORD-42", "trace_id": "…"})
```

The input dict is never mutated; the published copy is returned.

## How it works

```mermaid
flowchart TD
    msg[message dict] --> copy[shallow copy]
    copy --> has{trace_id present<br/>and non-empty?}
    has -- no --> gen[trace_id = uuid4]
    has -- yes --> keep[keep it]
    gen --> val["validate_message"]
    keep --> val
    val -- story_id / trace_id missing, not str, or empty --> raise[KeyError · TypeError · ValueError]
    val -- ok --> pub["publish_fn(copy)"] --> ret[return copy]
```

## API

| Symbol | Kind | Notes |
|---|---|---|
| `publish_with_trace_id(message, publish_fn)` | function | copy, ensure `trace_id`, validate, call `publish_fn`, return the copy |
| `validate_message(message)` | function | requires `story_id` and `trace_id` to be present, `str`, non-empty |

| Problem | Exception |
|---|---|
| field missing | `KeyError` |
| field not a string | `TypeError` |
| field empty | `ValueError` |

## Development

```bash
pixi install
pixi run test        # pytest, coverage gate
pixi run lint        # ruff
pixi run typecheck   # pyright
```

## License

MIT. See [LICENSE](LICENSE).
