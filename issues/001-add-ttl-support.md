# Add Optional TTL Support

## Background

The store currently keeps values permanently until callers delete them or clear the store. Some
callers need temporary values, such as session tokens or short-lived cache entries, without
changing the existing behavior for permanent keys.

## Expected Behavior

- `set("session", "abc", ttl_seconds=10)` stores the value with a time-to-live.
- `get("session")` returns `"abc"` before the TTL expires.
- `get("session")` returns `None` after the TTL expires.
- `exists("session")` returns `False` after the TTL expires.
- Updating a key resets its TTL.
- Setting an existing key without TTL makes it permanent.
- Expired keys are removed lazily when observed.
- Existing calls to `set(key, value)` continue to work as permanent writes.

## Edge Cases

- A missing key with expired metadata should behave like any other missing key.
- Deleting an expired key should remain idempotent.
- `keys()` should not return expired keys once they are observed or cleaned up.
- Invalid TTL values should raise a clear error.

## Implementation Constraints

- Do not use `time.sleep()` in tests.
- Prefer a testable time abstraction or another deterministic approach.
- Preserve existing public behavior.
- Keep validation and expiry cleanup easy to read.

## Suggested Verification Command

```bash
pytest -q
```
