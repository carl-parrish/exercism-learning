import sys

def find_unclosed_brace(path):
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()

    i = 0
    line = 1
    stack = []

    in_sq = False
    in_dq = False
    in_line_comment = False
    long_quote_eq = None

    def startswith_at(tok):
        return s.startswith(tok, i)

    while i < len(s):
        ch = s[i]

        if ch == "\n":
            line += 1
            in_line_comment = False
            i += 1
            continue

        if long_quote_eq is not None:
            close = "]" + ("=" * long_quote_eq) + "]"
            if s.startswith(close, i):
                i += len(close)
                long_quote_eq = None
            else:
                i += 1
            continue

        if in_line_comment:
            i += 1
            continue

        if (not in_sq) and (not in_dq) and startswith_at("--"):
            if startswith_at("--["):
                j = i + 3
                eq = 0
                while j < len(s) and s[j] == "=":
                    eq += 1
                    j += 1
                if j < len(s) and s[j] == "[":
                    long_quote_eq = eq
                    i = j + 1
                    continue
            in_line_comment = True
            i += 2
            continue

        if (not in_sq) and (not in_dq) and ch == "[":
            j = i + 1
            eq = 0
            while j < len(s) and s[j] == "=":
                eq += 1
                j += 1
            if j < len(s) and s[j] == "[":
                long_quote_eq = eq
                i = j + 1
                continue

        if (not in_dq) and (long_quote_eq is None) and ch == "'":
            bs_count = 0
            j = i - 1
            while j >= 0 and s[j] == "\\":
                bs_count += 1
                j -= 1
            if bs_count % 2 == 0:
                in_sq = not in_sq
                i += 1
                continue

        if (not in_sq) and (long_quote_eq is None) and ch == '"':
            bs_count = 0
            j = i - 1
            while j >= 0 and s[j] == "\\":
                bs_count += 1
                j -= 1
            if bs_count % 2 == 0:
                in_dq = not in_dq
                i += 1
                continue

        if (not in_sq) and (not in_dq):
            if ch == "{":
                stack.append(line)
            elif ch == "}":
                if stack:
                    stack.pop()
                else:
                    print("Extra '}}' at line {}".format(line))
                    return 2

        i += 1

    if stack:
        print("Unclosed '{{' opened at line(s): {}".format(stack[-10:]))
        print("Most likely culprit: {}".format(stack[-1]))
        return 1

    print("Braces balanced (outside strings/comments).")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python brace.py /path/to/init.lua")
        sys.exit(2)

    sys.exit(find_unclosed_brace(sys.argv[1]))
