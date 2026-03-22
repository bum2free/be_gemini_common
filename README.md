# Gemini BE Common Module

This directory contains shared Python modules used across multiple Gemini CLI backend services.

## Installation

To install this package in editable mode (so changes to the code are immediately reflected without reinstalling), run the following command from the **project root**:

```bash
pip install -e ./common
```

## Included Modules

- `be_gemini_parser`: A stateful parser for handling the streaming JSON output of the Gemini CLI, facilitating the separation of "thinking logs" from final answers.
