class KeyValueStoreError(Exception):
    """Base exception for key-value store errors."""


class InvalidKeyError(KeyValueStoreError):
    """Raised when a key is not a non-empty string."""


class InvalidValueError(KeyValueStoreError):
    """Raised when a value is not a string."""
