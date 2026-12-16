"""Publish-side idempotency: trace_id generation + schema validation.

Every message published to RabbitMQ or Redis Streams must carry a valid
trace_id (uuid4 string). This module enforces that contract at the
publish boundary — defense-in-depth against empty/missing trace_id.

See: HANDOFF-02, ADR-059.
"""

from __future__ import annotations

import copy
import uuid

from opentelemetry import trace
from opentelemetry.propagate import inject
from collections.abc import Callable

_REQUIRED_FIELDS = ("story_id", "trace_id")


def validate_message(message: dict) -> None:
    """Validate message schema before publish.

    Checks:
    - All required fields present
    - All required field values are non-empty strings (isinstance check)

    Raises:
        KeyError: if a required field is missing.
        TypeError: if a required field value is not a string.
        ValueError: if a required field value is empty.
    """
    for field in _REQUIRED_FIELDS:
        if field not in message:
            raise KeyError(f"Missing required field: {field!r}")
        value = message[field]
        if not isinstance(value, str):
            raise TypeError(
                f"Field {field!r} must be a string, got {type(value).__name__}"
            )
        if not value:
            raise ValueError(f"Field {field!r} must not be empty")


def publish_with_trace_id(
    message: dict,
    publish_fn: Callable[[dict], None],
) -> dict:
    """Copy message, ensure trace_id, validate, and publish.

    Args:
        message: the message dict to publish. Never mutated.
        publish_fn: callable that accepts the final message dict.

    Returns:
        The published message copy (with trace_id populated).

    Raises:
        KeyError: if story_id is missing.
        TypeError: if a required field is not a string.
        ValueError: if story_id is empty.
    """
    msg = copy.copy(message)
    ctx = trace.get_current_span().get_span_context()
    if not msg.get("trace_id"):
        msg["trace_id"] = format(ctx.trace_id, "032x") if ctx.is_valid else str(uuid.uuid4())
    carrier: dict[str, str] = {}
    inject(carrier)
    msg.update(carrier)
    validate_message(msg)
    publish_fn(msg)
    return msg
