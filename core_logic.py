"""
Intelligence Optimizer v2.0 - 强化版人类智能优化系统

理论修正：
- 增加「强制检查点」(Checkpoints)
- 增加「激励机制」(Reward System)
- 增加「社交验证」(Social Proof)
- 缩短为「日循环」(Daily Loop)

核心循环：
收集 → 结构化 → 测试 → 奖励 → 下一轮
"""

import json
import os
from pathlib import Path
from datetime import datetime, timedelta
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional
import random

BASE_DIR = Path.home() / ".intelligence-optimizer"
KNOWLEDGE_DIR = BASE_DIR / "knowledge"
PLANS_DIR = BASE_DIR / "plans"
CACHE_DIR = BASE_DIR / "cache"

# ===== 核心配置 =====

# 日目标（非周目标）
DAILY_TARGETS = {
    "knowledge_blocks": 8,      # 每天8个知识块（50/7≈8）
    "patterns": 3,               # 每天3个模式（20/7≈3）
    "practice_reps": 50,         # 每天50次练习
    "focus_blocks": 4,           # 每天4个专注块
    "test_pass_rate": 0.85,      # 测试通过率85%
}

# 激励系统
REWARDS = {
    "knowledge_block": 10,       # 每个知识块10分
    "pattern": 20,               # 每个模式20分
    "correct_practice": 2,       # 每次正确练习2分
    "focus_block": 25,           # 每个专注块25分
    "daily_complete": 50,        # 每日完成奖励50分
    "streak_bonus": lambda n: n * 5,  # 连续天数奖励
}

# 惩罚系统（反向激励）
PENALTIES = {
    "wrong_practice": -1,        # 错误练习-1分
    "skip_day": -20,             # 跳过一天-20分
    "distraction": -5,           # 分心记录-5分
}


@dataclass
class KnowledgeBlock:
    """知识块 v2 - 强化三元组"""
    id: str
    concept: str                 # 概念（一句话）
    conditions: List[str]        # 条件（场景）
    results: List[str]           # 结果（产出）
    example: str                 # 案例（具体）
    counter_example: str = ""    # 反例（边界）
    source: str = ""
    mastery: int = 0             # 掌握度 0-5
    created_at: str = ""
    tested_at: str = ""          # 上次测试时间
    test_correct: int = 0        # 测试正确次数
    test_total: int = 0          # 测试总次数


@dataclass
class Pattern:
    """模式 v2 - 快速判断规则"""
    id: str
    name: str
    trigger: str                 # 触发条件
    quick_rule: str              # ≤3秒判断规则
    success_signals: List[str]   # 成功信号
    failure_signals: List[str]   # 失败信号
    confidence: float = 0.5      # 置信度
    uses: int = 0                # 使用次数
    correct_uses: int = 0        # 正确使用次数
    created_at: str = ""         # 创建时间


@dataclass
class DailyLog:
    """每日日志"""
    date: str
    knowledge_blocks: int = 0
    patterns: int = 0
    practice_correct: int = 0
    practice_wrong: int = 0
    focus_blocks: int = 0
    score: int = 0
    streak: int = 0
    completed: bool = False
    notes: List[str] = field(default_factory=list)


@dataclass
class Checkpoint:
    """强制检查点"""
    time: str                    # HH:MM
    type: str                    # review, test, break
    task: str
    completed: bool = False
    result: str = ""


