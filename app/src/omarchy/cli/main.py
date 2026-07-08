from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
  parser = argparse.ArgumentParser(
    prog="omarchy",
    description="Feature-driven desktop setup manager.",
  )
  subcommands = parser.add_subparsers(dest="command")

  subcommands.add_parser("commands", help="List available commands")
  subcommands.add_parser("doctor", help="Check system and profile health")

  feature = subcommands.add_parser("feature", help="Inspect configured features")
  feature_subcommands = feature.add_subparsers(dest="feature_command")
  feature_subcommands.add_parser("list", help="List features")

  profile = subcommands.add_parser("profile", help="Inspect the active profile")
  profile_subcommands = profile.add_subparsers(dest="profile_command")
  profile_subcommands.add_parser("check", help="Validate the active profile")

  return parser


def main(argv: list[str] | None = None) -> int:
  parser = build_parser()
  args = parser.parse_args(argv)

  if args.command is None:
    parser.print_help()
    return 0

  if args.command == "commands":
    print("Command registry is not implemented yet.")
    return 0

  if args.command == "doctor":
    print("Doctor checks are not implemented yet.")
    return 0

  if args.command == "feature" and args.feature_command == "list":
    print("Feature loading is not implemented yet.")
    return 0

  if args.command == "profile" and args.profile_command == "check":
    print("Profile validation is not implemented yet.")
    return 0

  parser.print_help()
  return 2


if __name__ == "__main__":
  raise SystemExit(main())

