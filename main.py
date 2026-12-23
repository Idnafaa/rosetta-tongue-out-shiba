#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One careful pour, delivered.

Behind the counter a Shiba Inu in a green cap and apron leans
over the cup, tongue tip showing with the effort, while a thin
ribbon of steamed milk finishes the rosetta in the foam. The
painting itself ships beside this file as picture.png; all that
remains at run time is to prove it fits the size rule and to
hand a copy to whoever collects the entries.
"""

import os
import sys

ONE_MEBIBYTE = 1 << 20
SOURCE = "picture.png"
RESULT = "entry.png"
ENV_HINTS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def bundled_picture():
    """Prefer the copy travelling with the code over the cwd."""
    alongside = os.path.join(os.path.dirname(os.path.abspath(__file__)), SOURCE)
    if os.path.exists(alongside):
        return alongside
    in_cwd = os.path.join(os.getcwd(), SOURCE)
    if os.path.exists(in_cwd):
        return in_cwd
    sys.exit("picture.png is nowhere to be found")


def output_directory():
    """First usable home for entry.png, hints before fallbacks."""
    candidates = [os.environ[h] for h in ENV_HINTS if os.environ.get(h)]
    candidates += ["/output", os.path.join(os.getcwd(), "output")]
    for place in candidates:
        try:
            os.makedirs(place, exist_ok=True)
        except OSError:
            continue
        if os.access(place, os.W_OK):
            return place
    sys.exit("could not prepare an output directory")


def serve():
    with open(bundled_picture(), "rb") as handle:
        painting = handle.read()
    if not painting.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.exit("the bundled painting is not a PNG at all")
    edge_w = int.from_bytes(painting[16:20], "big")
    edge_h = int.from_bytes(painting[20:24], "big")
    if edge_w != edge_h:
        sys.exit(f"expected a square canvas, found {edge_w}x{edge_h}")
    if len(painting) > ONE_MEBIBYTE:
        sys.exit(f"{len(painting)} bytes breaks the 1 MiB rule")
    served = os.path.join(output_directory(), RESULT)
    with open(served, "wb") as handle:
        handle.write(painting)
    print(f"rosetta served: {served} ({len(painting)} bytes, {edge_w}x{edge_h})")
    return 0


if __name__ == "__main__":
    sys.exit(serve())
