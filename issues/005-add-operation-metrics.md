# Add Operation Metrics

## Background

Consumers may want lightweight visibility into how the store is being used. Operation counters can
help distinguish reads, writes, deletes, cache hits, and cache misses without requiring external
instrumentation.

## Expected Behavior

- The store can expose counts for operations such as `set`, `get`, `delete`, `hit`, and `miss`.
- Metrics are queryable without allowing callers to mutate internal counters.
- Metrics do not make the core store logic hard to read.
- Failed validation does not count as successful operations.

## Edge Cases

- `get()` for a present key should count as a get and a hit.
- `get()` for a missing key should count as a get and a miss.
- `exists()` may need explicit behavior around hit and miss counts; document and test the chosen
  behavior.
- Clearing the store should not accidentally reset metrics unless the public API explicitly says
  it does.

## Implementation Constraints

- Avoid scattering counter updates messily throughout the store.
- Prefer explicit side effects.
- Preserve current behavior.
- Return metric data in a way that protects internal counters from external mutation.

## Suggested Verification Command

```bash
pytest -q
```
