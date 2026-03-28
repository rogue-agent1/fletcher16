#!/usr/bin/env python3
"""fletcher16 - Fletcher-16 checksum."""
import argparse, sys

def fletcher16(data: bytes) -> int:
    sum1, sum2 = 0, 0
    for byte in data:
        sum1 = (sum1 + byte) % 255
        sum2 = (sum2 + sum1) % 255
    return (sum2 << 8) | sum1

def main():
    p = argparse.ArgumentParser(description="Fletcher-16 checksum")
    p.add_argument("input", nargs="?")
    p.add_argument("-s", "--string")
    args = p.parse_args()
    if args.string: data = args.string.encode()
    elif args.input: data = open(args.input, "rb").read()
    else: data = sys.stdin.buffer.read()
    print(f"0x{fletcher16(data):04X}")

if __name__ == "__main__":
    main()
