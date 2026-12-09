#Name starts with test so that pytest can recognize it

"""Unit tests for BankAccount class"""
import pytest

from bank_account import BankAccount


def test_standard_withdrawal_updates_balance():
	account = BankAccount("Alice", 100)

	account.withdraw(30)

	assert account.get_balance() == 70


def test_withdrawal_overdraw_is_rejected():
	account = BankAccount("Alice", 100)

	with pytest.raises(ValueError, match="Not enough money"):
		account.withdraw(150)

	assert account.get_balance() == 100


def test_negative_withdrawal_is_rejected():
	account = BankAccount("Alice", 100)

	with pytest.raises(ValueError):
		account.withdraw(-50)

	assert account.get_balance() == 100

