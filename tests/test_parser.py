import pytest

from src.parser import parse_config, ConfigError


def test_number():
    expected = 2500.0
    assert parse_config("2.5e3") == expected


def test_negative_number():
    expected = -0.2
    assert parse_config("-2e-1") == expected


def test_string():
    expected = "Hello"
    assert parse_config('@"Hello"') == expected


def test_comment():
    expected = 2.0
    assert parse_config("NB. Comment\n2e0") == expected


def test_array():
    expected = [1, 2, 3]
    assert parse_config("'(1e0 2e0 3e0)") == expected


def test_empty_array():
    expected = []
    assert parse_config("'()") == expected


def test_dictionary():
    expected = {"x": 2}
    assert parse_config("[x => 2e0]") == expected


def test_empty_dictionary():
    expected = {}
    assert parse_config("[]") == expected


def test_nested_array():
    expected = [1, [2, 3]]
    assert parse_config("'(1e0 '(2e0 3e0))") == expected


def test_nested_dictionary():
    expected = {"x": {"y": 2}}
    assert parse_config("[x => [y => 2e0]]") == expected


def test_mixed_nesting():
    expected = {"x": [1, {"y": 2}]}
    assert parse_config("[x => '(1e0 [y => 2e0])]") == expected


def test_addition():
    expected = 5
    assert parse_config("2e0 -> x; !{+ x 3}") == expected


def test_power():
    expected = 8
    assert parse_config("2e0 -> x; !{pow x 3}") == expected


def test_nested_expression():
    expected = 9
    assert parse_config("!{+ !{pow 2 3} 1}") == expected


def test_unknown_constant():
    with pytest.raises(ConfigError):
        parse_config("!{+ x 3}")


def test_invalid_syntax():
    with pytest.raises(ConfigError):
        parse_config("[x = 2e0]")


def test_invalid_name():
    with pytest.raises(ConfigError):
        parse_config("[my_name => 2e0]")


def test_invalid_number():
    with pytest.raises(ConfigError):
        parse_config("123")