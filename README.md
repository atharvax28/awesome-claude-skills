# Awesome Claude Skills

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> A curated list of **240+** Claude skills with one-command installation. Document suite, development workflows, scientific research, business tools, and creative skills—all in one place.

**One-line install:** `bash install-claude-skills.sh` → 5–10 minutes → done.

---

## Table of Contents

- [Quick Start](#-quick-start)
- [What You Get](#-what-you-get)
- [Skill Categories](#-skill-categories)
- [Installation](#-installation)
- [Documentation](#-documentation)
- [Starter Packs](#-starter-packs)
- [Contributing](#-contributing)
- [License](#-license)

---

## Quick Start

```bash
# Clone this repo
git clone https://github.com/YOUR_USERNAME/awesome-claude-skills.git   # replace YOUR_USERNAME with your GitHub username
cd awesome-claude-skills

# One-command install (Bash)
bash install-claude-skills.sh

# Or use Python
python3 install_claude_skills.py
```

Then restart Claude (Code or claude.ai) and try: *"Use the algorithmic-art skill to create a flow field"*.

---

## What You Get

| Category | Count | Description |
|----------|-------|-------------|
| **Official Anthropic** | 15+ | docx, pdf, pptx, xlsx, mcp-builder, algorithmic-art, brand-guidelines, skill-creator |
| **Superpowers (obra)** | 20+ | TDD, systematic debugging, git worktrees, code review, architecture |
| **Scientific (K-Dense)** | 140+ | Bioinformatics, cheminformatics, ML, clinical research, data viz |
| **Business & Marketing** | 48 | Content creator, CEO/CTO advisor, product strategy, SEO, design system |
| **Specialized** | 20+ | Playwright, iOS simulator, D3.js, FFUF, Skill Seekers, web assets |

**Total: 240+ skills** · ~420MB · Works with Claude Pro, Max, Team, Enterprise

---

## Skill Categories

### Official & Document

| Skill | Use When |
|-------|----------|
| [docx](https://github.com/anthropics/skills) | Word documents, tracked changes |
| [pdf](https://github.com/anthropics/skills) | PDF extraction, forms, merge/split |
| [pptx](https://github.com/anthropics/skills) | PowerPoint decks, layouts |
| [xlsx](https://github.com/anthropics/skills) | Excel, CSV, formulas, charts |
| [skill-creator](https://github.com/anthropics/skills) | Build your own skills |
| [mcp-builder](https://github.com/anthropics/skills) | Create MCP servers |
| [brand-guidelines](https://github.com/anthropics/skills) | Apply branding to outputs |

### Development & Engineering

| Skill | Source | Use When |
|-------|--------|----------|
| systematic-debugging | [superpowers](https://github.com/obra/superpowers) | Root-cause bug fixing |
| test-driven-development | [superpowers](https://github.com/obra/superpowers) | TDD workflow |
| git-worktrees | [superpowers](https://github.com/obra/superpowers) | Isolated branch work |
| webapp-testing | [anthropics](https://github.com/anthropics/skills) | Playwright, UI testing |
| playwright-skill | [playwright-skill](https://github.com/lackeyjb/playwright-skill) | Browser automation |
| ios-simulator | [ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) | iOS app testing |
| ffuf-web-fuzzing | [ffuf_claude_skill](https://github.com/jthack/ffuf_claude_skill) | Security / pentesting |
| build-rattle | [Understanding Rattle](https://github.com/Devanshupardeshi/understanding-rattle) | AI agents use 11 chapters to build full Rattle applications from a user brief. |

### Scientific & Research

| Domain | Source | Highlights |
|--------|--------|------------|
| Bioinformatics, ML, clinical | [K-Dense scientific skills](https://github.com/K-Dense-AI/claude-scientific-skills) | Scanpy, RDKit, Biopython, publication figures |
| Data viz | [d3js-skill](https://github.com/chrisvoncsefalvay/claude-d3js-skill) | D3.js charts and dashboards |

### Creative & Design

| Skill | Use When |
|-------|----------|
| algorithmic-art | p5.js flow fields, particles, generative art |
| canvas-design | Posters, graphics, PNG/PDF art |
| theme-factory | 10 themes + custom styling |
| slack-gif-creator | Animated GIFs for Slack |
| web-asset-generator | Favicons, app icons, Open Graph images |

### Business & Marketing

| Skill | Source | Use When |
|-------|--------|----------|
| content-creator, CEO/CTO advisor | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | LinkedIn, board decks, product strategy |
| 48 skills total | Same repo | SEO, design system, user research, roadmaps |

### Productivity & Tools

| Skill | Use When |
|-------|----------|
| Skill Seekers | [Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) | Turn docs/PDFs/GitHub projects into skills |
| last30days-research | [last30days-skill](https://github.com/mvanhorn/last30days-skill) | Recent Reddit/X research |
| jules-integration | [jules](https://github.com/sanjay3290/jules) | Delegate to Google Jules AI |

---

## Installation

### Option 1: Bash script (recommended)

```bash
bash install-claude-skills.sh
```

Installs to `~/.claude/skills`. Updates existing clones with `git pull`.

### Option 2: Python script

```bash
python3 install_claude_skills.py
```

List installed only: `python3 install_claude_skills.py --list`

### Option 3: Claude Code CLI

```bash
/plugin marketplace add anthropics/skills
/plugin marketplace add obra/superpowers-marketplace
/plugin install document-skills@anthropic-agent-skills
```

### Option 4: NPM (per-repo)

```bash
npx ai-agent-skills install alirezarezvani/claude-skills
npx ai-agent-skills install K-Dense-AI/claude-scientific-skills
```

### Verify

```bash
find ~/.claude/skills -name "SKILL.md" | wc -l
```

Restart Claude (Code or refresh claude.ai) and check **Settings → Capabilities**.

---

## Documentation

| File | Description |
|------|-------------|
| [**INSTALLATION_GUIDE.md**](INSTALLATION_GUIDE.md) | Full install options, troubleshooting, directory layout, custom skills |
| [**docs/COMPREHENSIVE_GUIDE.md**](docs/COMPREHENSIVE_GUIDE.md) | Curated guide: categories, priorities, comparisons, links |
| [**docs/QUICK_REFERENCE.md**](docs/QUICK_REFERENCE.md) | One-page cheat sheet and starter packs |

---

## Starter Packs

**Developers:** systematic-debugging, test-driven-development, mcp-builder, webapp-testing, git-worktrees  

**Scientists:** K-Dense scientific skills, data-visualization, doc-coauthoring  

**Business:** alirezarezvani suite, content-creator, brand-guidelines, internal-comms  

**Creatives:** algorithmic-art, canvas-design, theme-factory, slack-gif-creator  

**Top 10 for everyone:** systematic-debugging, TDD, docx/pdf/pptx/xlsx, algorithmic-art, mcp-builder, brand-guidelines, internal-comms, skill-creator, data-analysis, content-creator  

---

## Contributing

Suggestions and PRs are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines (adding skills, fixing links, improving docs).

---

## License

This list and scripts are [MIT](LICENSE). Each linked skill repository has its own license.

---

## Acknowledgments

- [Anthropic](https://github.com/anthropics/skills) — Official skills  
- [obra](https://github.com/obra/superpowers) — Superpowers  
- [K-Dense-AI](https://github.com/K-Dense-AI/claude-scientific-skills) — Scientific skills  
- [alirezarezvani](https://github.com/alirezarezvani/claude-skills) — Business & marketing  
- All maintainers and contributors of the linked repos  

**Awesome Claude Skills** — one repo, one command, 240+ skills.

---

## For GitHub

**Suggested repository description:**  
`Curated list of 240+ Claude skills with one-command install. Document suite, dev, scientific, business, creative.`

**Suggested topics:**  
`claude` `claude-skills` `anthropic` `awesome-list` `skills` `ai` `automation`
