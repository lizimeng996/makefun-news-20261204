"""Publish news.png to /output/entry.png and report its size in bytes."""

from pathlib import Path
import shutil


def publish_entry(source, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)


def main():
    source = Path(__file__).resolve().with_name("news.png")
    output = Path("/output/entry.png")
    publish_entry(source, output)
    print(f"{output}: {output.stat().st_size} bytes")


if __name__ == "__main__":
    main()