class IntelligenceOptimizerV2:
    """强化版智能优化器"""

    def __init__(self):
        self._ensure_dirs()
        self.today = datetime.now().strftime("%Y-%m-%d")
        self.daily_log = self._load_daily_log()

    def _ensure_dirs(self):
        for d in [BASE_DIR, KNOWLEDGE_DIR, PLANS_DIR, CACHE_DIR]:
            d.mkdir(parents=True, exist_ok=True)

    def _load_daily_log(self) -> DailyLog:
        log_file = BASE_DIR / "daily_logs" / f"{self.today}.json"
        log_file.parent.mkdir(parents=True, exist_ok=True)

        if log_file.exists():
            with open(log_file) as f:
                return DailyLog(**json.load(f))
        return DailyLog(date=self.today)

    def _save_daily_log(self):
        log_file = BASE_DIR / "daily_logs" / f"{self.today}.json"
        log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(log_file, "w") as f:
            json.dump(asdict(self.daily_log), f, indent=2, ensure_ascii=False)

    # ===== 核心方法 =====

    def add_knowledge_block(
        self,
        concept: str,
        conditions: List[str],
        results: List[str],
        example: str,
        source: str = "manual"
    ) -> KnowledgeBlock:
        """
        添加知识块（强化版）

        要求：
        - concept: 一句话说清楚
        - conditions: 至少2个条件
        - results: 至少1个结果
        - example: 具体案例
        """

        # 验证输入
        if not concept or len(concept) > 100:
            raise ValueError("概念需要1-100字")

        if len(conditions) < 1:
            raise ValueError("至少需要1个条件")

        # 创建知识块
        block = KnowledgeBlock(
            id=f"kb_{datetime.now().strftime('%Y%m%d%H%M%S')}_{random.randint(1000,9999)}",
            concept=concept,
            conditions=conditions,
            results=results,
            example=example,
            source=source,
            created_at=datetime.now().isoformat()
        )

        # 保存知识块
        kb_file = KNOWLEDGE_DIR / f"{block.id}.json"
        with open(kb_file, "w") as f:
            json.dump(asdict(block), f, indent=2, ensure_ascii=False)

        # 更新日统计
        self.daily_log.knowledge_blocks += 1
        self.daily_log.score += REWARDS["knowledge_block"]
        self._save_daily_log()

        return block

    def add_pattern(
        self,
        name: str,
        trigger: str,
        quick_rule: str,
        success_signals: List[str],
        failure_signals: List[str]
    ) -> Pattern:
        """
        添加模式（快速判断规则）

        要求：
        - trigger: 出现什么情况触发
        - quick_rule: ≤3秒判断规则
        - signals: 至少各1个成功/失败信号
        """

        pattern = Pattern(
            id=f"pat_{datetime.now().strftime('%Y%m%d%H%M%S')}_{random.randint(1000,9999)}",
            name=name,
            trigger=trigger,
            quick_rule=quick_rule,
            success_signals=success_signals,
            failure_signals=failure_signals,
            created_at=datetime.now().isoformat()
        )

        # 保存模式
        pat_file = KNOWLEDGE_DIR / f"{pattern.id}.json"
        with open(pat_file, "w") as f:
            json.dump(asdict(pattern), f, indent=2, ensure_ascii=False)

        # 更新日统计
        self.daily_log.patterns += 1
        self.daily_log.score += REWARDS["pattern"]
        self._save_daily_log()

        return pattern

    def record_practice(self, correct: bool, topic: str = "") -> dict:
        """记录练习结果"""
        if correct:
            self.daily_log.practice_correct += 1
            self.daily_log.score += REWARDS["correct_practice"]
        else:
            self.daily_log.practice_wrong += 1
            self.daily_log.score += PENALTIES["wrong_practice"]

        self._save_daily_log()

        # 返回进度
        total = self.daily_log.practice_correct + self.daily_log.practice_wrong
        rate = self.daily_log.practice_correct / total if total > 0 else 0

        return {
            "correct": correct,
            "today_correct": self.daily_log.practice_correct,
            "today_wrong": self.daily_log.practice_wrong,
            "total_today": total,
            "pass_rate": f"{rate:.1%}",
            "daily_score": self.daily_log.score,
            "streak": self.daily_log.streak
        }

    def record_focus_block(self, duration_min: int = 50, notes: str = "") -> dict:
        """记录专注块"""
        self.daily_log.focus_blocks += 1
        self.daily_log.score += REWARDS["focus_block"]
        if notes:
            self.daily_log.notes.append(f"专注块{self.daily_log.focus_blocks}: {notes}")

        self._check_daily_complete()
        self._save_daily_log()

        return {
            "focus_blocks_today": self.daily_log.focus_blocks,
            "target": DAILY_TARGETS["focus_blocks"],
            "remaining": max(0, DAILY_TARGETS["focus_blocks"] - self.daily_log.focus_blocks),
            "score": self.daily_log.score
        }

    def _check_daily_complete(self):
        """检查是否完成每日目标"""
        kb_ok = self.daily_log.knowledge_blocks >= DAILY_TARGETS["knowledge_blocks"]
        pat_ok = self.daily_log.patterns >= DAILY_TARGETS["patterns"]
        prac_ok = (self.daily_log.practice_correct + self.daily_log.practice_wrong) >= DAILY_TARGETS["practice_reps"]
        focus_ok = self.daily_log.focus_blocks >= DAILY_TARGETS["focus_blocks"]

        if kb_ok and pat_ok and prac_ok and focus_ok:
            if not self.daily_log.completed:
                self.daily_log.completed = True
                self.daily_log.score += REWARDS["daily_complete"]

                # 连续天数奖励
                self._update_streak()

    def _update_streak(self):
        """更新连续天数"""
        # 检查昨天日志
        yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        yesterday_log = BASE_DIR / "daily_logs" / f"{yesterday}.json"

        if yesterday_log.exists():
            with open(yesterday_log) as f:
                y_data = json.load(f)
                if y_data.get("completed"):
                    streak = y_data.get("streak", 0) + 1
                else:
                    streak = 1
        else:
            streak = 1

        self.daily_log.streak = streak
        self.daily_log.score += REWARDS["streak_bonus"](streak)

    # ===== 检查点系统 =====

    def generate_checkpoints(self) -> List[Checkpoint]:
        """生成今日检查点"""
        checkpoints = [
            Checkpoint("09:00", "review", "晨间回顾：昨日学习内容"),
            Checkpoint("10:30", "test", "测试检查点1：随机抽取知识块测试"),
            Checkpoint("12:00", "break", "午间休息：整理上午进度"),
            Checkpoint("14:30", "test", "测试检查点2：模式识别练习"),
            Checkpoint("16:00", "review", "下午回顾：今日知识块整理"),
            Checkpoint("18:00", "test", "测试检查点3：综合测试"),
            Checkpoint("21:00", "review", "晚间复盘：明日期计划"),
        ]
        return checkpoints

    # ===== 报告系统 =====

    def generate_daily_report(self) -> str:
        """生成每日报告"""
        report = []
        report.append("\n" + "="*50)
        report.append(f"📊 每日学习报告 - {self.today}")
        report.append("="*50)

        # 进度条
        metrics = [
            ("知识块", self.daily_log.knowledge_blocks, DAILY_TARGETS["knowledge_blocks"]),
            ("模式", self.daily_log.patterns, DAILY_TARGETS["patterns"]),
            ("练习", self.daily_log.practice_correct + self.daily_log.practice_wrong, DAILY_TARGETS["practice_reps"]),
            ("专注块", self.daily_log.focus_blocks, DAILY_TARGETS["focus_blocks"]),
        ]

        for name, current, target in metrics:
            pct = min(100, current / target * 100)
            bar = "█" * int(pct/10) + "░" * (10 - int(pct/10))
            status = "✅" if pct >= 100 else "⏳"
            report.append(f"{status} {name}: [{bar}] {current}/{target} ({pct:.0f}%)")

        report.append("-"*50)

        # 得分
        report.append(f"💰 今日得分: {self.daily_log.score}")

        if self.daily_log.completed:
            report.append(f"🔥 连续天数: {self.daily_log.streak}")
            report.append("✅ 每日目标已完成！")

        # 通过率
        total_practice = self.daily_log.practice_correct + self.daily_log.practice_wrong
        if total_practice > 0:
            pass_rate = self.daily_log.practice_correct / total_practice
            rate_status = "✅" if pass_rate >= DAILY_TARGETS["test_pass_rate"] else "⚠️"
            report.append(f"{rate_status} 测试通过率: {pass_rate:.1%}")

        report.append("="*50)

        # 建议
        incomplete = [m for m in metrics if m[1] < m[2]]
        if incomplete:
            lowest = min(incomplete, key=lambda x: x[1]/x[2])
            report.append(f"\n💡 建议: 优先完成「{lowest[0]}」")

        return "\n".join(report)

    def generate_weekly_report(self) -> str:
        """生成周报告"""
        # 查找本周所有日志
        logs_dir = BASE_DIR / "daily_logs"
        week_logs = []

        for i in range(7):
            day = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
            log_file = logs_dir / f"{day}.json"
            if log_file.exists():
                with open(log_file) as f:
                    week_logs.append(json.load(f))

        if not week_logs:
            return "⚠️ 本周暂无学习记录"

        report = []
        report.append("\n" + "="*50)
        report.append("📊 周报告 - 本周学习总结")
        report.append("="*50)

        total_kb = sum(l.get("knowledge_blocks", 0) for l in week_logs)
        total_pat = sum(l.get("patterns", 0) for l in week_logs)
        total_prac = sum(l.get("practice_correct", 0) + l.get("practice_wrong", 0) for l in week_logs)
        total_focus = sum(l.get("focus_blocks", 0) for l in week_logs)
        total_score = sum(l.get("score", 0) for l in week_logs)
        completed_days = sum(1 for l in week_logs if l.get("completed"))

        report.append(f"📅 学习天数: {len(week_logs)}/7")
        report.append(f"📚 总知识块: {total_kb} (目标: {DAILY_TARGETS['knowledge_blocks'] * 7})")
        report.append(f"🎯 总模式: {total_pat} (目标: {DAILY_TARGETS['patterns'] * 7})")
        report.append(f"🏋️ 总练习: {total_prac} (目标: {DAILY_TARGETS['practice_reps'] * 7})")
        report.append(f"🧘 总专注块: {total_focus} (目标: {DAILY_TARGETS['focus_blocks'] * 7})")
        report.append("-"*50)
        report.append(f"💰 总得分: {total_score}")
        report.append(f"✅ 完成天数: {completed_days}/7")

        return "\n".join(report)


