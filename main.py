# Author: 书童. Python 3.13: run-length encoding of lowercase letters.
import sys


def main() -> None:
    s = sys.stdin.buffer.read().strip()
    if not s:
        return
    out: list[bytes] = []
    prev = s[0:1]
    count = 1
    for i in range(1, len(s)):
        c = s[i : i + 1]
        if c == prev:
            count += 1
        else:
            out.append(prev + str(count).encode())
            prev = c
            count = 1
    out.append(prev + str(count).encode())
    sys.stdout.buffer.write(b"".join(out) + b"\n")


if __name__ == "__main__":
    main()
