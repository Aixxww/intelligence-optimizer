# Intelligence Optimizer

> **EN**: Human Intelligence Enhancement System — Transform scattered information into structured knowledge and automated intuition
>
> **中文**: 人类智能优化系统 — 将零散信息转化为结构化知识和自动化直觉

---

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)]()
[![Version](https://img.shields.io/badge/Version-2.0-orange.svg)]()

---

## Overview | 概述

### English

Intelligence Optimizer is a **cognitive science-based learning acceleration system** designed for Claude Code. It converts any knowledge domain into executable, quantified daily learning SOPs.

**Core philosophy**: Intelligence is efficient brain management, not a superhuman chip.

The system follows a proven path:

```
Chaos → Structure → Pattern Recognition → Automated Intuition
```

**Three pillars**: Structure + Practice + Tools = Efficiency

### 中文

Intelligence Optimizer 是基于**认知科学的学习加速系统**，专为 Claude Code 设计。将任意知识领域转化为可执行的量化学习 SOP。

**核心理念**: 聪明是高效的脑力管理，不是超人芯片。

系统遵循验证过的路径：

```
杂乱低效 → 结构化 → 模式识别 → 自动化直觉
```

**三要素**: 结构化 + 训练 + 工具 = 效率

---

## Key Features | 核心功能

| Feature | English | 中文 |
|---------|---------|------|
| Knowledge Blocks | Structure knowledge as concept + conditions + results + example | 知识块：概念+条件+结果+案例 |
| Pattern Recognition | Build quick decision rules (≤3 seconds) | 模式识别：快速判断规则（≤3秒） |
| Practice Tracking | Auto-record practice results with scoring | 练习追踪：自动记录和评分 |
| Focus Blocks | Record deep work sessions (50 min/block) | 专注块：记录深度工作时间（50分钟/块） |
| Daily Checkpoints | 7 mandatory checkpoints per day | 每日检查点：7个强制检查点 |
| Reward System | Points + streaks + completion bonuses | 激励系统：积分+连续天数+完成奖励 |
| Progress Reports | Daily/weekly progress visualization | 进度报告：日/周进度可视化 |
| Learning Plans | Auto-generate 7-day structured learning plans | 学习计划：自动生成7天结构化学习计划 |

---

## v2.0 Improvements | v2.0 改进

| Dimension | v1 Problem | v2 Improvement |
|-----------|-----------|----------------|
| Cycle | Weekly goals too long | Daily goals (strong closed loop) |
| Execution | No mandatory checkpoints | 7 checkpoints/day |
| Motivation | Willpower only | Points + streaks + completion rewards |
| Validation | No testing | Auto-record every practice |
| Progress | Vague | Real-time progress bars + reports |

| 维度 | v1 问题 | v2 改进 |
|------|--------|--------|
| 周期 | 周目标太长 | 日目标（强力闭环） |
| 执行 | 无强制检查点 | 7个检查点/天 |
| 激励 | 靠意志力 | 积分+连续天数+完成奖励 |
| 验证 | 缺少测试 | 每次练习自动记录 |
| 进度 | 模糊 | 实时进度条+报告 |

---

## Daily Targets | 每日目标

| Metric | Target | Points | 指标 | 目标 | 分值 |
|--------|--------|--------|------|------|------|
| Knowledge Blocks | 8/day | +10 each | 知识块 | 8个/天 | +10分/个 |
| Patterns | 3/day | +20 each | 模式 | 3个/天 | +20分/个 |
| Practice Reps | 50/day | +2 each correct | 练习 | 50次/天 | +2分/次 |
| Focus Blocks | 4/day | +25 each | 专注块 | 4个/天 | +25分/个 |
| Pass Rate | 85% | — | 通过率 | 85% | — |

**Bonuses | 额外奖励**:
- Daily completion: +50 pts | 每日完成: +50分
- Streak bonus: +5 × streak days | 连续天数: +5×天数

**Penalties | 惩罚**:
- Wrong practice: -1 pt | 错误练习: -1分
- Skip day: -20 pts | 跳过一天: -20分
- Distraction log: -5 pts | 分心记录: -5分

---

## Quick Start | 快速开始

### Installation | 安装

```bash
# Clone repository
git clone https://github.com/Aixxww/intelligence-optimizer.git
cd intelligence-optimizer

# No dependencies needed — pure Python, zero pip install
# 无需 pip install — 纯 Python，零依赖
```

### As a Claude Code Skill | 作为 Claude Code 技能

```bash
# Install to Claude skills directory
git clone https://github.com/Aixxww/intelligence-optimizer.git \
  ~/.claude/skills/intelligence-optimizer
```

Then use within Claude Code:

```
/learn Bitcoin Trading Technical Analysis    # Start learning a topic | 开始学习新主题
/learn add                                   # Add knowledge interactively | 交互式添加知识
/learn practice                              # Start practice test | 开始练习测试
/learn report                                # View daily report | 查看今日报告
/learn week                                  # View weekly report | 查看周报告
/learn status                                # View current status | 查看状态
/learn plan <topic>                          # Generate learning plan | 生成学习计划
```

### CLI Usage | 命令行使用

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
  --success "Volume breakout" "3 candles below MA60" \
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

## Data Structures | 数据结构

### Knowledge Block | 知识块

```json
{
  "concept": "MA Moving Average Trend Detection",
  "conditions": ["Price holds above MA60", "MA5 > MA20"],
  "results": ["High probability of uptrend"],
  "example": "BTC rose 30% after crossing MA60",
  "counter_example": "Don't chase when MA60 broken"
}
```

**Explanation | 说明**:
- `concept`: One-sentence core idea | 一句话核心概念
- `conditions`: When to apply | 适用条件
- `results`: Expected outcome | 预期结果
- `example`: Concrete case | 具体案例
- `counter_example`: Boundary case | 边界反例

### Pattern | 模式

```json
{
  "name": "Trend Reversal Detection",
  "trigger": "Price breaks key moving average",
  "quick_rule": "Don't chase highs when MA60 broken (≤3s decision)",
  "success_signals": ["Volume breakout", "3 consecutive candles below MA60"],
  "failure_signals": ["Low volume fake breakout", "Quick recovery above MA60"]
}
```

**Explanation | 说明**:
- `trigger`: When this pattern activates | 触发条件
- `quick_rule`: Decision rule in ≤3 seconds | ≤3秒判断规则
- `success_signals`: Signs of correct decision | 成功信号
- `failure_signals`: Signs of wrong decision | 失败信号

---

## Daily Checkpoints | 每日检查点

| Time | Type | Task (EN) | 任务 (中文) |
|------|------|-----------|------------|
| 09:00 | Review | Morning review: yesterday's content | 晨间回顾：昨日学习内容 |
| 10:30 | Test | Random knowledge block test | 随机抽取知识块测试 |
| 12:00 | Break | Midday organization | 午间整理 |
| 14:30 | Test | Pattern recognition practice | 模式识别练习 |
| 16:00 | Review | Today's knowledge organization | 今日知识块整理 |
| 18:00 | Test | Comprehensive test | 综合测试 |
| 21:00 | Review | Evening review + tomorrow's plan | 晚间复盘：明日计划 |

---

## Architecture | 架构

```
~/.intelligence-optimizer/
├── knowledge/
│   ├── kb_*.json          # Knowledge blocks | 知识块
│   └── pat_*.json         # Patterns | 模式
├── daily_logs/
│   └── YYYY-MM-DD.json    # Daily logs | 日日志
├── plans/                  # Learning plans | 学习计划
├── cache/                  # Cache | 缓存
└── progress.json          # Global progress | 全局进度
```

**Core Scripts | 核心脚本**:
- `core_logic.py` — Core engine (CLI + scoring + data) | 核心引擎（命令行+评分+数据）
- `intelligence_optimizer_skill.py` — Skill entry point (interactive mode) | 技能入口（交互模式）
- `main.py` — Original full system | 完整系统
- `runner.py` — Interactive learning with Claude | 与Claude协同学习
- `skill.md` — Claude Code skill config | Claude Code技能配置

---

## Daily Workflow | 每日工作流

### Morning | 上午
1. Check progress: `/learn status` | 查看进度
2. Add knowledge blocks (target: 8) | 添加知识块（目标：8个）
3. Add patterns (target: 3) | 添加模式（目标：3个）

### Afternoon | 下午
4. Practice session: `/learn practice` | 练习会话
5. Record focus blocks: 50 min each | 记录专注块：每块50分钟

### Evening | 晚上
6. Review daily report: `/learn report` | 查看日报告
7. Plan tomorrow | 制定明日计划

---

## Use Cases | 使用场景

| Domain | Example | 领域 | 示例 |
|--------|---------|------|------|
| Trading | MA trend detection, support/resistance | 交易 | MA趋势判断、支撑阻力 |
| Programming | Big-O analysis, design patterns | 编程 | 复杂度分析、设计模式 |
| Language | Verb conjugation, grammar rules | 语言 | 动词变位、语法规则 |
| Economics | Opportunity cost, marginal thinking | 经济学 | 机会成本、边际思维 |
| Any domain | Structured knowledge + deliberate practice | 任意领域 | 结构化知识+刻意练习 |

---

## Success Criteria | 成功标准

Complete **7 consecutive days** meeting all targets:

- Knowledge blocks ≥ 8/day | 知识块 ≥ 8个/天
- Patterns ≥ 3/day | 模式 ≥ 3个/天
- Pass rate ≥ 85% | 通过率 ≥ 85%
- Focus blocks ≥ 4/day | 专注块 ≥ 4个/天
- Score ≥ 150/day | 得分 ≥ 150/天

---

## Theory | 理论基础

### Core Philosophy | 核心哲学

> "Intelligence is efficient brain management, not a superhuman chip."
>
> 聪明是高效的脑力管理，不是超人芯片。

### Three Elements | 三要素

1. **Structure | 结构化**: Organize scattered information → externalize knowledge
2. **Practice | 训练**: Deliberate practice → internalize patterns
3. **Tools | 工具**: External systems → replace repetitive mental computation

1. **结构化**: 整理零散信息 → 外化知识
2. **训练**: 刻意练习 → 内化模式
3. **工具**: 外部系统 → 替代重复脑力计算

### The Path | 路径

```
Chaos → Structure → Pattern Recognition → Automated Intuition
杂乱 → 结构化 → 模式识别 → 自动化直觉
```

Based on cognitive science principles:
- **Spaced repetition** — daily checkpoints reinforce memory | 间隔重复 — 每日检查点强化记忆
- **Deliberate practice** — 50 reps for mastery | 刻意练习 — 50次达标
- **Gamification** — points and streaks sustain motivation | 游戏化 — 积分和连续天数维持动力
- **Forced checkpoints** — prevent drift and procrastination | 强制检查点 — 防止漂移和拖延

---

## Configuration | 配置

Edit `core_logic.py` to customize targets:

编辑 `core_logic.py` 自定义目标：

```python
DAILY_TARGETS = {
    "knowledge_blocks": 8,    # 5-15 recommended | 推荐范围 5-15
    "patterns": 3,            # 2-5 recommended | 推荐范围 2-5
    "practice_reps": 50,      # 30-100 recommended | 推荐范围 30-100
    "focus_blocks": 4,        # 3-6 recommended | 推荐范围 3-6
    "test_pass_rate": 0.85,   # 0.80-0.95 recommended | 推荐范围 0.80-0.95
}
```

---

## Contributing | 贡献

Contributions welcome! Please feel free to submit a Pull Request.

欢迎贡献！请随时提交 Pull Request。

---

## License | 许可证

MIT License — feel free to use, modify, and distribute.

MIT 许可证 — 可自由使用、修改和分发。

---

## Contact | 联系

- GitHub: [@Aixxww](https://github.com/Aixxww)
- Issues: [Report Bug](https://github.com/Aixxww/intelligence-optimizer/issues)

---

**Start optimizing your intelligence today! | 今天就开始优化你的智能！**

```bash
git clone https://github.com/Aixxww/intelligence-optimizer.git
cd intelligence-optimizer
python3 core_logic.py report   # See your starting point | 查看起点
```
