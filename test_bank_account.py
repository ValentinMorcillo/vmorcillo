#Name starts with test so that pytest can recognize it

"""Unit tests for BankAccount."""
import pytest

from bank_account import BankAccount


@pytest.fixture
def account():
    """Provide a fresh account with a balance of 100."""
    return BankAccount("Alice", 100)


def test_standard_withdrawal_updates_balance(account):
    account.withdraw(30)

    assert account.get_balance() == 70


def test_withdrawal_overdraw_is_rejected(account):
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(150)

    assert account.get_balance() == 100


def test_negative_withdrawal_is_rejected(account):
    with pytest.raises(ValueError):
        account.withdraw(-50)

    assert account.get_balance() == 100