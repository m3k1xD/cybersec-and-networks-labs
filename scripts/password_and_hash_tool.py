#!/usr/bin/env python3
"""
password_and_hash_tool.py - Cryptographic password generator, entropy estimator, and file hash verifier.
Uses Python stdlib (`secrets`, `hashlib`, `math`) only.
"""

import argparse
import hashlib
import math
import secrets
import string
from pathlib import Path


def generate_password(length: int = 16, symbols: bool = True) -> str:
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")
    alphabet = string.ascii_letters + string.digits + ("!@#$%^&*()-_=+" if symbols else "")
    return "".join(secrets.choice(alphabet) for _ in range(length))


def estimate_entropy(password: str) -> float:
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)
    if pool == 0:
        return 0.0
    return round(len(password) * math.log2(pool), 2)


def hash_file(path: Path, algo: str = "sha256") -> str:
    h = hashlib.new(algo)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Password Generator & File Hash Verifier")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_gen = sub.add_parser("gen", help="Generate a secure random password")
    p_gen.add_argument("--length", type=int, default=16)
    p_gen.add_argument("--no-symbols", action="store_true")

    p_hash = sub.add_parser("hash", help="Compute SHA-256 / SHA-512 hash of a file")
    p_hash.add_argument("file", type=Path)
    p_hash.add_argument("--algo", choices=["sha256", "sha512"], default="sha256")

    args = parser.parse_args()
    if args.cmd == "gen":
        pw = generate_password(length=args.length, symbols=not args.no_symbols)
        print(f"Password : {pw}")
        print(f"Entropy  : {estimate_entropy(pw)} bits")
        return 0

    if not args.file.is_file():
        print(f"File not found: {args.file}")
        return 1
    print(f"{args.algo.upper()}: {hash_file(args.file, args.algo)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
