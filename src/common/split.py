"""Deterministic split: the same article lands in the same set in every version."""
import hashlib


def is_test(text: str) -> bool:
    return int(hashlib.md5(text.encode("utf-8")).hexdigest(), 16) % 5 == 0  # ~20%
