# Claude Skills Quick Reference Card

## 📦 OFFICIAL ANTHROPIC SKILLS (Built-in for Pro/Max)

### Document Skills
| Skill | Use When | Example Command |
|-------|----------|-----------------|
| **docx** | Word documents | "Use docx skill to create a project proposal" |
| **pdf** | PDF manipulation | "Use pdf skill to extract tables from this PDF" |
| **pptx** | PowerPoint presentations | "Use pptx skill to create a slide deck" |
| **xlsx** | Excel spreadsheets | "Use xlsx skill to analyze this CSV data" |

### Creative Skills
| Skill | Use When | Example Command |
|-------|----------|-----------------|
| **algorithmic-art** | Generative art | "Use algorithmic-art to create a flow field" |
| **canvas-design** | Posters/graphics | "Use canvas-design to make an event poster" |
| **slack-gif-creator** | Animated GIFs | "Use slack-gif-creator for a celebration GIF" |
| **theme-factory** | Styling artifacts | "Use theme-factory to apply professional theme" |

### Development Skills
| Skill | Use When | Example Command |
|-------|----------|-----------------|
| **mcp-builder** | Create MCP servers | "Use mcp-builder to create an API integration" |
| **webapp-testing** | Test web apps | "Use webapp-testing to verify this UI" |
| **frontend-design** | Web interfaces | "Use frontend-design for a dashboard" |

### Enterprise Skills
| Skill | Use When | Example Command |
|-------|----------|-----------------|
| **brand-guidelines** | Apply branding | "Use brand-guidelines for Anthropic styling" |
| **internal-comms** | Internal docs | "Use internal-comms to write a status update" |
| **doc-coauthoring** | Tech specs | "Use doc-coauthoring for a design doc" |
| **skill-creator** | Make new skills | "Use skill-creator to build a custom skill" |

---

## 🚀 CORE COMMUNITY SKILLS

### Superpowers (obra) - 20+ Development Skills

| Skill | Purpose | Priority |
|-------|---------|----------|
| **systematic-debugging** | Root cause bug fixing | ⭐⭐⭐⭐⭐ |
| **test-driven-development** | TDD workflow | ⭐⭐⭐⭐⭐ |
| **git-worktrees** | Branch management | ⭐⭐⭐⭐ |
| **subagent-driven-dev** | Task parallelization | ⭐⭐⭐⭐ |
| **code-review** | Review best practices | ⭐⭐⭐⭐ |
| **software-architecture** | Design patterns | ⭐⭐⭐⭐ |
| **aws-best-practices** | AWS development | ⭐⭐⭐⭐ |
| **api-design** | RESTful APIs | ⭐⭐⭐ |
| **database-design** | Schema design | ⭐⭐⭐ |
| **performance-optimization** | Code optimization | ⭐⭐⭐ |

**Commands:**
```bash
/brainstorm     # Generate ideas
/write-plan     # Create detailed plan
/execute-plan   # Execute with checkpoints
```

---

## 🧪 SCIENTIFIC SKILLS (K-Dense-AI) - 140+ Skills

### Bioinformatics & Genomics
- **sequence-analysis** - DNA/RNA sequence analysis
- **protein-structure** - Protein structure prediction
- **genomics-pipeline** - Next-gen sequencing workflows
- **variant-calling** - Genetic variant identification
- **phylogenetics** - Evolutionary tree analysis
- **single-cell-rnaseq** - scRNA-seq analysis with Scanpy

### Cheminformatics
- **molecular-modeling** - Chemical structure modeling
- **drug-discovery** - Lead compound identification
- **qsar-analysis** - Structure-activity relationships
- **molecular-docking** - Protein-ligand docking
- **rdkit-analysis** - Chemical informatics with RDKit

### Clinical Research
- **clinical-trials** - Trial design and analysis
- **epidemiology** - Disease surveillance
- **biostatistics** - Medical statistics
- **survival-analysis** - Time-to-event analysis

### Machine Learning
- **deep-learning** - Neural network design
- **feature-engineering** - Feature selection
- **model-validation** - Cross-validation strategies
- **hyperparameter-tuning** - Optimization strategies

### Data Analysis
- **statistical-modeling** - Statistical inference
- **time-series** - Temporal data analysis
- **multivariate-analysis** - High-dimensional data
- **data-visualization** - Publication-ready plots

---

## 💼 BUSINESS & MARKETING SKILLS (alirezarezvani) - 48 Skills

### Marketing & Content
| Skill | Purpose |
|-------|---------|
| **content-creator** | LinkedIn posts, blog articles |
| **brand-voice-analyzer** | Analyze brand consistency |
| **seo-optimizer** | SEO strategy and keywords |
| **content-calendar** | Editorial planning |
| **email-campaigns** | Email marketing copy |
| **social-media-strategy** | Multi-platform strategy |

### Executive Advisory
| Skill | Purpose |
|-------|---------|
| **ceo-advisor** | Board presentations, strategy |
| **cto-advisor** | Technical roadmaps |
| **product-strategy** | Product planning |
| **competitive-analysis** | Market research |
| **investor-relations** | Pitch decks, updates |

### Product & Design
| Skill | Purpose |
|-------|---------|
| **product-design** | 8 years UX expertise |
| **user-research** | User interviews, surveys |
| **product-roadmap** | Feature prioritization |
| **design-system** | Component libraries |
| **usability-testing** | UX validation |

---

## 🎯 SPECIALIZED SKILLS

