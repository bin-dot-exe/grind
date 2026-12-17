import pytest  
from bank import bankAccount, InsufficientFunds


@pytest.fixture
def account():
    return bankAccount(100)

def test_deposit(account):
    account.deposit(50)
    assert account.balance == 150

def test_withdraw(account):
    account.withdraw(30)
    assert account.balance ==70

def test_withdraw_too_much(account):
    with pytest.raises(InsufficientFunds):
        account.withdraw(500)

@pytest.mark.parametrize("amount", [0, -5, -100])
def test_deposit_invalid_amounts(account, amount):
    with pytest.raises(ValueError):
        account.deposit(amount)

def test_negative_opening_balance():
    with pytest.raises(ValueError):
        bankAccount(-1)
