# Contributing to Awesome Claude Skills

Thanks for considering contributing. This project is a curated list plus install scripts; we welcome improvements to both.

## How to Contribute

### Adding a skill or repository

1. **Check it belongs**: Skills should work with Claude (Code, claude.ai, or API) and have a clear `SKILL.md` or equivalent.
2. **Pick the right section** in the README:
   - Official & Document
   - Development & Engineering
   - Scientific & Research
   - Creative & Design
   - Business & Marketing
   - Productivity & Tools
3. **Format**:
   - Use the existing table format.
   - Include: name, source (repo URL), and a short “use when” or description.
4. **Optional**: Add the repo to `install-claude-skills.sh` and `install_claude_skills.py` under the right category so one-command install includes it.

### Updating install scripts

- **Bash** (`install-claude-skills.sh`): Add a `clone_or_update "URL" "folder-name"` call in the right section.
- **Python** (`install_claude_skills.py`): Add a `('url', 'folder-name')` tuple to the right category in `self.repositories`.

Keep the same structure so both scripts stay in sync.

### Documentation

- **INSTALLATION_GUIDE.md**: Installation methods, troubleshooting, directory layout, custom skills.
- **docs/COMPREHENSIVE_GUIDE.md**: Deeper curation, priorities, comparisons.
- **docs/QUICK_REFERENCE.md**: One-page cheat sheet and starter packs.

Fix typos, update links, and add new skills or sections as needed.

## Pull request process

1. Fork the repo and create a branch (`git checkout -b add/skill-name` or `fix/short-fix-name`).
2. Make your changes (README, scripts, and/or docs).
3. Run any relevant checks (e.g. `bash install-claude-skills.sh` in a clean dir if you changed scripts).
4. Commit with a clear message (e.g. `Add X skill`, `Fix install path for Y`).
5. Open a Pull Request with a short description of what you changed and why.
6. We’ll review and may ask for small edits.

## Code of conduct

- Be respectful and constructive.
- Focus on skills and tooling that are publicly available and safe to use.
- Do not add skills that violate licenses or that are clearly malicious.

## Questions

Open an issue for:

- Suggestions for new skills or categories
- Bug reports for the install scripts
- Documentation improvements or unclear instructions

Thanks for helping keep this list and installer useful for everyone.
