"""For each input line, write its CSV field count by the brief's scanner.

A double-quote toggles the in-quotes flag, except a double-quote right
after another double-quote while inside quotes consumes both as one
literal quote and leaves the flag on. A comma while the flag is off ends
the current field. Only comma (44) and double-quote (34) bytes matter.
"""

import os


def field_count(line: bytes) -> int:
    fields = 1
    in_quotes = False
    i = 0
    end = len(line)
    while i < end:
        byte = line[i]
        if byte == 34:  # double-quote
            if in_quotes and i + 1 < end and line[i + 1] == 34:
                i += 2  # escaped quote: consume both, flag stays on
                continue
            in_quotes = not in_quotes
        elif byte == 44 and not in_quotes:  # comma outside quotes
            fields += 1
        i += 1
    return fields


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    # An empty line is one empty field; an empty file has no lines at all.
    answers = [str(field_count(line)).encode() for line in lines]
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as fh:
        fh.write(b"\n".join(answers) + b"\n" if answers else b"")


if __name__ == "__main__":
    main()
