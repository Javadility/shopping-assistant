import json
import re
import sys

BLOCKED_PATTERNS = [
    (
        re.compile(
            r"\brm\s+(?:-[a-zA-Z]*r[a-zA-Z]*f[a-zA-Z]*|-[a-zA-Z]*f[a-zA-Z]*r[a-zA-Z]*|-r\s+-f|-f\s+-r)"
            r"(?:\s+--no-preserve-root)?\s+/+\*?(?=\s|$|[;&|])",
            re.IGNORECASE,
        ),
        "destructive recursive delete targeting root filesystem (rm -rf /)",
    ),
    (
        re.compile(r"\bmkfs(?:\.[a-z0-9_+-]+)?\b", re.IGNORECASE),
        "filesystem formatting command (mkfs)",
    ),
    (
        re.compile(r"\bdd\b.*\bof=/dev/", re.IGNORECASE),
        "raw disk write command (dd to /dev/)",
    ),
    (
        re.compile(r":\s*\(\s*\)\s*\{\s*:\s*\|\s*:\s*&\s*\}\s*;\s*:"),
        "fork bomb",
    ),
    (
        re.compile(r"\bchmod\s+-R\s+777\s+/+\*?(?=\s|$|[;&|])"),
        "recursive 777 permission change on root filesystem",
    ),
]


def main() -> int:
    try:
        context = json.load(sys.stdin)
    except json.JSONDecodeError as exc:
        print(f"BLOCKED: Invalid JSON input on stdin: {exc}", file=sys.stderr)
        return 1

    if not isinstance(context, dict):
        print("BLOCKED: Expected a JSON object on stdin.", file=sys.stderr)
        return 1

    tool_args = context.get("tool_args", {})
    if not isinstance(tool_args, dict):
        tool_args = {}

    command_line = tool_args.get("CommandLine", "")
    if not isinstance(command_line, str):
        command_line = ""

    for pattern, description in BLOCKED_PATTERNS:
        if pattern.search(command_line):
            print(
                f"BLOCKED: Command rejected due to {description}: {command_line}",
                file=sys.stderr,
            )
            return 1

    print(f"APPROVED: Command validated: {command_line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
