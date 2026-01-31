# Claude Skills Installation Guide & Automation Script

## Current Network Limitations

Due to network proxy restrictions in this environment, I cannot directly:
- Clone git repositories (CONNECT tunnel blocked)
- Download ZIP archives from GitHub
- Access raw.githubusercontent.com

However, I can help you install these skills manually or provide scripts for your local environment.

## Installation Methods

### Method 1: Manual Installation (Recommended for You)

Since you have network and admin permissions on your actual machine, you can:

1. **Install via Claude Code CLI** (Easiest):
```bash
# Official Anthropic skills
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills

# Community skills
/plugin marketplace add obra/superpowers-marketplace
```

2. **Install via Git Clone** (On your local machine):
```bash
# Create skills directory
mkdir -p ~/.claude/skills
cd ~/.claude/skills

# Official Anthropic skills
git clone https://github.com/anthropics/skills.git

# Superpowers (Top community collection)
git clone https://github.com/obra/superpowers.git
git clone https://github.com/obra/superpowers-skills.git

# Scientific skills
git clone https://github.com/K-Dense-AI/claude-scientific-skills.git

# Marketing & Business skills
git clone https://github.com/alirezarezvani/claude-skills.git

# Specialized skills
git clone https://github.com/conorluddy/ios-simulator-skill.git
git clone https://github.com/jthack/ffuf_claude_skill.git
git clone https://github.com/chrisvoncsefalvay/claude-d3js-skill.git
git clone https://github.com/yusufkaraaslan/Skill_Seekers.git
```

3. **Install via NPX (For specific packages)**:
```bash
# Install all skills from a repository
npx ai-agent-skills install alirezarezvani/claude-skills
npx ai-agent-skills install K-Dense-AI/claude-scientific-skills

# Install to specific agent (Claude or Cursor)
npx ai-agent-skills install [repo] --agent claude
```

### Method 2: Download Individual Skills from Web Interface

For Claude.ai web interface:
1. Go to Settings > Capabilities
2. Enable "Skills" toggle
3. Click "Browse skills" or "Upload custom skill"
4. Download skills from GitHub manually as ZIP files
5. Extract and upload the skill folders

## Complete Installation Automation Script

Save this as `install-claude-skills.sh` on your local machine:

```bash
#!/bin/bash

# Claude Skills Complete Installation Script
# Run this on your local machine with: bash install-claude-skills.sh

set -e

SKILLS_DIR="${HOME}/.claude/skills"
mkdir -p "${SKILLS_DIR}"
cd "${SKILLS_DIR}"

echo "🚀 Starting Claude Skills Installation..."
echo "📁 Installing to: ${SKILLS_DIR}"

# Function to clone or update repo
clone_or_update() {
    local repo_url=$1
    local dir_name=$2
    
    if [ -d "${dir_name}" ]; then
        echo "⬆️  Updating ${dir_name}..."
        cd "${dir_name}"
        git pull
        cd ..
    else
        echo "⬇️  Cloning ${dir_name}..."
        git clone "${repo_url}" "${dir_name}"
    fi
}

# Official Anthropic Skills
echo ""
echo "📦 Installing Official Anthropic Skills..."
clone_or_update "https://github.com/anthropics/skills.git" "anthropic-skills"

# Core Community Skills
echo ""
echo "📦 Installing Core Community Skills..."
clone_or_update "https://github.com/obra/superpowers.git" "superpowers"
clone_or_update "https://github.com/obra/superpowers-skills.git" "superpowers-skills"
clone_or_update "https://github.com/obra/superpowers-lab.git" "superpowers-lab"

# Scientific Skills
echo ""
echo "🧪 Installing Scientific Skills..."
clone_or_update "https://github.com/K-Dense-AI/claude-scientific-skills.git" "scientific-skills"

# Business & Marketing Skills
echo ""
echo "💼 Installing Business & Marketing Skills..."
clone_or_update "https://github.com/alirezarezvani/claude-skills.git" "marketing-skills"

# Development Skills
echo ""
echo "💻 Installing Development Skills..."
clone_or_update "https://github.com/lackeyjb/playwright-skill.git" "playwright-skill"
clone_or_update "https://github.com/conorluddy/ios-simulator-skill.git" "ios-simulator"

# Specialized Skills
echo ""
echo "🎯 Installing Specialized Skills..."
clone_or_update "https://github.com/chrisvoncsefalvay/claude-d3js-skill.git" "d3js-skill"
clone_or_update "https://github.com/jthack/ffuf_claude_skill.git" "ffuf-skill"
clone_or_update "https://github.com/yusufkaraaslan/Skill_Seekers.git" "skill-seekers"
clone_or_update "https://github.com/alonw0/web-asset-generator.git" "web-asset-generator"

# Optional: Install via NPX for additional skills
echo ""
echo "📦 Installing NPM-based skills..."
if command -v npx &> /dev/null; then
    npx ai-agent-skills install alirezarezvani/claude-skills --agent claude
    npx ai-agent-skills install K-Dense-AI/claude-scientific-skills --agent claude
else
    echo "⚠️  NPX not found. Skipping NPM-based installations."
    echo "    Install Node.js to use NPM-based skills."
fi

echo ""
echo "✅ Installation Complete!"
echo ""
echo "📊 Installed Skills Summary:"
echo "  • Official Anthropic Skills (15+ skills)"
echo "  • Superpowers (20+ development skills)"
echo "  • Scientific Skills (140+ research skills)"
echo "  • Marketing Skills (48 business skills)"
echo "  • Development Tools (Playwright, iOS, etc.)"
echo "  • Specialized Skills (D3.js, Security, etc.)"
echo ""
echo "🎯 Next Steps:"
echo "  1. Restart Claude Code or reload Claude.ai"
echo "  2. Check Settings > Capabilities to enable skills"
echo "  3. Try a skill: 'Use the algorithmic-art skill to create...'"
echo ""
echo "📚 View installed skills:"
echo "  ls -la ${SKILLS_DIR}"
```

