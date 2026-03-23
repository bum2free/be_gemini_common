# Gemini BE Common Module

This directory contains shared Python modules used across multiple Gemini CLI backend services.

## Repository Information

This package is now hosted in its own repository:
[https://github.com/bum2free/be_gemini_common](https://github.com/bum2free/be_gemini_common)

## Installation

### Standard Installation

The services can install this package automatically via their `requirements.txt`, which includes:

```bash
be-gemini-common @ git+https://github.com/bum2free/be_gemini_common.git
```

### Local Development

For local development and testing of changes to this module, install it in editable mode:

```bash
pip install -e .
```

## Included Modules

- `be_gemini_parser`: A stateful parser for handling the streaming JSON output of the Gemini CLI, facilitating the separation of "thinking logs" from final answers.
