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

If you run the script without arguments, it prompts for both paths and asks whether to use a short grouped hash filename:

```bash
python3 hash_image.py
```

Then enter:
- `Enter image path:` for the source image file
- `Enter destination directory:` for the save location
- `Use short grouped hash filename? [y/N]:` to choose short or full hash

Save the image using the hash as a filename in a destination directory directly:

```bash
python3 hash_image.py path/to/image.jpg /path/to/destination/
```

The image will be saved as `/path/to/destination/<hash>.jpg`.

### Specify a different algorithm

```bash
python3 hash_image.py path/to/image.png /path/to/destination/ --algorithm sha512
```

### Use a short grouped hash

```bash
python3 hash_image.py path/to/image.jpg /path/to/destination/ --short
```

This saves the file as `/path/to/destination/aaaa-bbbb-cccc.jpg` using the first 12 characters of the computed digest.

### Customize the short group format

```bash
python3 hash_image.py path/to/image.jpg /path/to/destination/ --group-format 4-4-4
```

You can replace `4-4-4` with any hyphen-separated positive integer groups, such as `6-6`.

## Output

The script prints the hash digest to standard output, for example:

```text
3c8ea8f5f7f3a5d25596432b5b9de589f5d1ff943befcd5f3a4a0f65159797f0
```

## Requirements

- Python 3.6+

No external libraries are required.
