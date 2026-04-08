# Intelligence Optimizer

> Human Intelligence Enhancement System - Transform scattered information into structured knowledge and automated intuition

**人类智能优化系统** - 将零散信息转化为结构化知识和自动化直觉

---

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)]()

---

## 📖 Overview | 概述

### English
Intelligence Optimizer is a cognitive science-based learning acceleration system that transforms any knowledge into executable, quantified daily learning SOPs. Based on the principle that "intelligence is efficient brain management, not a superhuman chip," this system helps you:

- Structure scattered information
- Build pattern recognition
- Automate skills through deliberate practice

### 中文
Intelligence Optimizer 是基于认知科学的学习加速系统，将任意知识点转化为可执行的量化学习SOP。基于"聪明是高效的脑力管理，不是超人芯片"的理念，帮助你：

- 系统化零散信息
- 积累模式识别
- 通过刻意练习实现技能内化

---

## ✨ Key Features | 核心功能

| Feature | Description | 功能描述 |
|---------|-------------|----------|
| 📚 Knowledge Blocks | Structure knowledge as concept-condition-result-example | 知识块：概念+条件+结果+案例 |
| 🎯 Pattern Recognition | Build quick decision rules (≤3 seconds) | 模式识别：快速判断规则 |
| 🏋️ Practice Tracking | Track practice with automatic scoring | 练习追踪：自动记录和评分 |
| 🧘 Focus Blocks | Record deep work sessions | 专注块：记录深度工作时间 |
| 📊 Progress Reports | Daily/weekly progress visualization | 进度报告：日/周进度可视化 |
| 🎁 Reward System | Points, streaks, and completion bonuses | 激励系统：积分+连续天数+完成奖励 |

---

## 🚀 Quick Start | 快速开始

### Installation | 安装

```bash
# Clone repository
git clone https://github.com/Aixxww/intelligence-optimizer.git
cd intelligence-optimizer

# No pip install needed - pure Python, no dependencies
# 无需 pip install - 纯 Python，无依赖
```

### Basic Usage | 基本使用

```bash
# Add a knowledge block | 添加知识块
python3 core_logic.py kb \
  -c "MA Moving Average Trend Detection" \
  --conditions "Price above MA60" "MA5 > MA20" \
  --results "High probability of uptrend" \
  -e "BTC rose 30% after crossing MA60"

# Add a pattern | 添加模式
python3 core_logic.py pattern \
  -n "Trend Reversal Detection" \
  -t "Price breaks key moving average" \
  -r "Don't chase highs when MA60 broken" \
  --success "Volume breakout" "3 consecutive candles below MA60" \
  --failure "Low volume fake breakout" "Quick recovery above MA60"

# Record practice | 记录练习
python3 core_logic.py practice --correct true

# Record focus time | 记录专注时间
python3 core_logic.py focus --duration 50

# View daily report | 查看日报告
python3 core_logic.py report

# View weekly report | 查看周报告
python3 core_logic.py week
```

---

## 📊 Daily Targets | 每日目标

| Metric | Target | Points |
|--------|--------|--------|
| Knowledge Blocks | 8/day | +10 each |
| Patterns | 3/day | +20 each |
| Practice Reps | 50/day | +2 each correct |
| Focus Blocks | 4/day | +25 each |
| Pass Rate | 85% | Target line |

**Bonuses | 额外奖励**:
- Daily completion: +50 points
- Streak bonus: +5 × streak days

---

## 🏗️ Architecture | 架构

```
~/.intelligence-optimizer/
├── knowledge/
│   ├── kb_*.json          # Knowledge blocks
│   └── pat_*.json         # Patterns
├── daily_logs/
│   └── YYYY-MM-DD.json    # Daily logs
├── plans/
└── progress.json          # Global progress
```

---

## 📖 Detailed Guide | 详细指南

### 1. Knowledge Block Structure | 知识块结构

```json
{
  "concept": "MA Moving Average Trend Detection",
  "conditions": [
    "Price holds above MA60",
    "MA5 > MA20"
  ],
  "results": [
    "High probability of uptrend"
  ],
  "example": "BTC rose 30% after crossing MA60",
  "counter_example": "Don't chase when MA60 broken"
}
```

**Explanation | 说明**:
- `concept`: One-sentence core idea | 一句话核心概念
- `conditions`: When to apply | 适用条件
- `results`: What happens | 预期结果
- `example`: Concrete case | 具体案例
- `counter_example`: Boundary case | 边界反例

### 2. Pattern Structure | 模式结构

```json
{
  "name": "Trend Reversal Detection",
  "trigger": "Price breaks key moving average",
  "quick_rule": "Don't chase highs when MA60 broken",
  "success_signals": [
    "Volume breakout",
    "3 consecutive candles below MA60"
  ],
  "failure_signals": [
    "Low volume fake breakout",
    "Quick recovery above MA60"
  ]
}
```

**Explanation | 说明**:
- `trigger`: When this pattern activates | 触发条件
- `quick_rule`: Decision rule in ≤3 seconds | ≤3秒判断规则
- `success_signals`: Signs of correct decision | 成功信号
- `failure_signals`: Signs of wrong decision | 失败信号

