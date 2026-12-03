"""Command-line interface for Four Minds."""

from __future__ import annotations

import argparse
import sys

from four_minds.client import ChatCompletionsClient, ModelAPIError
from four_minds.config import Settings
from four_minds.orchestrator import Orchestrator
from four_minds.personas import PERSONAS


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="four-minds",
        description="Analyze a decision through one or four documented reasoning profiles.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    ask = subparsers.add_parser("ask", help="Ask one persona or start a four-person roundtable.")
    ask.add_argument("--mode", choices=("individual", "roundtable"), default="individual")
    ask.add_argument("--persona", choices=tuple(PERSONAS), help="Required for individual mode.")
    ask.add_argument("--question", required=True, help="The decision question to analyze.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if args.mode == "individual" and not args.persona:
        parser.error("--persona is required when --mode is individual.")
    if args.mode == "roundtable" and args.persona:
        parser.error("--persona cannot be combined with --mode roundtable.")
    try:
        settings = Settings.from_env()
        orchestrator = Orchestrator(ChatCompletionsClient(settings))
        if args.mode == "individual":
            name, answer = orchestrator.ask_individual(args.persona, args.question)
            print(f"# {name} analytical lens\n\n{answer}")
            return
        responses, synthesis = orchestrator.ask_roundtable(args.question)
        print("# Four Minds — Independent analyses\n")
        for name, answer in responses:
            print(f"## {name}\n\n{answer}\n")
        print(f"# Moderator synthesis\n\n{synthesis}")
    except (ValueError, FileNotFoundError, ModelAPIError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
