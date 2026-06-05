import pytest

from app import validate_step, desensitize_account


def test_validate_step_accepts_normal_integer_string():
    assert validate_step("20000") == 20000


def test_validate_step_rejects_zero():
    with pytest.raises(ValueError, match="步数必须在"):
        validate_step("0")


def test_validate_step_rejects_non_number():
    with pytest.raises(ValueError, match="必须是整数"):
        validate_step("abc")


def test_desensitize_account_masks_phone():
    assert desensitize_account("13800138000") == "138****8000"


def test_desensitize_account_masks_email():
    assert desensitize_account("hello@example.com") == "hel***@example.com"
