---
name: changelog-generator
description: Generate a structured CHANGELOG.md from git history. Automatically categorizes commits into Added, Fixed, Changed, Removed sections.
metadata:
  version: "1.0.0"
  author: "clawctrl1"
---

# Changelog Generator

Generate a structured CHANGELOG.md from git history.

## Usage

```bash
# Run the changelog generator
python changelog_generator.py
```

## Setup

1. Ensure Python 3.7+ is installed
2. Run `python changelog_generator.py`
3. The script will generate CHANGELOG.md in the current directory

## Features

- Fetches commits since the last git tag
- Auto-categorizes commits into: Added, Fixed, Changed, Removed
- Outputs properly formatted CHANGELOG.md
- Supports conventional commits format
