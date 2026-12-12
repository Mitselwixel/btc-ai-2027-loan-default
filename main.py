"""One line for 2027: Bitcoin and AI agents.

The call is an event, not a mood. An agent borrows against Bitcoin it
cannot spend, defaults, and the argument afterwards is about whether a
debt survives a model version. By the end of 2027 that is either in the
news or it is not, so the line can be checked.

Revision note: the line was kept verbatim because its three beats --
borrow, default, dispute -- each name a concrete actor and consequence.
"Cannot spend" is the hinge: collateral without control is what turns a
routine loan into a question about who, if anyone, still owes the money
once the model that signed for it has been replaced.
"""

import os

ENTRY = (
    "In 2027, an AI agent will borrow against Bitcoin it cannot spend, "
    "default, and leave its human owner arguing the debt died with the "
    "old model version."
)


def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY), "characters")


if __name__ == "__main__":
    main()
