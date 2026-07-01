from clean_kv_store.exceptions import InvalidKeyError, InvalidValueError


class KeyValueStore:
    def __init__(self) -> None:
        self._values_by_key: dict[str, str] = {}

    def set(self, key: str, value: str) -> None:
        self._validate_key(key)
        self._validate_value(value)
        self._values_by_key[key] = value

    def get(self, key: str) -> str | None:
        self._validate_key(key)
        return self._values_by_key.get(key)

    def delete(self, key: str) -> None:
        self._validate_key(key)
        self._values_by_key.pop(key, None)

    def exists(self, key: str) -> bool:
        self._validate_key(key)
        return key in self._values_by_key

    def clear(self) -> None:
        self._values_by_key.clear()

    def keys(self) -> list[str]:
        return sorted(self._values_by_key)

    def _validate_key(self, key: str) -> None:
        if not isinstance(key, str) or key == "":
            raise InvalidKeyError("Keys must be non-empty strings.")

    def _validate_value(self, value: str) -> None:
        if not isinstance(value, str):
            raise InvalidValueError("Values must be strings.")
