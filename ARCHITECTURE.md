# Papilio Image architecture

Read image metadata, validate dimensions, edit frames, resize and encode images with format-specific quality options.

## Usage boundary

Pick output quality per image format. Install OCR or libvips support only for operations using those backends.

## Package boundary

The repository builds `papilio_image` from the directory of the same name at the repository root. Start at [the public API](papilio_image/__init__.py).

The package groups its public code under `conversion.py`, `metadata.py`, `validation.py`.

## Family dependencies

```mermaid
graph LR
    papilio-image --> papilio-files

```

## Import migration

This project owns the `image` functionality extracted from `papilio-files`. Import it through `papilio_image`. [See usage](docs/README.md).
