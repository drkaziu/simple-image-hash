#!/usr/bin/env python3
import argparse
import hashlib
import shutil
from pathlib import Path
from typing import Optional, Tuple


def compute_image_hash(image_path: Path, algorithm: str = "sha256") -> str:
    """Compute a hash of an image file using its binary contents."""
    if not image_path.is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")

    hasher = hashlib.new(algorithm)
    with image_path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):  # read in 8KB chunks
            hasher.update(chunk)

    return hasher.hexdigest()


def save_image_with_hash_name(image_path: Path, destination_dir: Path, digest: str) -> Path:
    """Copy the image to the destination directory using the hash as the file name."""
    destination_dir.mkdir(parents=True, exist_ok=True)
    output_path = destination_dir / f"{digest}{image_path.suffix}"
    shutil.copy2(image_path, output_path)
    return output_path


def parse_group_format(value):
    parts = value.split("-")
    try:
        group_sizes = tuple(int(part) for part in parts if part)
    except ValueError:
        raise argparse.ArgumentTypeError(
            "group-format must be a hyphen-separated list of integers, e.g. 4-4-4"
        )
    if not group_sizes or any(size <= 0 for size in group_sizes):
        raise argparse.ArgumentTypeError(
            "group-format values must be positive integers"
        )
    return group_sizes


def normalize_path_input(value: str) -> str:
    value = value.strip()
    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
        value = value[1:-1]
    return value.strip()


def format_short_digest(digest: str, group_sizes):
    total_length = sum(group_sizes)
    if total_length > len(digest):
        raise ValueError(
            "Group format is too long for the selected hash digest"
        )
    output = []
    cursor = 0
    for size in group_sizes:
        output.append(digest[cursor:cursor + size])
        cursor += size
    return "-".join(output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compute a hash value for an image file based on its contents."
    )
    parser.add_argument(
        "image",
        type=Path,
        nargs="?",
        help="Path to the image file to hash",
    )
    parser.add_argument(
        "-a",
        "--algorithm",
        default="sha256",
        choices=hashlib.algorithms_guaranteed,
        help="Hash algorithm to use (default: sha256)",
    )
    parser.add_argument(
        "--group-format",
        default="4-4-4-4",
        type=parse_group_format,
        help="Grouping format for short hash output. Default is 4-4-4-4.",
    )
    parser.add_argument(
        "output_dir",
        type=Path,
        nargs="?",
        help="Destination directory where the image will be saved using the hash as the file name",
    )
    return parser.parse_args()


def normalize_path(path: Path) -> Path:
    return path.expanduser()


def prompt_for_paths(image: Optional[Path], output_dir: Optional[Path]) -> Tuple[Path, Path]:
    if image is None:
        raw_image = input("Enter image path: ")
        image = Path(normalize_path_input(raw_image)).expanduser()
    else:
        image = normalize_path(image)

    if output_dir is None:
        raw_output = input("Enter destination directory: ")
        output_dir = Path(normalize_path_input(raw_output)).expanduser()
    else:
        output_dir = normalize_path(output_dir)

    return image, output_dir


def main() -> None:
    args = parse_args()
    try:
        image_path, output_dir = prompt_for_paths(args.image, args.output_dir)
        digest = compute_image_hash(image_path, args.algorithm)
        digest = format_short_digest(digest, args.group_format)
        output_path = save_image_with_hash_name(image_path, output_dir, digest)
        print(output_path)
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
