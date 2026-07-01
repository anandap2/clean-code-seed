import pytest

from clean_kv_store import InvalidKeyError, InvalidValueError, KeyValueStore


def test_get_returns_none_for_missing_key() -> None:
    store = KeyValueStore()

    assert store.get("missing") is None


def test_set_then_get_returns_stored_value() -> None:
    store = KeyValueStore()

    store.set("name", "Ada")

    assert store.get("name") == "Ada"


def test_set_overwrites_existing_value() -> None:
    store = KeyValueStore()

    store.set("name", "Ada")
    store.set("name", "Grace")

    assert store.get("name") == "Grace"


def test_delete_removes_existing_key() -> None:
    store = KeyValueStore()
    store.set("name", "Ada")

    store.delete("name")

    assert store.get("name") is None


def test_delete_is_idempotent_for_missing_key() -> None:
    store = KeyValueStore()

    store.delete("missing")

    assert store.get("missing") is None


def test_exists_returns_true_for_present_key() -> None:
    store = KeyValueStore()
    store.set("name", "Ada")

    assert store.exists("name") is True


def test_exists_returns_false_for_missing_key() -> None:
    store = KeyValueStore()

    assert store.exists("missing") is False


def test_clear_removes_all_keys() -> None:
    store = KeyValueStore()
    store.set("first", "Ada")
    store.set("second", "Grace")

    store.clear()

    assert store.keys() == []


def test_keys_returns_keys_sorted_alphabetically() -> None:
    store = KeyValueStore()
    store.set("banana", "yellow")
    store.set("apple", "green")
    store.set("cherry", "red")

    assert store.keys() == ["apple", "banana", "cherry"]


def test_empty_key_raises_invalid_key_error() -> None:
    store = KeyValueStore()

    with pytest.raises(InvalidKeyError):
        store.set("", "value")


def test_non_string_key_raises_invalid_key_error() -> None:
    store = KeyValueStore()

    with pytest.raises(InvalidKeyError):
        store.set(123, "value")  # type: ignore[arg-type]


def test_non_string_value_raises_invalid_value_error() -> None:
    store = KeyValueStore()

    with pytest.raises(InvalidValueError):
        store.set("key", 123)  # type: ignore[arg-type]
