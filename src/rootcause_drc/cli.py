from __future__ import annotations

import argparse
import json
from pathlib import Path

from .evaluate import evaluate
from .generate import generate_cases, read_jsonl, write_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(prog="rootcause-drc")
    sub = parser.add_subparsers(dest="command", required=True)
    generate = sub.add_parser("generate")
    generate.add_argument("--output", type=Path, required=True)
    generate.add_argument("--count", type=int, default=200)
    generate.add_argument("--seed", type=int, default=7)
    evaluate_cmd = sub.add_parser("evaluate")
    evaluate_cmd.add_argument("--input", type=Path, required=True)
    evaluate_cmd.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    if args.command == "generate":
        write_jsonl(generate_cases(args.count, args.seed), args.output)
        print(f"wrote {args.count} cases to {args.output}")
    else:
        result = evaluate(read_jsonl(args.input))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps({key: result[key] for key in ("status", "case_count", "diagnosis", "repair")}, indent=2))


if __name__ == "__main__":
    main()
