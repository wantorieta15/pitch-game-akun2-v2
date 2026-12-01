"""Pitch a Game in One Line -- make.fun entry (account 2, v2, revised).

Revised structure: the pitch is assembled from labelled fragments and
written through a small pipeline (assemble -> resolve -> emit). The
emitted text is byte-identical to the builder's entry: 123 characters,
inside the 1-140 gate. Pure standard library only.
"""

import os

EM_DASH = chr(0x2014)

_FRAGMENTS = {
    "title": "Aftertaste",
    "hook": "cook a ghost's last meal",
    "source": "from clues in its unfinished life",
    "stakes": "get the recipe wrong and the dead stay for dinner",
}


def _join_fragments(parts):
    """Join the labelled fragments into the single-line pitch."""
    head = parts["title"] + ": " + parts["hook"]
    body = parts["source"] + " " + EM_DASH + " " + parts["stakes"]
    return head + " " + body + "."


def _resolve_output_dir():
    """Output dir: MAKEFUN_OUTPUT_DIR env var, else /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return configured if configured else "/output"


def _emit(text, out_dir):
    """Write text to <out_dir>/entry.txt, world-readable."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    pitch = _join_fragments(_FRAGMENTS)
    _emit(pitch, _resolve_output_dir())


if __name__ == "__main__":
    main()
