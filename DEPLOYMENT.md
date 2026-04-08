# Intelligence Optimizer - Deployment Guide

## Table of Contents

1. [Requirements](#requirements)
2. [Installation](#installation)
3. [Directory Structure](#directory-structure)
4. [Quick Start](#quick-start)
5. [Detailed Setup](#detailed-setup)
6. [Integration with Claude](#integration-with-claude)
7. [Troubleshooting](#troubleshooting)

---

## Requirements

### System Requirements
- **OS**: macOS / Linux / Windows (WSL)
- **Python**: 3.8+ (tested on 3.12)
- **Disk Space**: ~10MB for the system, variable for knowledge base

### No External Dependencies
This is a pure Python project with zero pip dependencies.

```bash
# Verify Python version
python3 --version  # Should be 3.8+
```

---

## Installation

### Option 1: Clone and Run

```bash
# Clone repository
git clone https://github.com/Aixxww/intelligence-optimizer.git

# Navigate to directory
cd intelligence-optimizer

# Verify installation
python3 core_logic.py --help
```

### Option 2: Direct Integration with Claude

```bash
# Clone to Claude skills directory
git clone https://github.com/Aixxww/intelligence-optimizer.git \
  ~/.claude/skills/intelligence-optimizer

# Make executable
chmod +x ~/.claude/skills/intelligence-optimizer/core_logic.py
chmod +x ~/.claude/skills/intelligence-optimizer/intelligence_optimizer_skill.py
```

---

## Directory Structure

After installation, the system creates:

```
~/.intelligence-optimizer/          # Data directory (auto-created)
├── knowledge/                      # Knowledge blocks & patterns
│   ├── kb_20260408_123456.json    # Knowledge block file
│   └── pat_20260408_123456.json   # Pattern file
├── daily_logs/                     # Daily progress logs
│   └── 2026-04-08.json            # Daily log file
├── plans/                          # Learning plans
└── progress.json                   # Global progress tracking
```

---

## Quick Start

### 1. Verify Installation

```bash
cd intelligence-optimizer
python3 core_logic.py --help
```

Expected output:
```
usage: core_logic.py [-h] {kb,pattern,practice,focus,report,week} ...
```

### 2. Add Your First Knowledge Block

```bash
python3 core_logic.py kb \
  -c "Example Concept" \
  --conditions "Condition 1" "Condition 2" \
  --results "Expected result" \
  -e "Concrete example"
```

### 3. View Your Progress

```bash
python3 core_logic.py report
```

### 4. Record a Practice

```bash
python3 core_logic.py practice --correct true
```

---

## Detailed Setup

### Step 1: Environment Setup

```bash
# Create alias for easy access (add to ~/.bashrc or ~/.zshrc)
alias learn='python3 ~/.claude/skills/intelligence-optimizer/core_logic.py'

# Now you can use:
learn report
learn kb -c "Concept" --conditions "cond" --results "res" -e "example"
```

### Step 2: Configure Daily Targets (Optional)

Edit `core_logic.py` to customize targets:

```python
# Around line 20-27
DAILY_TARGETS = {
    "knowledge_blocks": 8,      # Adjust: 5-15 recommended
    "patterns": 3,               # Adjust: 2-5 recommended
    "practice_reps": 50,         # Adjust: 30-100 recommended
    "focus_blocks": 4,           # Adjust: 3-6 recommended
    "test_pass_rate": 0.85,      # Adjust: 0.80-0.95 recommended
}
```

### Step 3: Set Up Daily Checkpoints (Optional)

The system recommends 7 daily checkpoints. You can set reminders:

```bash
# On macOS
# 09:00 Morning review
osascript -e 'display notification "Intelligence Optimizer: Morning Review Time" with title "Learning Checkpoint"'

# Add to crontab (crontab -e):
0 9 * * * osascript -e 'display notification "Morning Review - Check learning progress" with title "Intelligence Optimizer"'
30 10 * * * osascript -e 'display notification "Knowledge Block Test Time" with title "Intelligence Optimizer"'
0 21 * * * osascript -e 'display notification "Evening Review - Plan tomorrow" with title "Intelligence Optimizer"'
```

### Step 4: Create Learning Plan

```bash
# Generate 7-day learning plan
python3 intelligence_optimizer_skill.py plan "Your Topic"

# Example
python3 intelligence_optimizer_skill.py plan "Bitcoin Trading Technical Analysis"
```

---

## Integration with Claude

### As a Claude Skill

The system is designed to work with Claude Code:

```bash
# Copy to Claude skills
mkdir -p ~/.claude/skills/intelligence-optimizer
cp -r intelligence-optimizer/* ~/.claude/skills/intelligence-optimizer/

# Edit skill.md to configure trigger
# Default trigger: /learn
```

### Skill Configuration

File: `~/.claude/skills/intelligence-optimizer/skill.md`

```markdown
---
name: intelligence-optimizer
description: Human intelligence enhancement system
trigger: /learn
version: 2.0.0
---
```

### Usage in Claude

Once configured, use in Claude:

```
/learn Bitcoin Trading Technical Analysis
/learn add          # Interactive knowledge input
/learn practice     # Start practice session
/learn report       # View daily report
```

---

## Troubleshooting

### Issue: "command not found: python3"

**Solution**:
```bash
# macOS with Homebrew
brew install python@3.12

# Linux
sudo apt install python3  # Debian/Ubuntu
sudo dnf install python3  # Fedora
```

### Issue: "Permission denied"

**Solution**:
```bash
chmod +x core_logic.py intelligence_optimizer_skill.py
chmod +x ~/.claude/skills/intelligence-optimizer/*.py
```

### Issue: "No such file or directory"

**Solution**:
```bash
# Create required directories
mkdir -p ~/.intelligence-optimizer/{knowledge,daily_logs,plans}
```

### Issue: Progress not saving

**Solution**:
```bash
# Check file permissions
ls -la ~/.intelligence-optimizer/

# Fix permissions
chmod -R u+rw ~/.intelligence-optimizer/
```

### Issue: JSON parsing errors

**Solution**:
```bash
# Validate JSON files
python3 -m json.tool ~/.intelligence-optimizer/progress.json

# If corrupted, reset progress
rm ~/.intelligence-optimizer/progress.json
python3 core_logic.py report  # Will create fresh file
```

---

## Uninstallation

```bash
# Remove code
rm -rf ~/.claude/skills/intelligence-optimizer

# Remove data (WARNING: deletes all knowledge)
rm -rf ~/.intelligence-optimizer

# Remove alias from ~/.bashrc or ~/.zshrc
# Delete the "alias learn=..." line
```

---

## Backup & Restore

### Backup

```bash
# Backup entire knowledge base
tar -czf intelligence-optimizer-backup-$(date +%Y%m%d).tar.gz \
  -C ~ .intelligence-optimizer

# Backup specific date
tar -czf backup-2026-04-08.tar.gz \
  -C ~/.intelligence-optimizer daily_logs/2026-04-08.json
```

### Restore

```bash
# Restore from backup
tar -xzf intelligence-optimizer-backup-20260408.tar.gz -C ~
```

---

## Advanced Configuration

### Custom Reward System

Edit `core_logic.py`:

```python
REWARDS = {
    "knowledge_block": 10,       # Increase for more motivation
    "pattern": 20,
    "correct_practice": 2,
    "focus_block": 25,
    "daily_complete": 50,
    "streak_bonus": lambda n: n * 5,  # Custom formula
}
```

### Integration with Other Tools

#### Export to Notion

```bash
# Export knowledge blocks to JSON
python3 -c "
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path.home() / '.claude/skills/intelligence-optimizer'))
from pathlib import Path

knowledge_dir = Path.home() / '.intelligence-optimizer' / 'knowledge'
blocks = []
for f in knowledge_dir.glob('kb_*.json'):
    with open(f) as fp:
        blocks.append(json.load(fp))

print(json.dumps(blocks, indent=2, ensure_ascii=False))
" > notion_export.json

# Import to Notion via Notion API or manual copy
```

---

## Support

- **Issues**: [GitHub Issues](https://github.com/Aixxww/intelligence-optimizer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Aixxww/intelligence-optimizer/discussions)

---

*Last updated: 2026-04-08*
