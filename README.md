# Changelog Generator

Generate a structured CHANGELOG.md from git history.

## Quick Start

```bash
# Run the changelog generator
python changelog_generator.py
```

## Setup (3 steps)

1. **Install dependencies** (none required - uses only Python standard library)
2. **Run in your git repository**: `python /path/to/changelog_generator.py`
3. **Check the generated CHANGELOG.md**

## Features

- ✅ Fetches commits since the last git tag
- ✅ Auto-categorizes into: Added, Fixed, Changed, Removed
- ✅ Outputs properly formatted CHANGELOG.md
- ✅ Supports conventional commits format

## Example Output

```markdown
# Changelog

## [1.0.0] - 2026-03-29

### Added
- New feature for user authentication

### Fixed
- Bug in password reset flow

### Changed
- Updated dependencies

### Removed
- Deprecated API endpoints
```

## Requirements

- Python 3.7+
- Git repository

## License

MIT