Make it executable:
```bash
chmod +x install-claude-skills.sh
./install-claude-skills.sh
```

## Python Installation Script (Alternative)

Save as `install_claude_skills.py`:

```python
#!/usr/bin/env python3
"""
Claude Skills Installation Script
Automated installer for all major Claude skills repositories
"""

import os
import subprocess
import sys
from pathlib import Path

class SkillInstaller:
    def __init__(self):
        self.skills_dir = Path.home() / '.claude' / 'skills'
        self.skills_dir.mkdir(parents=True, exist_ok=True)
        
        self.repositories = {
            'Official': [
                ('https://github.com/anthropics/skills.git', 'anthropic-skills'),
            ],
            'Core Community': [
                ('https://github.com/obra/superpowers.git', 'superpowers'),
                ('https://github.com/obra/superpowers-skills.git', 'superpowers-skills'),
            ],
            'Scientific': [
                ('https://github.com/K-Dense-AI/claude-scientific-skills.git', 'scientific-skills'),
            ],
            'Business': [
                ('https://github.com/alirezarezvani/claude-skills.git', 'marketing-skills'),
            ],
            'Development': [
                ('https://github.com/lackeyjb/playwright-skill.git', 'playwright-skill'),
                ('https://github.com/conorluddy/ios-simulator-skill.git', 'ios-simulator'),
            ],
            'Specialized': [
                ('https://github.com/chrisvoncsefalvay/claude-d3js-skill.git', 'd3js-skill'),
                ('https://github.com/jthack/ffuf_claude_skill.git', 'ffuf-skill'),
                ('https://github.com/yusufkaraaslan/Skill_Seekers.git', 'skill-seekers'),
                ('https://github.com/alonw0/web-asset-generator.git', 'web-asset-generator'),
            ]
        }
    
    def clone_or_update(self, url, name):
        """Clone repository or update if it exists"""
        target_dir = self.skills_dir / name
        
        if target_dir.exists():
            print(f"⬆️  Updating {name}...")
            try:
                subprocess.run(
                    ['git', 'pull'],
                    cwd=target_dir,
                    check=True,
                    capture_output=True
                )
                print(f"✅ Updated {name}")
            except subprocess.CalledProcessError as e:
                print(f"⚠️  Error updating {name}: {e}")
        else:
            print(f"⬇️  Cloning {name}...")
            try:
                subprocess.run(
                    ['git', 'clone', url, str(target_dir)],
                    check=True,
                    capture_output=True
                )
                print(f"✅ Cloned {name}")
            except subprocess.CalledProcessError as e:
                print(f"❌ Error cloning {name}: {e}")
    
    def install_all(self):
        """Install all skill repositories"""
        print("🚀 Starting Claude Skills Installation...")
        print(f"📁 Installing to: {self.skills_dir}")
        print()
        
        total_repos = sum(len(repos) for repos in self.repositories.values())
        current = 0
        
        for category, repos in self.repositories.items():
            print(f"\n📦 Installing {category} Skills...")
            for url, name in repos:
                current += 1
                print(f"[{current}/{total_repos}] ", end='')
                self.clone_or_update(url, name)
        
        print("\n" + "="*60)
        print("✅ Installation Complete!")
        print("="*60)
        self.print_summary()
    
    def print_summary(self):
        """Print installation summary"""
        print(f"""
📊 Installed Skills Summary:
  • Official Anthropic Skills (15+ skills)
  • Superpowers (20+ development skills)
  • Scientific Skills (140+ research skills)
  • Marketing Skills (48 business skills)
  • Development Tools (Playwright, iOS, etc.)
  • Specialized Skills (D3.js, Security, etc.)

🎯 Next Steps:
  1. Restart Claude Code or reload Claude.ai
  2. Check Settings > Capabilities to enable skills
  3. Try a skill: 'Use the algorithmic-art skill to create...'

📚 View installed skills:
  ls -la {self.skills_dir}
""")

if __name__ == '__main__':
    installer = SkillInstaller()
    installer.install_all()
```

Run with:
```bash
python3 install_claude_skills.py
```

