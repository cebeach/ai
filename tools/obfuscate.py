"""
obfuscate.py - XOR + urlsafe-base64 obfuscation of text files.

Usage:
    python obfuscate.py -e script.py script.obf
    python obfuscate.py -d script.obf script.py
"""

import argparse
import re
import sys
from base64 import urlsafe_b64encode, urlsafe_b64decode
from binascii import Error as BinasciiError
from pathlib import Path


KEY = b"3.141592653589793"


def xor_bytes(data: bytes, key: bytes = KEY) -> bytes:
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def encode(code: str, line_length: int = 40) -> str:
    encoded = urlsafe_b64encode(xor_bytes(code.encode("utf-8")))
    chunks = [encoded[i : i + line_length].decode("ascii") for i in range(0, len(encoded), line_length)]
    return "\n".join(chunks)


def decode(payload: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_=-]", "", payload)
    cleaned += "=" * (-len(cleaned) % 4)
    return xor_bytes(urlsafe_b64decode(cleaned)).decode("utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Obfuscate (encode) or de-obfuscate (decode) a text file.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("-e", "--encode", action="store_true", help="encode input file")
    mode.add_argument("-d", "--decode", action="store_true", help="decode input file")
    parser.add_argument("input", type=Path, help="input file")
    parser.add_argument("output", type=Path, help="output file")
    parser.add_argument(
        "-l", "--line-length", type=int, default=40, help="encoded line width (encode only, default: 40)"
    )
    parser.add_argument("-f", "--force", action="store_true", help="overwrite output file if it exists")
    args = parser.parse_args(argv)

    if args.line_length < 1:
        parser.error("--line-length must be at least 1")
    if not args.input.is_file():
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 1
    if args.input.resolve() == args.output.resolve():
        print("error: input and output must be different files", file=sys.stderr)
        return 1
    if args.output.exists() and not args.force:
        print(f"error: output file exists (use -f to overwrite): {args.output}", file=sys.stderr)
        return 1

    try:
        text = args.input.read_text(encoding="utf-8")
        if args.encode:
            result = encode(text, args.line_length)
        else:
            result = decode(text)
        args.output.write_text(result, encoding="utf-8")
    except (BinasciiError, UnicodeError) as e:
        print(f'error: could not {"encode" if args.encode else "decode"} {args.input}: {e}', file=sys.stderr)
        return 1
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
