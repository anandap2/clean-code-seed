# Add Prefix Search

## Background

Callers often organize keys using prefixes such as `user:`, `session:`, or `config:`. The store
should provide a public way to find matching keys without exposing internal storage details.

## Expected Behavior

- `find_keys_with_prefix("user:")` returns all matching keys.
- Results are sorted alphabetically.
- An empty prefix returns all keys.
- Expired keys, if TTL has been implemented, are not returned.
- Invalid prefix types raise `InvalidKeyError`.

## Edge Cases

- A prefix with no matches returns an empty list.
- Prefix search should work after keys have been deleted.
- Prefix search should work after the store has been cleared.
- Prefix search should not mutate store contents except for any lazy expiry cleanup already used
  by TTL behavior.

## Implementation Constraints

- Preserve existing behavior.
- Do not expose internal dictionaries.
- Keep naming clear.
- Add tests for sorted results and validation.

## Suggested Verification Command

```bash
pytest -q
```
