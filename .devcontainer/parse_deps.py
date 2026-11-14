#!/usr/bin/env python3

import argparse as arg
from pathlib import Path

import yaml


def main() -> None:
    exclude = ["python"]

    parser = arg.ArgumentParser(
        description='Парсер зависимостей для среды запуска блокнотов')
    parser.add_argument('-e', '--exclude', type=str,
                        help='Exclude already pre-installed dependencies')
    args = parser.parse_args()

    # Docker image excludes (it's already exists)
    if str(args.exclude) == 'jupyter'.lower():
        exclude.extend(["jupyterlab",
                        "notebook",
                        "voila",
                        "sympy"])

    env_file = Path(__file__).parent / "environment.yml"
    with open(env_file) as yf:
        data = yaml.safe_load(yf)
    deps = [d for d in data["dependencies"] if d.lower() not in (e.lower()
                                                                 for e in exclude)]
    req_file = Path(__file__).parent / "requirements.txt"
    req_file.write_text("\n".join(deps) + "\n")


# Запуск скрипта
if __name__ == "__main__":
    main()
