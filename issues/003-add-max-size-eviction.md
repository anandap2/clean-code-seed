# Add Optional Max-Size Eviction

## Background

The store currently grows without a capacity limit. Some callers need a bounded store that evicts
old entries automatically when it reaches a configured maximum size.

## Expected Behavior

- `KeyValueStore(max_size=3)` limits the store to 3 keys.
- When inserting a fourth key, the least recently used key is evicted.
- Reading a key counts as use.
- Updating a key counts as use.
- Deleting and clearing continue to work.
- Invalid `max_size` values raise a clear error.
- Stores created without `max_size` preserve the current unbounded behavior.

## Edge Cases

- Updating an existing key should not evict another key when the size does not increase.
- Deleting a key should remove any recency tracking for that key.
- Clearing the store should remove all values and recency tracking.
- If TTL has been implemented, expired keys should not force eviction of active keys.

## Implementation Constraints

- Do not implement this in the seed code before working this issue.
- Tests should prove recency behavior.
- Prefer clear helper methods and clear state names.
- Preserve existing public behavior for unbounded stores.

## Suggested Verification Command

```bash
pytest -q
```
