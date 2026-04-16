# Image Hash

A simple Python script to compute a hash for an image file based on the image file contents, not its file name.

## Concept

This script reads the raw bytes of an image file and computes a cryptographic hash (SHA-256 by default). The hash is derived from the image data itself, so if the file name changes but the contents remain the same, the hash stays identical.

This is useful for:
- detecting duplicate images
- verifying image integrity
- comparing images by file content rather than by name

> Note: This script hashes the binary contents of the image file. It does not inspect the visual pixels or normalize metadata. Two differently encoded images with the same visible content may still produce different hashes.

## Usage

Print only the hash digest:

```bash
python3 hash_image.py path/to/image.jpg
```

Save the image using the hash as a filename in a destination directory:

```bash
python3 hash_image.py path/to/image.jpg /path/to/destination/
```

The image will be saved as `/path/to/destination/<hash>.jpg`.

### Specify a different algorithm

```bash
python3 hash_image.py path/to/image.png /path/to/destination/ --algorithm sha512
```

## Output

The script prints the hash digest to standard output, for example:

```text
3c8ea8f5f7f3a5d25596432b5b9de589f5d1ff943befcd5f3a4a0f65159797f0
```

## Requirements

- Python 3.6+

No external libraries are required.
