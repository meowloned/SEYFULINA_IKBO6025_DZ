from pathlib import Path

from lark import Lark, Transformer
from lark.exceptions import UnexpectedInput, VisitError


class ConfigError(Exception):
    pass


class ConfigTransformer(Transformer):
    def __init__(self):
        super().__init__()
        self.constants = {}

    def number(self, items):
        return float(items[0])

    def integer(self, items):
        return int(items[0])

    def string(self, items):
        return str(items[0])[2:-1]

    def array(self, items):
        return list(items)

    def pair(self, items):
        return str(items[0]), items[1]

    def dictionary(self, items):
        return dict(items)

    def declaration(self, items):
        value, name = items
        self.constants[str(name)] = value

    def reference(self, items):
        name = str(items[0])
        if name not in self.constants:
            raise ConfigError(f"Unknown constant: {name}")
        return self.constants[name]

    def addition(self, items):
        return items[0] + items[1]

    def power(self, items):
        return pow(items[0], items[1])

    def start(self, items):
        return items[-1]


def parse_config(text):
    grammar = Path(__file__).with_name("grammar.lark")

    parser = Lark.open(
        str(grammar),
        parser="lalr",
        maybe_placeholders=False
    )

    try:
        tree = parser.parse(text)
        return ConfigTransformer().transform(tree)
    except UnexpectedInput as error:
        raise ConfigError(
            f"Syntax error: line {error.line}, column {error.column}"
        ) from error
    except VisitError as error:
        raise ConfigError(str(error.orig_exc)) from error