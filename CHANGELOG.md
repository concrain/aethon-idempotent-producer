# Changelog

All notable changes to `aethon-idempotent-producer` will be documented in this
file. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-05-31

### Added
- `validate_message()` -- validates required fields (`story_id`, `trace_id`)
  are present, string-typed, and non-empty. Raises `KeyError`, `TypeError`, or
  `ValueError` on validation failure.
- `publish_with_trace_id(message, publish_fn)` -- shallow-copies the message,
  generates a `uuid4` trace_id if missing or empty, validates via
  `validate_message()`, then calls the injected `publish_fn` callback. Returns
  the published copy. Never mutates the original message dict.
- Zero runtime dependencies -- uses only Python standard library (`copy`,
  `uuid`).
- `py.typed` marker (PEP 561) for downstream type checker support.
