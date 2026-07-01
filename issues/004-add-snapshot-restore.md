# Add Snapshot and Restore

## Background

Callers may need to persist the current store state or transfer it between processes. The store
should support a snapshot representation and a restore operation while keeping internal state
protected from accidental mutation.

## Expected Behavior

- `snapshot()` returns a serializable representation of the current store.
- `restore(snapshot)` replaces the current store state.
- Restoring invalid snapshots raises a clear error.
- Snapshot output does not expose mutable internal state.
- If TTL has been implemented, expired entries are not restored as active values.

## Edge Cases

- Restoring an empty snapshot should produce an empty store.
- Restoring should replace existing entries rather than merging with them.
- Mutating a returned snapshot after creation should not mutate the live store.
- Invalid snapshot shapes should not partially modify the current store.

## Implementation Constraints

- Keep serialization concerns separate from core storage behavior where practical.
- Preserve existing behavior.
- Add tests for isolation between snapshot data and internal store state.
- Use clear exception naming for invalid snapshot input.

## Suggested Verification Command

```bash
pytest -q
```
