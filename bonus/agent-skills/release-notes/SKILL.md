---
name: release-notes
description: Write release notes in the team's format. Use when asked for release notes, a changelog entry, or "what changed".
---

# Release notes

Write release notes in exactly this format:

```
## <version or "Unreleased"> – <date YYYY-MM-DD>

### ✨ New
- <one line per new feature, user's point of view>

### 🐛 Fixed
- <one line per fix: what was wrong, not how it was fixed>

### 🙏 Thanks
- <who reported or helped, or "the whole team">
```

Rules:
- Find what changed with `git log --oneline` and `git diff`, not by guessing.
- Leave out a section that would be empty, except Thanks.
- No marketing words ("exciting", "powerful").
