import pytest
from pydantic import ValidationError
from schemas import UserProfileUpdate


@pytest.mark.parametrize('budget_limit', [0, 1, 500, 1000000])
def test_budget_limit_valid(budget_limit):
    user_profile_update = UserProfileUpdate(budget_limit=budget_limit)
    assert user_profile_update.budget_limit == budget_limit


@pytest.mark.parametrize('budget_limit', [-1000000, -500, -1])
def test_budget_limit_invalid(budget_limit):
    with pytest.raises(ValidationError):
        UserProfileUpdate(budget_limit=budget_limit)


def test_budget_limit_is_none():
    user_profile_update = UserProfileUpdate(budget_limit=None)
    assert user_profile_update.budget_limit is None


def test_budget_limit_is_not_passed():
    user_profile_update = UserProfileUpdate(username='test')
    assert user_profile_update.budget_limit is None
