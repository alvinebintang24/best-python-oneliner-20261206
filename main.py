"""Best One Line of Python entry.

Holds the entry line (a Python quine: one line that prints itself),
verifies it by executing it and asserting its stdout equals the line,
then writes exactly the line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import subprocess
import sys

LINE = "q='q=%r;print(q%%q)';print(q%q)"


def main() -> None:
    # Verify the quine: run the line and check it prints itself.
    result = subprocess.run(
        [sys.executable, "-c", LINE],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == LINE + "\n", (
        "quine check failed: stdout %r != line %r" % (result.stdout, LINE)
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
