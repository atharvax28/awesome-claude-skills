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
                ('https://github.com/obra/superpowers-lab.git', 'superpowers-lab'),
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
                ('https://github.com/sanjay3290/jules.git', 'jules-integration'),
                ('https://github.com/mvanhorn/last30days-skill.git', 'last30days-research'),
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
  • Specialized Skills (D3.js, Security, Jules, etc.)

🎯 Next Steps:
  1. Restart Claude Code or reload Claude.ai
  2. Check Settings > Capabilities to enable skills
  3. Try a skill: 'Use the algorithmic-art skill to create...'

📚 View installed skills:
  ls -la {self.skills_dir}

💡 Quick Start Examples:
  • "Use the systematic-debugging skill to fix this bug"
  • "Use the TDD skill to implement this feature"
  • "Use the canvas-design skill to create a poster"
  • "Use the scientific-analysis skill to visualize data"
""")
    
    def list_installed(self):
        """List all installed skills"""
        print("\n📋 Installed Skills:")
        for category, repos in self.repositories.items():
            print(f"\n{category}:")
            for _, name in repos:
                target_dir = self.skills_dir / name
                if target_dir.exists():
                    skill_files = list(target_dir.rglob('SKILL.md'))
                    print(f"  ✅ {name} ({len(skill_files)} skill(s))")
                else:
                    print(f"  ❌ {name} (not installed)")

if __name__ == '__main__':
    installer = SkillInstaller()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--list':
        installer.list_installed()
    else:
        installer.install_all()