# ===== CLI =====

def main():
    import argparse

    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="cmd")

    # 添加知识块
    kb_parser = subparsers.add_parser("kb")
    kb_parser.add_argument("--concept", "-c", required=True)
    kb_parser.add_argument("--conditions", nargs="+", required=True)
    kb_parser.add_argument("--results", nargs="+", required=True)
    kb_parser.add_argument("--example", "-e", required=True)

    # 添加模式
    pat_parser = subparsers.add_parser("pattern")
    pat_parser.add_argument("--name", "-n", required=True)
    pat_parser.add_argument("--trigger", "-t", required=True)
    pat_parser.add_argument("--rule", "-r", required=True)
    pat_parser.add_argument("--success", nargs="+", required=True)
    pat_parser.add_argument("--failure", nargs="+", required=True)

    # 记录练习
    prac_parser = subparsers.add_parser("practice")
    prac_parser.add_argument("--correct", type=lambda x: x.lower() == "true", required=True)

    # 记录专注
    focus_parser = subparsers.add_parser("focus")
    focus_parser.add_argument("--duration", type=int, default=50)

    # 报告
    subparsers.add_parser("report")
    subparsers.add_parser("week")

    args = parser.parse_args()

    optimizer = IntelligenceOptimizerV2()

    if args.cmd == "kb":
        block = optimizer.add_knowledge_block(
            args.concept, args.conditions, args.results, args.example
        )
        print(f"✅ 知识块已创建: {block.id}")
        print(optimizer.generate_daily_report())

    elif args.cmd == "pattern":
        pattern = optimizer.add_pattern(
            args.name, args.trigger, args.rule, args.success, args.failure
        )
        print(f"✅ 模式已创建: {pattern.id}")
        print(optimizer.generate_daily_report())

    elif args.cmd == "practice":
        result = optimizer.record_practice(args.correct)
        status = "✅" if result["correct"] else "❌"
        print(f"{status} 正确: {result['today_correct']}, 错误: {result['today_wrong']}")
        print(f"   通过率: {result['pass_rate']}, 得分: {result['daily_score']}")

    elif args.cmd == "focus":
        result = optimizer.record_focus_block(args.duration)
        print(f"✅ 专注块: {result['focus_blocks_today']}/{result['target']}")
        print(optimizer.generate_daily_report())

    elif args.cmd == "report":
        print(optimizer.generate_daily_report())

    elif args.cmd == "week":
        print(optimizer.generate_weekly_report())

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
