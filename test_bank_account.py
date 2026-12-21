import pytest

from bank_account import BankAccount


def test_deposit_changes_balance():
    initial_balance = 5000
    bank_a = BankAccount("James", initial_balance)
    amount_to_deposit = 1000
    bank_a.deposit(amount_to_deposit)
    assert bank_a.balance == initial_balance + amount_to_deposit


def test_setting_balance_raises_attribute_error():
    bank_a = BankAccount("James")
    with pytest.raises(AttributeError):
        bank_a.balance = 5000
