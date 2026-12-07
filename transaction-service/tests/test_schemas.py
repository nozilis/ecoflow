import pytest
from enums import ExpenseCategory, IncomeCategory, TransactionType
from pydantic import ValidationError
from schemas import TransactionCreate, TransactionUpdate


@pytest.mark.parametrize(
    'transaction_type, category',
    [
        (TransactionType.EXPENSE, ExpenseCategory.RESTAURANT),
        (TransactionType.INCOME, IncomeCategory.REFUND),
    ],
)
def test_transaction_with_valid_category(transaction_type, category):
    transaction = TransactionCreate(
        amount=1000, transaction_type=transaction_type, category=category
    )
    assert transaction.category == category
    assert transaction.transaction_type == transaction_type


@pytest.mark.parametrize(
    'transaction_type, category',
    [
        (TransactionType.EXPENSE, IncomeCategory.SALARY),
        (TransactionType.INCOME, ExpenseCategory.PRODUCTS),
    ],
)
def test_transaction_with_invalid_category(transaction_type, category):
    with pytest.raises(ValidationError):
        TransactionCreate(amount=1000, transaction_type=transaction_type, category=category)


@pytest.mark.parametrize('amount, transaction_type', [(5000, 'Expense'), (46000, 'Income')])
def test_other_category_for_both_types(amount, transaction_type):
    transaction = TransactionCreate(amount=amount, transaction_type=transaction_type)
    assert transaction.category == 'Other'


@pytest.mark.parametrize('amount', [-500, -1, 0])
def test_transaction_amount_invalid(amount):
    with pytest.raises(ValidationError):
        TransactionCreate(amount=amount, transaction_type='Expense')


@pytest.mark.parametrize('amount', [1, 500, 1000000])
def test_transaction_amount_valid(amount):
    assert TransactionCreate(amount=amount, transaction_type='Expense').amount == amount


@pytest.mark.parametrize('amount', [-500, -1, 0])
def test_transaction_update_amount_invalid(amount):
    with pytest.raises(ValidationError):
        TransactionUpdate(amount=amount)


@pytest.mark.parametrize('amount', [1, 500, 1000000, None])
def test_transaction_update_amount_valid(amount):
    assert TransactionUpdate(amount=amount).amount == amount
