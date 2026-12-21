"""Collate order checks for locale identifiers (python, single file, no dependencies)"""
import sys

def sort_key(tag):
    return tag.replace("_", "-").casefold()


def check(items):
    findings = []
    previous = None
    for idx, item in enumerate(items, 1):
        if "_" in item:
            findings.append((idx, item, "separator", "POSIX underscore; BCP 47 tags use hyphens"))
        if "." in item or "@" in item:
            findings.append((idx, item, "posix-suffix", "codeset or modifier suffix is not part of a BCP 47 tag"))
        if previous is not None and sort_key(item) < sort_key(previous):
            findings.append((idx, item, "order", f"sorts before the previous entry {previous}"))
        previous = item
    return findings


def read_items(text: str) -> list[str]:
    items = []
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith(('#',)):
            items.append(line)
    return items


def run(args: list[str]) -> int:
    path = None
    from_stdin = False
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ("--from-stdin", "-"):
            from_stdin = True
        elif arg.startswith("-"):
            print(f"xowal: unknown option {arg}", file=sys.stderr)
            return 2
        else:
            path = arg
        i += 1
    try:
        if from_stdin:
            text = sys.stdin.read()
        elif path is not None:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        else:
            print("xowal: give a file or --from-stdin", file=sys.stderr)
            return 2
    except (OSError, UnicodeDecodeError) as exc:
        print(f"xowal: cannot read input: {exc}", file=sys.stderr)
        return 2
    items = read_items(text)
    findings = check(items)
    findings.sort(key=lambda f: (f[0], f[2]))
    if findings:
        for idx, value, kind, message in findings:
            print(f"xowal: locale {idx}: [{kind}] {message} ({value})")
    else:
        print(f"xowal: {len(items)} locales ok")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
