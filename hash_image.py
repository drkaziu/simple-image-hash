#!/usr/bin/env python3
import argparse
import hashlib
import shutil
from pathlib import Path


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


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compute a hash value for an image file based on its contents."
    )
    parser.add_argument(
        "image",
        type=Path,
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
        "output_dir",
        type=Path,
        nargs="?",
        help="Destination directory where the image will be saved using the hash as the file name",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    try:
        digest = compute_image_hash(args.image, args.algorithm)
        if args.output_dir:
            output_path = save_image_with_hash_name(args.image, args.output_dir, digest)
            print(output_path)
        else:
            print(digest)
    except FileNotFoundError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
