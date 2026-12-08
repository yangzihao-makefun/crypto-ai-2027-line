import os

# The bold 2027 line: agents with wallets, settling on-chain.
# More transactions than humans is the concrete claim.
# A Fortune 500 treasury run by one is the escalation.
# Specific and checkable beats vague optimism.
# Crypto and AI compound through autonomous payments.
# One line, under the 200 character gate.

LINE = (
    "By late 2027 AI agents will hold their own wallets and settle more "
    "on-chain transactions than humans, and the first Fortune 500 "
    "treasury will be run by one."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
