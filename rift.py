"""rift

A saved email can hide what the link is asking for. rift reads the file and names the ask.

Standard library only. Does not open the link. No network calls.
"""
import re
import sys

_URL = re.compile(r"https?://[^\s<>\"']+")
_HOST = re.compile(r"https?://([^/]+)")

_ASKS = (
    ("password reset", re.compile(r"reset (your )?password", re.I)),
    ("login", re.compile(r"\b(sign in|log in|verify your account)\b", re.I)),
    ("payment", re.compile(r"\b(invoice|payment|billing)\b", re.I)),
    ("download", re.compile(r"\b(download|attachment)\b", re.I)),
)


def hosts(text):
    seen = []
    for url in _URL.findall(text):
        m = _HOST.match(url)
        if m and m.group(1) not in seen:
            seen.append(m.group(1))
    return seen


def asks(text):
    return [name for name, pat in _ASKS if pat.search(text)]


def report(text):
    found = hosts(text)
    wanted = asks(text)
    lines = []
    if not found:
        lines.append("rift: no links")
    else:
        lines.append(f"rift: {len(found)} host" + ("" if len(found) == 1 else "s"))
        lines.extend(found)
    if wanted:
        lines.append("asks: " + ", ".join(wanted))
    else:
        lines.append("asks: none named")
    return "\n".join(lines) + "\n"


def _read(argv):
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        return None
    try:
        with open(argv[0], encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        sys.stderr.write(f"rift: {e}\n")
        raise SystemExit(2)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    text = _read(argv)
    if text is None:
        print("usage: python rift.py email.txt")
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    sys.stdout.write(report(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
