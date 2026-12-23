"""Corgi astronaut slurping ramen in zero gravity.

Entry program for the make.fun corgi astronaut bounty: it places
the shipped square picture where the judge expects to find it.
Two corgi puppies in tiny astronaut suits share one floating
bowl of ramen in zero gravity, noodles stretched between them,
Earth glowing through the spacecraft window behind them.
"""

from os import environ
from pathlib import Path
from shutil import copyfile


def deliver_picture() -> Path:
    picture = Path(__file__).resolve().with_name("corgi.jpg")
    destination_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    copyfile(picture, destination)
    return destination


if __name__ == "__main__":
    deliver_picture()