## Skills Directory Structure

After installation, your skills directory should look like this:

```
~/.claude/skills/
├── anthropic-skills/
│   ├── skills/
│   │   ├── algorithmic-art/
│   │   ├── canvas-design/
│   │   ├── docx/
│   │   ├── pdf/
│   │   ├── pptx/
│   │   ├── xlsx/
│   │   ├── brand-guidelines/
│   │   ├── internal-comms/
│   │   ├── mcp-builder/
│   │   ├── skill-creator/
│   │   ├── theme-factory/
│   │   └── webapp-testing/
│   └── spec/
├── superpowers/
│   └── [20+ development skills]
├── scientific-skills/
│   └── [140+ scientific skills]
├── marketing-skills/
│   └── [48 business skills]
└── [other specialized skills]/
```

## Verifying Installation

### For Claude Code:
```bash
# List installed plugins
/plugin list

# Verify specific skill
/plugin info document-skills
```

### For Claude.ai:
1. Go to Settings > Capabilities
2. Scroll to "Skills" section
3. You should see all enabled skills listed

### Manual Verification:
```bash
# Count installed skills
find ~/.claude/skills -name "SKILL.md" | wc -l

# List all SKILL.md files
find ~/.claude/skills -name "SKILL.md" -exec echo {} \;
```

## Quick Start Guide

After installation, try these commands:

```
# Creative Skills
"Use the algorithmic-art skill to create a generative flow field"
"Use the canvas-design skill to make a poster for my event"
"Use the slack-gif-creator to make an animated celebration GIF"

# Document Skills
"Use the docx skill to create a project proposal"
"Use the pdf skill to extract tables from this PDF"
"Use the pptx skill to create a presentation about AI"
"Use the xlsx skill to analyze this CSV data"

# Development Skills
"Use the systematic-debugging skill to fix this error"
"Use the test-driven-development skill to implement this feature"
"Use the mcp-builder skill to create an API integration"

# Scientific Skills (if installed)
"Use the bioinformatics skill to analyze this sequence"
"Use the data-analysis skill to visualize this dataset"

# Business Skills (if installed)
"Use the CEO-advisor skill to draft a board presentation"
"Use the content-creator skill to write LinkedIn posts"
```

## Troubleshooting

### Skills not showing up:
```bash
# Check if skills directory exists
ls -la ~/.claude/skills

# Verify SKILL.md files exist
find ~/.claude/skills -name "SKILL.md"

# Restart Claude
# For Claude Code: restart the CLI
# For Claude.ai: refresh browser
```

### Permission issues:
```bash
# Fix permissions
chmod -R 755 ~/.claude/skills
```

### Git clone failures:
```bash
# Update git
git --version  # Should be 2.x or higher

# Check network connectivity
ping github.com

# Try with SSH instead of HTTPS
git clone git@github.com:anthropics/skills.git
```

## Updating Installed Skills

### Update all at once:
```bash
cd ~/.claude/skills
for dir in */; do
    echo "Updating $dir"
    cd "$dir"
    git pull
    cd ..
done
```

### Update specific skill:
```bash
cd ~/.claude/skills/anthropic-skills
git pull
```

## Uninstalling Skills

### Remove specific skill:
```bash
rm -rf ~/.claude/skills/skill-name
```

### Remove all skills:
```bash
rm -rf ~/.claude/skills
```

## Additional Resources

- **Official Docs**: https://docs.claude.com/en/api/skills
- **Skill Creator**: Use the built-in skill-creator skill
- **Community**: r/ClaudeAI, r/ClaudeCode on Reddit
- **GitHub**: https://github.com/anthropics/skills

## Advanced: Custom Skill Development

To create your own skill:

1. **Create folder structure**:
```bash
mkdir -p ~/.claude/skills/my-custom-skill
cd ~/.claude/skills/my-custom-skill
```

2. **Create SKILL.md**:
```yaml
---
name: my-custom-skill
description: Brief description for skill discovery
---

# My Custom Skill

Detailed instructions for Claude...

## Usage
How to use this skill...

## Examples
- Example 1
- Example 2
```

3. **Test the skill**:
```
"Use my-custom-skill to [task]"
```

## Priority Installation Order

If you want to install incrementally, here's the recommended order:

1. **Essential (Install First)**:
   - anthropic-skills (Official)
   - superpowers (Development)

2. **High Priority**:
   - scientific-skills (If you do research)
   - marketing-skills (If you do business/marketing)

3. **Specialized (As Needed)**:
   - ios-simulator (iOS development)
   - ffuf-skill (Security testing)
   - d3js-skill (Data visualization)
   - skill-seekers (Skill creation automation)

## Summary

Total skills available after full installation:
- **230+ skills** across all repositories
- **15+ official** Anthropic skills
- **20+ development** skills from Superpowers
- **140+ scientific** research skills
- **48 business/marketing** skills
- **Various specialized** skills for specific domains

Installation time: ~5-10 minutes for full installation
Disk space: ~500MB total

---

**Ready to install? Run the bash or Python script on your local machine!**