### 3. Daily Checkpoints | 每日检查点

| Time | Type | Task |
|------|------|------|
| 09:00 | Review | Morning review: Yesterday's content |
| 10:30 | Test | Random knowledge block test |
| 12:00 | Break | Midday organization |
| 14:30 | Test | Pattern recognition practice |
| 16:00 | Review | Today's knowledge organization |
| 18:00 | Test | Comprehensive test |
| 21:00 | Review | Evening review + Tomorrow's plan |

### 4. Reward System Details | 激励系统详情

**Earning Points | 获得积分**:
- Knowledge block: +10 pts
- Pattern: +20 pts
- Correct practice: +2 pts
- Focus block (50min): +25 pts
- Daily completion: +50 pts
- Streak bonus: +5 × days

**Penalties | 惩罚**:
- Wrong practice: -1 pt
- Skip day: -20 pts
- Distraction log: -5 pts

---

## 🔄 Daily Workflow | 每日工作流

### Morning (上午)
1. ☀️ Check progress: `python3 core_logic.py report`
2. 📚 Add knowledge blocks (target: 8)
3. 🎯 Add patterns (target: 3)

### Afternoon (下午)
4. 🏋️ Practice session: `python3 core_logic.py practice --correct true/false`
5. 🧘 Record focus blocks: `python3 core_logic.py focus`

### Evening (晚上)
6. 📊 Review daily report
7. 📝 Plan tomorrow

---

## 💡 Use Cases | 使用场景

### Learning Technical Analysis | 学习技术分析

```bash
# Start learning
python3 core_logic.py kb \
  -c "Support/Resistance Level Identification" \
  --conditions "Multiple touches at same price" "Volume increases at level" \
  --results "Price likely to reverse at this level" \
  -e "BTC bounced 5 times at $30,000 support"

# Practice recognition
python3 core_logic.py practice --correct true
```

### Learning Programming | 学习编程

```bash
python3 core_logic.py kb \
  -c "Big-O Time Complexity Analysis" \
  --conditions "Algorithm has nested loops" "Input size matters" \
  --results "Can predict performance at scale" \
  -e "O(n²) algorithm: 100 inputs → 10,000 operations"
```

### Learning a Language | 学习语言

```bash
python3 core_logic.py kb \
  -c "German Verb Conjugation" \
  --conditions "Subject is 'ich'" "Regular verb" \
  --results "Add -e to stem" \
  -e "ich machen → ich mache"
```

---

## 🎯 Success Criteria | 成功标准

Complete 7 consecutive days meeting:
- Knowledge blocks ≥8/day
- Patterns ≥3/day
- Pass rate ≥85%
- Focus blocks ≥4/day
- Score ≥150/day

---

## 🛠️ Advanced Usage | 高级用法

### Interactive Mode | 交互模式

```bash
python3 intelligence_optimizer_skill.py add
# Follow prompts to input knowledge interactively
```

### Generate Learning Plan | 生成学习计划

```bash
python3 intelligence_optimizer_skill.py plan "Bitcoin Trading Technical Analysis"
# Outputs a 7-day structured learning plan
```

### View Status | 查看状态

```bash
python3 intelligence_optimizer_skill.py status
# Shows current progress, knowledge base stats, and recommendations
```

---

## 📈 Theory | 理论基础

### Core Philosophy | 核心哲学

> "Intelligence is efficient brain management, not a superhuman chip."
>
> 聪明是高效的脑力管理，不是超人芯片。

### Three Elements | 三要素

1. **Structure | 结构化**: Organize scattered information
2. **Practice | 训练**: Deliberate practice to internalize
3. **Tools | 工具**: External tools replace repetitive mental computation

### The Path | 路径

```
Chaos → Structure → Pattern Recognition → Automated Intuition
杂乱  →  结构化  →    模式识别      →      自动化直觉
```

---

## 🔧 Configuration | 配置

### Custom Targets | 自定义目标

Edit `core_logic.py`:

```python
DAILY_TARGETS = {
    "knowledge_blocks": 8,      # Adjust as needed
    "patterns": 3,
    "practice_reps": 50,
    "focus_blocks": 4,
    "test_pass_rate": 0.85,
}

REWARDS = {
    "knowledge_block": 10,      # Adjust points
    "pattern": 20,
    # ...
}
```

### Data Location | 数据位置

All data stored in `~/.intelligence-optimizer/`

---

## 🤝 Contributing | 贡献

Contributions welcome! Please feel free to submit a Pull Request.

欢迎贡献！请随时提交 Pull Request。

---

## 📝 License | 许可证

MIT License - feel free to use, modify, and distribute.

---

## 🙏 Acknowledgments | 致谢

Based on cognitive science research and the principle that anyone can enhance their learning efficiency through structured systems.

---

## 📬 Contact | 联系

- GitHub: [@Aixxww](https://github.com/Aixxww)
- Issues: [Report Bug](https://github.com/Aixxww/intelligence-optimizer/issues)

---

**Start optimizing your intelligence today! | 今天就开始优化你的智能！**

```bash
git clone https://github.com/Aixxww/intelligence-optimizer.git
cd intelligence-optimizer
python3 core_logic.py report  # See your starting point
```
