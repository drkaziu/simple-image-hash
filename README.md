# Image Hash

A macOS-ready Python utility for hashing images and saving them with a deterministic filename derived from image contents.

## Overview

I created this program because I wanted a consistent image name generator for my blog posts. It computes a hash from the raw bytes of an image file and saves a copy using that hash as the filename.

This project is designed for macOS and is intended to be used via the provided Bash launcher.

This repository was created with help from AI agents / chatbots to speed development and improve documentation.

### Key benefits

- Detect duplicate images regardless of filename
- Preserve identity through file renames
- Generate short, readable filenames from image content

> Note: This tool hashes file bytes only. It does not perform image normalization, metadata stripping, or perceptual comparison.

## What is hashing?

Hashing is a way to convert data into a fixed-length string of characters. For this project, the raw bytes of the image file are fed into a cryptographic hash function (SHA-256 by default), which produces a unique digest for that file content. If the image contents change, the hash changes too, but if only the filename changes, the hash stays the same.

Good hash functions are designed to be fast, deterministic, and difficult to reverse. That makes them useful for content-based filenames, integrity checks, and duplicate detection.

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

The script accepts quoted input and `~` expansion, for example:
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