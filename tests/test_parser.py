import pytest

from src.parser import parse_config, ConfigError


def test_number():
    assert parse_config("2.5e3") == 2500.0


def test_negative_number():
    assert parse_config("-2e-1") == -0.2


def test_string():
    assert parse_config('@"Hello"') == "Hello"


def test_comment():
    assert parse_config("NB. Comment\n2e0") == 2.0


def test_array():
    assert parse_config("'(1e0 2e0 3e0)") == [1, 2, 3]


def test_empty_array():
    assert parse_config("'()") == []


def test_dictionary():
    assert parse_config("[x => 2e0]") == {"x": 2}


def test_empty_dictionary():
    assert parse_config("[]") == {}


def test_nested_array():
    assert parse_config("'(1e0 '(2e0 3e0))") == [1, [2, 3]]


def test_nested_dictionary():
    assert parse_config("[x => [y => 2e0]]") == {
        "x": {"y": 2}
    }


def test_mixed_nesting():
    assert parse_config("[x => '(1e0 [y => 2e0])]") == {
        "x": [1, {"y": 2}]
    }


def test_addition():
    assert parse_config("2e0 -> x; !{+ x 3}") == 5


def test_power():
    assert parse_config("2e0 -> x; !{pow x 3}") == 8


def test_nested_expression():
    assert parse_config("!{+ !{pow 2 3} 1}") == 9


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