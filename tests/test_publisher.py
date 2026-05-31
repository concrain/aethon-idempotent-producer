"""Tests for aethon_idempotent_producer.publisher."""

from __future__ import annotations

import uuid

import pytest

from aethon_idempotent_producer.publisher import publish_with_trace_id, validate_message

# --- validate_message ---


class TestValidateMessage:
    def test_valid_message(self) -> None:
        validate_message({"story_id": "DEV-1", "trace_id": str(uuid.uuid4())})

    def test_missing_story_id(self) -> None:
        with pytest.raises(KeyError, match="story_id"):
            validate_message({"trace_id": "abc"})

    def test_missing_trace_id(self) -> None:
        with pytest.raises(KeyError, match="trace_id"):
            validate_message({"story_id": "DEV-1"})

    def test_empty_story_id(self) -> None:
        with pytest.raises(ValueError, match="story_id"):
            validate_message({"story_id": "", "trace_id": "abc"})

    def test_empty_trace_id(self) -> None:
        with pytest.raises(ValueError, match="trace_id"):
            validate_message({"story_id": "DEV-1", "trace_id": ""})

    def test_non_string_story_id(self) -> None:
        with pytest.raises(TypeError, match="story_id.*int"):
            validate_message({"story_id": 42, "trace_id": "abc"})

    def test_non_string_trace_id(self) -> None:
        with pytest.raises(TypeError, match="trace_id.*NoneType"):
            validate_message({"story_id": "DEV-1", "trace_id": None})

    def test_extra_fields_ignored(self) -> None:
        validate_message({
            "story_id": "DEV-1",
            "trace_id": "abc",
            "event_type": "Worker1Dispatched",
        })


# --- publish_with_trace_id ---


class TestPublishWithTraceId:
    def test_generates_uuid4_when_missing(self) -> None:
        published = []
        msg = {"story_id": "DEV-1"}
        result = publish_with_trace_id(msg, published.append)
        assert "trace_id" not in msg, "Original dict must not be mutated"
        assert result["trace_id"]
        uuid.UUID(result["trace_id"], version=4)  # validates uuid4 format
        assert published == [result]

    def test_generates_uuid4_when_empty(self) -> None:
        published = []
        msg = {"story_id": "DEV-1", "trace_id": ""}
        result = publish_with_trace_id(msg, published.append)
        assert msg["trace_id"] == "", "Original dict must not be mutated"
        assert result["trace_id"]
        uuid.UUID(result["trace_id"], version=4)

    def test_preserves_existing_trace_id(self) -> None:
        published = []
        tid = str(uuid.uuid4())
        msg = {"story_id": "DEV-1", "trace_id": tid}
        result = publish_with_trace_id(msg, published.append)
        assert result["trace_id"] == tid

    def test_does_not_mutate_input(self) -> None:
        original = {"story_id": "DEV-1", "extra": "data"}
        snapshot = dict(original)
        publish_with_trace_id(original, lambda m: None)
        assert original == snapshot

    def test_rejects_missing_story_id(self) -> None:
        with pytest.raises(KeyError, match="story_id"):
            publish_with_trace_id({}, lambda m: None)

    def test_rejects_non_string_story_id(self) -> None:
        with pytest.raises(TypeError, match="story_id"):
            publish_with_trace_id({"story_id": 123}, lambda m: None)

    def test_publishes_via_callback(self) -> None:
        published = []
        msg = {"story_id": "DEV-1", "trace_id": "tid"}
        publish_with_trace_id(msg, published.append)
        assert len(published) == 1
        assert published[0]["story_id"] == "DEV-1"

    def test_returns_published_copy(self) -> None:
        result = publish_with_trace_id(
            {"story_id": "DEV-1"}, lambda m: None
        )
        assert isinstance(result, dict)
        assert result["story_id"] == "DEV-1"
        assert result["trace_id"]

    def test_unique_trace_ids_per_call(self) -> None:
        ids = set()
        for _ in range(100):
            result = publish_with_trace_id(
                {"story_id": "DEV-1"}, lambda m: None
            )
            ids.add(result["trace_id"])
        assert len(ids) == 100, "trace_ids must be unique"
