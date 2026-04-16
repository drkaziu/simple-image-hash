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

If you run the script without arguments, it prompts only for the source and destination paths. The saved filename defaults to the short grouped hash format `4-4-4-4`.

```bash
python3 hash_image.py
```

Then enter:
- `Enter image path:` for the source image file
- `Enter destination directory:` for the save location

Save the image using the default grouped hash filename in a destination directory directly:

```bash
python3 hash_image.py path/to/image.jpg /path/to/destination/
```

Or use the provided shell wrapper:

```bash
./run_hash_image.sh path/to/image.jpg /path/to/destination/
```

The image will be saved as `/path/to/destination/<hash>.jpg`.

## macOS and Windows (Git Bash / WSL)

This repo includes `run_hash_image.sh`, which works on macOS and on Windows when using Git Bash, WSL, or another Bash-compatible shell.

On macOS:

```bash
./run_hash_image.sh /Users/melon/Desktop/image.png /Users/melon/Desktop/output
```

On Windows Git Bash:

```bash
./run_hash_image.sh /c/Users/melon/Desktop/image.png /c/Users/melon/Desktop/output
```

If `run_hash_image.sh` is not executable, run it with `bash`:

```bash
bash run_hash_image.sh path/to/image.jpg /path/to/destination/
```

### Specify a different algorithm

```bash
python3 hash_image.py path/to/image.png /path/to/destination/ --algorithm sha512
```

### Default grouped hash filename

By default, the script saves the image using the first 16 characters of the computed hash in a `4-4-4-4` grouped format.

For example:

```bash
python3 hash_image.py path/to/image.jpg /path/to/destination/
```

The image will be saved as `/path/to/destination/aaaa-bbbb-cccc-dddd.jpg`.

### Customize the grouped hash format

```bash
python3 hash_image.py path/to/image.jpg /path/to/destination/ --group-format 4-4-4-4
```

You can replace `4-4-4-4` with any hyphen-separated positive integer groups, such as `6-6` or `8-8-8`.

## Output

The script prints the path to the saved image file, for example:

```text
/path/to/destination/3dfd-08be-affc-e7f3.png
```

## Requirements

- Python 3.6+

No external libraries are required.
