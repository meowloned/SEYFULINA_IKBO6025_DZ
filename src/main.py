import argparse
import sys
from pathlib import Path

import yaml

from parser import parse_config, ConfigError


def main():
    parser = argparse.ArgumentParser(
        description="Configuration language to YAML translator"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the configuration file"
    )

    args = parser.parse_args()

    try:
        text = Path(args.input).read_text(encoding="utf-8")
        result = parse_config(text)

        print(yaml.safe_dump(
            result,
            allow_unicode=True,
            sort_keys=False
        ), end="")

    except (OSError, ConfigError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())