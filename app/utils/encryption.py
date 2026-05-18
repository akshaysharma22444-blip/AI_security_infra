"""
encryption.py

Enterprise encryption helper utilities.

Purpose:
Protect:
- Secrets
- API tokens
- Sensitive values
- Credentials

NOTE:
This is simplified for hackathon demo.
"""

import base64

from hashlib import sha256


def encode_secret(secret: str):
    """
    Base64 encode secret.

    Example:
    API keys
    Tokens
    """

    return base64.b64encode(
        secret.encode()
    ).decode()


def decode_secret(encoded_secret: str):
    """
    Decode base64 secret.
    """

    return base64.b64decode(
        encoded_secret.encode()
    ).decode()


def hash_value(value: str):
    """
    SHA256 hash helper.

    Useful for:
    - Password hashing
    - Integrity checks
    """

    return sha256(
        value.encode()
    ).hexdigest()


def mask_sensitive_data(value: str):
    """
    Mask sensitive values.

    Example:
    API keys
    Passwords
    """

    if len(value) <= 4:
        return "****"

    return (
        value[:2]
        + "*" * (len(value) - 4)
        + value[-2:]
    )