### Security & Testing
| Skill | Repository | Use Case |
|-------|------------|----------|
| **ffuf-web-fuzzing** | jthack/ffuf | Penetration testing |
| **playwright-automation** | lackeyjb | Browser automation |
| **security-audit** | Trail of Bits | Code security analysis |

### Mobile & Platforms
| Skill | Repository | Use Case |
|-------|------------|----------|
| **ios-simulator** | conorluddy | iOS app testing |
| **android-testing** | Various | Android automation |
| **react-native** | Various | Cross-platform dev |

### Data & Visualization
| Skill | Repository | Use Case |
|-------|------------|----------|
| **d3js-viz** | chrisvoncsefalvay | Interactive charts |
| **csv-analyzer** | Various | Data summarization |
| **postgres-query** | Various | Database queries |

### Productivity & Tools
| Skill | Repository | Use Case |
|-------|------------|----------|
| **skill-seekers** | yusufkaraaslan | Convert docs to skills |
| **web-asset-generator** | alonw0 | Favicons, icons |
| **jules-integration** | sanjay3290 | Delegate to Jules AI |
| **last30days-research** | mvanhorn | Recent topic research |
| **notion-integration** | Notion | Workspace automation |
| **google-workspace** | Various | Gmail, Calendar, Drive |
| **linear-integration** | Various | Project management |

---

## 🔧 INSTALLATION COMMANDS

### Quick Install (Claude Code CLI)
```bash
# Official skills
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills

# Community skills
/plugin marketplace add obra/superpowers-marketplace
```

### Full Install (Git)
```bash
# Run the automated script
bash install-claude-skills.sh

# Or manual clone
git clone https://github.com/anthropics/skills.git ~/.claude/skills/anthropic
git clone https://github.com/obra/superpowers.git ~/.claude/skills/superpowers
git clone https://github.com/K-Dense-AI/claude-scientific-skills.git ~/.claude/skills/scientific
```

### NPM Install
```bash
npx ai-agent-skills install alirezarezvani/claude-skills
npx ai-agent-skills install K-Dense-AI/claude-scientific-skills
```

---

## 💡 USAGE PATTERNS

### Basic Usage
```
"Use the [skill-name] skill to [task]"
```

### Examples
```
"Use the systematic-debugging skill to fix this TypeError"
"Use the TDD skill to implement user authentication"
"Use the canvas-design skill to create a conference poster"
"Use the bioinformatics skill to align these sequences"
"Use the ceo-advisor skill to draft a Q4 board presentation"
```

### Combining Skills
```
"Use the data-analysis skill to process this CSV, then use the 
d3js-viz skill to create an interactive dashboard"

"Use the content-creator skill to write a blog post, then use 
the brand-guidelines skill to apply our company styling"
```

---

## 🎯 RECOMMENDED STARTER PACKS

### For Developers
1. systematic-debugging
2. test-driven-development  
3. mcp-builder
4. git-worktrees
5. webapp-testing
6. software-architecture
7. aws-best-practices

### For Scientists
1. All K-Dense scientific skills
2. data-visualization
3. statistical-modeling
4. csv-analyzer
5. postgres-query
6. doc-coauthoring

### For Business Users
1. All alirezarezvani marketing skills
2. content-creator
3. ceo-advisor
4. brand-guidelines
5. internal-comms
6. google-workspace
7. notion-integration

### For Creatives
1. algorithmic-art
2. canvas-design
3. theme-factory
4. d3js-viz
5. web-asset-generator
6. frontend-design
7. slack-gif-creator

---

## 📊 SKILL STATISTICS

| Category | Skills Count | Installation Size |
|----------|-------------|-------------------|
| Official Anthropic | 15+ | ~50MB |
| Superpowers | 20+ | ~30MB |
| Scientific (K-Dense) | 140+ | ~200MB |
| Marketing (alirezarezvani) | 48 | ~40MB |
| Specialized Community | 20+ | ~100MB |
| **TOTAL** | **240+** | **~420MB** |

---

## 🚨 TROUBLESHOOTING

### Skills not appearing?
```bash
# Check installation
ls ~/.claude/skills

# Restart Claude
# Claude.ai: Refresh browser
# Claude Code: Restart CLI
```

### Permission errors?
```bash
chmod -R 755 ~/.claude/skills
```

### Update all skills?
```bash
cd ~/.claude/skills
for dir in */; do cd "$dir"; git pull; cd ..; done
```

---

## 📚 RESOURCES

- **Docs**: https://docs.claude.com/en/api/skills
- **Official Repo**: https://github.com/anthropics/skills
- **Awesome List**: https://github.com/travisvn/awesome-claude-skills
- **Marketplace**: https://skillsmp.com
- **Community**: r/ClaudeAI, r/ClaudeCode

---

## ⭐ TOP 10 MUST-HAVE SKILLS

1. **systematic-debugging** - Every developer needs this
2. **test-driven-development** - Code quality essential
3. **docx/pdf/pptx/xlsx** - Document suite (built-in)
4. **algorithmic-art** - Surprisingly useful for visual thinking
5. **mcp-builder** - Extend Claude's capabilities
6. **brand-guidelines** - Professional output
7. **internal-comms** - Clear communication
8. **skill-creator** - Make your own skills
9. **data-analysis** (Scientific) - Universal data needs
10. **content-creator** (Marketing) - Communication skills

---

**Print this card and keep it handy! 📄✨**

Updated: January 31, 2026
