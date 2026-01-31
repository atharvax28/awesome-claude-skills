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
