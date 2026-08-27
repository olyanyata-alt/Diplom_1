from unittest.mock import Mock

import pytest

from praktikum.burger import Burger


def test_set_buns_sets_bun():
    burger = Burger()
    bun_mock = Mock()

    burger.set_buns(bun_mock)

    assert burger.bun == bun_mock


def test_add_ingredient_adds_ingredient():
    burger = Burger()
    ingredient_mock = Mock()

    burger.add_ingredient(ingredient_mock)

    assert burger.ingredients == [ingredient_mock]


def test_remove_ingredient_removes_ingredient_by_index():
    burger = Burger()
    ingredient_1 = Mock()
    ingredient_2 = Mock()
    ingredient_3 = Mock()
    burger.ingredients = [ingredient_1, ingredient_2, ingredient_3]

    burger.remove_ingredient(1)

    assert burger.ingredients == [ingredient_1, ingredient_3]


@pytest.mark.parametrize(
    'index, new_index, expected_order',
    [
        (0, 2, [1, 2, 0]),
        (2, 0, [2, 0, 1]),
        (0, 1, [1, 0, 2]),
        (1, 0, [1, 0, 2]),
    ]
)
def test_move_ingredient_moves_ingredient_to_new_position(
        index,
        new_index,
        expected_order
):
    burger = Burger()
    ingredients = [
        Mock(),
        Mock(),
        Mock()
    ]
    burger.ingredients = ingredients.copy()

    burger.move_ingredient(index, new_index)

    assert burger.ingredients == [
        ingredients[i] for i in expected_order
    ]


@pytest.mark.parametrize(
    'bun_price, ingredient_prices, expected_price',
    [
        (100, [], 200),
        (100, [50], 250),
        (100, [50, 70], 320),
        (200, [100, 200, 300], 1000),
    ]
)
def test_get_price_returns_total_price(
        bun_price,
        ingredient_prices,
        expected_price
):
    burger = Burger()

    bun_mock = Mock()
    bun_mock.get_price.return_value = bun_price
    burger.bun = bun_mock

    ingredients = []

    for price in ingredient_prices:
        ingredient_mock = Mock()
        ingredient_mock.get_price.return_value = price
        ingredients.append(ingredient_mock)

    burger.ingredients = ingredients

    assert burger.get_price() == expected_price


def test_get_receipt_returns_correct_receipt():
    burger = Burger()

    bun_mock = Mock()
    bun_mock.get_name.return_value = 'white bun'
    bun_mock.get_price.return_value = 100
    burger.bun = bun_mock

    sauce_mock = Mock()
    sauce_mock.get_type.return_value = 'SAUCE'
    sauce_mock.get_name.return_value = 'hot sauce'
    sauce_mock.get_price.return_value = 50

    filling_mock = Mock()
    filling_mock.get_type.return_value = 'FILLING'
    filling_mock.get_name.return_value = 'cutlet'
    filling_mock.get_price.return_value = 70

    burger.ingredients = [sauce_mock, filling_mock]

    expected_receipt = (
        '(==== white bun ====)\n'
        '= sauce hot sauce =\n'
        '= filling cutlet =\n'
        '(==== white bun ====)\n'
        '\n'
        'Price: 320'
    )

    assert burger.get_receipt() == expected_receipt


def test_remove_ingredient_with_invalid_index_raises_index_error():
    burger = Burger()
    burger.ingredients = [
        Mock(),
        Mock(),
        Mock()
    ]

    with pytest.raises(IndexError):
        burger.remove_ingredient(10)


def test_move_ingredient_with_invalid_index_raises_index_error():
    burger = Burger()
    burger.ingredients = [
        Mock(),
        Mock(),
        Mock()
    ]

    with pytest.raises(IndexError):
        burger.move_ingredient(10, 0)