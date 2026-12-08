"""One-line excuse-off: writes the excuse to /output/entry.txt."""
import os

ENTRY = (
    "I only flipped the feature flag for 1% of users; unfortunately the "
    "flag was 'purge the session cache' and the 1% was everyone logged in, so technically the rollout worked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
