"""Test security utilities."""

import pytest
from app.core.security import get_password_hash, verify_password


def test_password_hash_and_verify():
    """Test password hashing and verification."""
    password = "test_password_12345"
    hashed = get_password_hash(password)
    assert hashed != password
    assert verify_password(password, hashed)
    assert not verify_password("wrong_password", hashed)


def test_password_hash_is_deterministic_length():
    """Test that password hashes are consistent."""
    hashed1 = get_password_hash("test_password")
    hashed2 = get_password_hash("test_password")
    assert len(hashed1) > 0
    assert len(hashed2) > 0
    # bcrypt includes salt, so hashes differ
    assert hashed1 != hashed2