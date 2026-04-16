# Image Hash

A macOS-ready Python utility for hashing images and saving them with a deterministic filename derived from image contents.

## Overview

This project computes a hash from the raw bytes of an image file and saves a copy using that hash as the filename. It is designed for macOS and is intended to be used via the provided Bash launcher.

### Key benefits

- Detect duplicate images regardless of filename
- Preserve identity through file renames
- Generate short, readable filenames from image content

> Note: This tool hashes file bytes only. It does not perform image normalization, metadata stripping, or perceptual comparison.

## Requirements

- macOS
- Python 3.6 or newer
- Bash shell (default on macOS)

## Installation

Clone or copy the repository to your Mac, then make the launcher executable:

```bash
chmod +x run_hash_image.sh
```

## Usage

### Run via macOS launcher

Use the provided launcher command on macOS:

```bash
./run_hash_image.sh path/to/image.jpg /path/to/destination/
```

If you launch this from Terminal, the shell will exit when the command completes. If your terminal shows messages like `Saving session...` or `Process completed`, that means the shell session has ended normally.

### Interactive mode

Run without arguments to enter the source and destination paths interactively:

```bash
./run_hash_image.sh
```

Then enter:
- `Enter image path:` for the source image file
- `Enter destination directory:` for the save location

The script accepts quoted input, for example:
- `"/Users/melon/Desktop/image.png"`
- `'~/Desktop/output'`

### Supported file types

This tool hashes raw bytes, so it can process any file type. Typical image formats include:
- JPEG / JPG
- PNG
- GIF
- BMP
- TIFF
- WebP
- HEIC

The output copy preserves the original file extension.

### Default filename format

By default, the saved image filename uses the first 16 characters of the computed hash in `4-4-4-4` grouped form.

Example output:

```text
/path/to/destination/3dfd-08be-affc-e7f3.png
```

### Specify a different hash algorithm

```bash
./run_hash_image.sh path/to/image.png /path/to/destination/ --algorithm sha512
```

### Customize the grouped hash format

```bash
./run_hash_image.sh path/to/image.jpg /path/to/destination/ --group-format 4-4-4-4
```

Use any hyphen-separated positive integer groups, such as `6-6` or `8-8-8`.

## Files in this repository

- `hash_image.py` — Python image hashing utility
- `run_hash_image.sh` — macOS Bash launcher wrapper
- `README.md` — project documentation
- `LICENSE` — MIT license
- `.gitignore` — Python/macOS ignore rules

## License

This project is licensed under the MIT License.
