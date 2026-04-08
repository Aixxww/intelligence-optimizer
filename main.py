#!/usr/bin/env python3
"""
Intelligence Optimizer - 人类智能优化学习系统
将任意知识点转化为可执行的量化学习SOP
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import Optional, List, Dict, Any
import subprocess

# 配置路径
BASE_DIR = Path.home() / ".intelligence-optimizer"
KNOWLEDGE_DIR = BASE_DIR / "knowledge"
PLANS_DIR = BASE_DIR / "plans"
PATTERNS_DIR = BASE_DIR / "patterns"
PROGRESS_FILE = BASE_DIR / "progress.json"
DAILY_TASKS_FILE = BASE_DIR / "daily_tasks.json"

# 量化目标
TARGETS = {
    "knowledge_blocks_per_week": 50,
    "patterns_per_week": 20,
    "consecutive_correct": 50,
    "focus_blocks_per_day": 4,
    "distraction_ratio_max": 0.1,
    "tool_usage_ratio": 0.7,
}


@dataclass
class KnowledgeBlock:
    """知识块：概念 + 条件 + 结果"""
    concept: str
    conditions: List[str]
    results: List[str]
    source: str
    created_at: str
    tags: List[str] = field(default_factory=list)
    mastery_level: int = 0  # 0-5


@dataclass
class Pattern:
    """模式：成功/失败的关键因素"""
    name: str
    scenario: str
    success_factors: List[str]
    failure_factors: List[str]
    quick_rule: str  # ≤3秒判断规则
    created_at: str


@dataclass
class LearningPlan:
    """学习计划"""
    topic: str
    created_at: str
    phase: str  # collecting, structuring, pattern, automating, completed
    knowledge_blocks: List[Dict] = field(default_factory=list)
    patterns: List[Dict] = field(default_factory=list)
    practice_log: List[Dict] = field(default_factory=list)
    daily_tasks: List[str] = field(default_factory=list)
    metrics: Dict[str, int] = field(default_factory=dict)


@dataclass
class Progress:
    """进度追踪"""
    total_knowledge_blocks: int = 0
    total_patterns: int = 0
    weekly_knowledge_blocks: int = 0
    weekly_patterns: int = 0
    focus_blocks_today: int = 0
    consecutive_correct: int = 0
    distraction_minutes: int = 0
    last_update: str = ""


class IntelligenceOptimizer:
    """智能优化学习系统"""

    def __init__(self):
        self._ensure_directories()
        self.progress = self._load_progress()

    def _ensure_directories(self):
        """确保目录存在"""
        for d in [BASE_DIR, KNOWLEDGE_DIR, PLANS_DIR, PATTERNS_DIR]:
            d.mkdir(parents=True, exist_ok=True)

    def _load_progress(self) -> Progress:
        """加载进度"""
        if PROGRESS_FILE.exists():
            with open(PROGRESS_FILE) as f:
                data = json.load(f)
                return Progress(**data)
        return Progress(last_update=datetime.now().isoformat())

    def _save_progress(self):
        """保存进度"""
        self.progress.last_update = datetime.now().isoformat()
        with open(PROGRESS_FILE, "w") as f:
            json.dump(asdict(self.progress), f, indent=2, ensure_ascii=False)

    # ===== Phase 1: 信息收集 =====

    def collect_information(self, topic: str) -> List[Dict]:
        """
        收集知识点信息
        使用 WebSearch 和 WebFetch 获取权威资料
        """
        print(f"\n📚 Phase 1: 收集「{topic}」相关信息...")

        # 模拟搜索结果（实际会调用Claude的WebSearch）
        search_queries = [
            f"{topic} 入门教程",
            f"{topic} 核心 concepts",
            f"{topic} 实战案例",
            f"{topic} 常见错误",
        ]

        knowledge_blocks = []

        print(f"   已生成 {len(search_queries)} 个搜索维度")
        print(f"   提取关键概念...")

        # 引导用户提供信息或使用搜索
        print(f"\n   💡 请提供以下信息（或让我搜索）:")
        print(f"   1. {topic} 的核心定义是什么？")
        print(f"   2. 学习 {topic} 的前置条件？")
        print(f"   3. 掌握 {topic} 能达成什么结果？")
        print(f"   4. 有哪些经典案例？")

        return knowledge_blocks

    # ===== Phase 2: 结构化整理 =====

    def structure_knowledge(self, raw_info: List[Dict], topic: str) -> List[KnowledgeBlock]:
        """将信息结构化为知识块"""
        print(f"\n🔧 Phase 2: 结构化整理...")

        blocks = []

        # 拆解为"概念-条件-结果"
        for info in raw_info[:10]:  # 限制数量
            block = KnowledgeBlock(
                concept=info.get("concept", ""),
                conditions=info.get("conditions", []),
                results=info.get("results", []),
                source=info.get("source", ""),
                created_at=datetime.now().isoformat(),
                tags=info.get("tags", [])
            )
            blocks.append(block)

        print(f"   ✅ 已创建 {len(blocks)} 个知识块")

        # 更新进度
        self.progress.total_knowledge_blocks += len(blocks)
        self.progress.weekly_knowledge_blocks += len(blocks)
        self._save_progress()

        return blocks

    # ===== Phase 3: 模式积累 =====

    def accumulate_patterns(self, topic: str, cases: List[Dict]) -> List[Pattern]:
        """从案例中提取模式"""
        print(f"\n🎯 Phase 3: 模式积累...")

        patterns = []

        for case in cases[:5]:
            pattern = Pattern(
                name=case.get("name", ""),
                scenario=case.get("scenario", ""),
                success_factors=case.get("success_factors", []),
                failure_factors=case.get("failure_factors", []),
                quick_rule=case.get("quick_rule", ""),
                created_at=datetime.now().isoformat()
            )
            patterns.append(pattern)

        print(f"   ✅ 已识别 {len(patterns)} 个模式")

        self.progress.total_patterns += len(patterns)
        self.progress.weekly_patterns += len(patterns)
        self._save_progress()

        return patterns

    # ===== Phase 4: 自动化训练 =====

    def generate_practice_plan(self, blocks: List[KnowledgeBlock], patterns: List[Pattern]) -> Dict:
        """生成练习计划"""
        print(f"\n🏋️ Phase 4: 自动化训练计划...")

        # 技能拆解 (5-10步)
        steps = []

        for i, block in enumerate(blocks[:5], 1):
            step = {
                "order": i,
                "concept": block.concept,
                "practice_type": "recognition" if i <= 2 else "application",
                "repetition_target": 50,  # 连续50次无错
                "current_correct": 0,
                "status": "pending"
            }
            steps.append(step)

        practice_plan = {
            "steps": steps,
            "daily_schedule": {
                "focus_blocks": 4,  # 每天4个专注块
                "block_duration_min": 50,
                "rest_min": 10
            },
            "pressure_tests": [
                {"type": "time_limit", "params": {"seconds": 30}},
                {"type": "distraction", "params": {"noise": True}},
                {"type": "fatigue", "params": {"after_reps": 30}}
            ]
        }

        print(f"   ✅ 已生成 {len(steps)} 个练习步骤")
        print(f"   📅 每日计划: {practice_plan['daily_schedule']['focus_blocks']} 个专注块")

        return practice_plan

    # ===== 进度追踪 =====

    def generate_daily_tasks(self, plan: LearningPlan) -> List[str]:
        """生成每日任务"""
        tasks = []

        # 基于当前阶段
        if plan.phase == "collecting":
            tasks.append("收集 10 个相关知识点")
            tasks.append("建立知识分类索引")

        elif plan.phase == "structuring":
            tasks.append("整理 15 个知识块 (概念-条件-结果)")
            tasks.append("验证 5 秒检索路径")

        elif plan.phase == "pattern":
            tasks.append("分析 5 个案例")
            tasks.append("提取成功/失败模式")
            tasks.append("建立 ≥1 条快速判断规则")

        elif plan.phase == "automating":
            tasks.append("完成 50 次技能练习")
            tasks.append("进行 1 次压力测试")
            tasks.append("记录错题复盘")

        elif plan.phase == "completed":
            tasks.append("复习本周知识块")
            tasks.append("优化学习流程")

        # 通用任务
        tasks.append("完成 ≥4 个专注时间块 (50分钟/块)")
        tasks.append("记录注意力分散情况")

        return tasks

    def check_progress(self) -> Dict:
        """检查进度"""
        metrics = {
            "weekly_knowledge_blocks": {
                "current": self.progress.weekly_knowledge_blocks,
                "target": TARGETS["knowledge_blocks_per_week"],
                "percentage": self.progress.weekly_knowledge_blocks / TARGETS["knowledge_blocks_per_week"] * 100
            },
            "weekly_patterns": {
                "current": self.progress.weekly_patterns,
                "target": TARGETS["patterns_per_week"],
                "percentage": self.progress.weekly_patterns / TARGETS["patterns_per_week"] * 100
            },
            "consecutive_correct": {
                "current": self.progress.consecutive_correct,
                "target": TARGETS["consecutive_correct"],
                "percentage": self.progress.consecutive_correct / TARGETS["consecutive_correct"] * 100
            },
            "focus_blocks_today": {
                "current": self.progress.focus_blocks_today,
                "target": TARGETS["focus_blocks_per_day"],
                "percentage": self.progress.focus_blocks_today / TARGETS["focus_blocks_per_day"] * 100
            }
        }

        return metrics

    def print_status(self):
        """打印状态"""
        metrics = self.check_progress()

        print("\n" + "="*50)
        print("📊 学习进度追踪")
        print("="*50)

        for name, data in metrics.items():
            status = "✅" if data["percentage"] >= 100 else "⏳"
            print(f"{status} {name}: {data['current']}/{data['target']} ({data['percentage']:.0f}%)")

        print("="*50)

        # 建议
        lowest = min(metrics.items(), key=lambda x: x[1]["percentage"])
        if lowest[1]["percentage"] < 50:
            print(f"\n⚠️ 建议: 加强「{lowest[0]}」投入")


def main(topic: Optional[str] = None, action: str = "start"):
    """主入口"""

    optimizer = IntelligenceOptimizer()

    if action == "start" and topic:
        # 创建新学习计划
        plan = LearningPlan(
            topic=topic,
            created_at=datetime.now().isoformat(),
            phase="collecting"
        )

        # Phase 1: 收集
        raw_info = optimizer.collect_information(topic)

        # Phase 2: 结构化
        blocks = optimizer.structure_knowledge(raw_info, topic)
        plan.knowledge_blocks = [asdict(b) for b in blocks]

        # Phase 3: 模式
        patterns = optimizer.accumulate_patterns(topic, [])
        plan.patterns = [asdict(p) for p in patterns]

        # Phase 4: 练习计划
        practice = optimizer.generate_practice_plan(blocks, patterns)

        # 保存计划
        plan_file = PLANS_DIR / f"{topic.replace(' ', '_')}.json"
        with open(plan_file, "w") as f:
            plan_dict = {
                "topic": plan.topic,
                "created_at": plan.created_at,
                "phase": plan.phase,
                "knowledge_blocks": plan.knowledge_blocks,
                "patterns": plan.patterns,
                "practice_plan": practice
            }
            json.dump(plan_dict, f, indent=2, ensure_ascii=False)

        print(f"\n✅ 学习计划已保存: {plan_file}")
        print(f"\n📅 今日任务:")
        tasks = optimizer.generate_daily_tasks(plan)
        for i, task in enumerate(tasks, 1):
            print(f"   {i}. {task}")

        optimizer.print_status()

    elif action == "progress":
        optimizer.print_status()

    elif action == "continue":
        # 找到最近的学习计划
        plans = list(PLANS_DIR.glob("*.json"))
        if plans:
            latest = max(plans, key=lambda p: p.stat().st_mtime)
            with open(latest) as f:
                plan_data = json.load(f)

            print(f"\n📖 继续学习: {plan_data['topic']}")
            print(f"   当前阶段: {plan_data['phase']}")
            print(f"   知识块: {len(plan_data.get('knowledge_blocks', []))}")
            print(f"   模式: {len(plan_data.get('patterns', []))}")

        optimizer.print_status()

    elif action == "review":
        # 复盘优化
        print("\n🔄 本周复盘...")

        metrics = optimizer.check_progress()

        print("\n✅ 完成的好的:")
        for name, data in metrics.items():
            if data["percentage"] >= 80:
                print(f"   • {name}: {data['percentage']:.0f}%")

        print("\n⚠️ 需要改进:")
        for name, data in metrics.items():
            if data["percentage"] < 80:
                gap = data["target"] - data["current"]
                print(f"   • {name}: 差距 {gap}")

        print("\n💡 下周优化建议:")
        print("   • 增加专注时间块")
        print("   • 使用工具替代重复计算")

        optimizer.print_status()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("topic", nargs="?", help="学习主题")
    parser.add_argument("--action", "-a", default="start",
                       choices=["start", "continue", "progress", "review"],
                       help="执行动作")

    args = parser.parse_args()

    main(topic=args.topic, action=args.action)
