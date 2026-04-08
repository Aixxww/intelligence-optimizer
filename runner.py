#!/usr/bin/env python3
"""
Intelligence Optimizer - 交互式学习系统
与Claude协同工作，自动搜索和结构化知识
"""

import json
import sys
from pathlib import Path
from datetime import datetime

BASE_DIR = Path.home() / ".intelligence-optimizer"
PLANS_DIR = BASE_DIR / "plans"
PROGRESS_FILE = BASE_DIR / "progress.json"

def load_plan(topic: str) -> dict:
    """加载学习计划"""
    plan_file = PLANS_DIR / f"{topic.replace(' ', '_')}.json"
    if plan_file.exists():
        with open(plan_file) as f:
            return json.load(f)
    return None

def update_plan(topic: str, updates: dict):
    """更新学习计划"""
    plan = load_plan(topic) or {}
    plan.update(updates)
    plan_file = PLANS_DIR / f"{topic.replace(' ', '_')}.json"
    with open(plan_file, "w") as f:
        json.dump(plan, f, indent=2, ensure_ascii=False)

def record_knowledge_block(topic: str, concept: str, conditions: list, results: list, source: str):
    """记录知识块"""
    plan = load_plan(topic) or {"topic": topic, "knowledge_blocks": [], "patterns": []}

    block = {
        "concept": concept,
        "conditions": conditions,
        "results": results,
        "source": source,
        "created_at": datetime.now().isoformat(),
        "mastery_level": 0
    }

    plan["knowledge_blocks"].append(block)
    update_plan(topic, plan)

    # 更新进度
    progress = load_progress()
    progress["weekly_knowledge_blocks"] = progress.get("weekly_knowledge_blocks", 0) + 1
    progress["total_knowledge_blocks"] = progress.get("total_knowledge_blocks", 0) + 1
    save_progress(progress)

    print(f"✅ 知识块已记录: {concept}")

    return block

def record_pattern(topic: str, name: str, scenario: str, success_factors: list,
                   failure_factors: list, quick_rule: str):
    """记录模式"""
    plan = load_plan(topic) or {"topic": topic, "knowledge_blocks": [], "patterns": []}

    pattern = {
        "name": name,
        "scenario": scenario,
        "success_factors": success_factors,
        "failure_factors": failure_factors,
        "quick_rule": quick_rule,
        "created_at": datetime.now().isoformat()
    }

    plan["patterns"].append(pattern)
    update_plan(topic, plan)

    progress = load_progress()
    progress["weekly_patterns"] = progress.get("weekly_patterns", 0) + 1
    progress["total_patterns"] = progress.get("total_patterns", 0) + 1
    save_progress(progress)

    print(f"✅ 模式已记录: {name}")

    return pattern

def record_practice(topic: str, correct: bool, notes: str = ""):
    """记录练习"""
    plan = load_plan(topic)
    if not plan:
        print(f"⚠️ 未找到学习计划: {topic}")
        return

    practice_log = plan.get("practice_log", [])

    log_entry = {
        "correct": correct,
        "notes": notes,
        "timestamp": datetime.now().isoformat()
    }

    practice_log.append(log_entry)
    plan["practice_log"] = practice_log
    update_plan(topic, plan)

    # 更新连续正确次数
    progress = load_progress()

    if correct:
        progress["consecutive_correct"] = progress.get("consecutive_correct", 0) + 1
    else:
        progress["consecutive_correct"] = 0

    save_progress(progress)

    status = "✅" if correct else "❌"
    print(f"{status} 练习记录: {'正确' if correct else '错误'}")
    print(f"   连续正确: {progress['consecutive_correct']}/50")

def record_focus_block(topic: str, duration_min: int = 50):
    """记录专注时间块"""
    progress = load_progress()
    progress["focus_blocks_today"] = progress.get("focus_blocks_today", 0) + 1
    save_progress(progress)

    print(f"✅ 专注块已记录: {duration_min}分钟")
    print(f"   今日专注块: {progress['focus_blocks_today']}/4")

def load_progress() -> dict:
    """加载进度"""
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE) as f:
            return json.load(f)
    return {}

def save_progress(progress: dict):
    """保存进度"""
    progress["last_update"] = datetime.now().isoformat()
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f, indent=2, ensure_ascii=False)

def generate_daily_report():
    """生成每日报告"""
    progress = load_progress()

    print("\n" + "="*50)
    print("📊 今日学习报告")
    print("="*50)

    metrics = {
        "知识块": (progress.get("weekly_knowledge_blocks", 0), 50),
        "模式": (progress.get("weekly_patterns", 0), 20),
        "连续正确": (progress.get("consecutive_correct", 0), 50),
        "专注块": (progress.get("focus_blocks_today", 0), 4),
    }

    for name, (current, target) in metrics.items():
        pct = current / target * 100 if target > 0 else 0
        status = "✅" if pct >= 100 else "⏳"
        bar = "█" * int(pct / 10) + "░" * (10 - int(pct / 10))
        print(f"{status} {name}: [{bar}] {current}/{target} ({pct:.0f}%)")

    print("="*50)

    # 自动建议
    incomplete = [(k, v) for k, v in metrics.items() if v[0] < v[1]]
    if incomplete:
        lowest = min(incomplete, key=lambda x: x[1][0] / x[1][1])
        print(f"\n💡 建议: 优先完成「{lowest[0]}」")


# CLI 接口
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    # 记录知识块
    kb_parser = subparsers.add_parser("kb", help="记录知识块")
    kb_parser.add_argument("--topic", "-t", required=True)
    kb_parser.add_argument("--concept", "-c", required=True)
    kb_parser.add_argument("--conditions", nargs="+", default=[])
    kb_parser.add_argument("--results", nargs="+", default=[])

    # 记录模式
    pat_parser = subparsers.add_parser("pattern", help="记录模式")
    pat_parser.add_argument("--topic", "-t", required=True)
    pat_parser.add_argument("--name", "-n", required=True)
    pat_parser.add_argument("--scenario", "-s", required=True)

    # 记录练习
    practice_parser = subparsers.add_parser("practice", help="记录练习")
    practice_parser.add_argument("--topic", "-t", required=True)
    practice_parser.add_argument("--correct", type=lambda x: x.lower() == "true", required=True)

    # 记录专注块
    focus_parser = subparsers.add_parser("focus", help="记录专注块")
    focus_parser.add_argument("--topic", "-t", required=True)
    focus_parser.add_argument("--duration", type=int, default=50)

    # 生成报告
    subparsers.add_parser("report", help="生成报告")

    args = parser.parse_args()

    if args.command == "kb":
        record_knowledge_block(args.topic, args.concept, args.conditions, args.results, "manual")
    elif args.command == "pattern":
        record_pattern(args.topic, args.name, args.scenario, [], [], "")
    elif args.command == "practice":
        record_practice(args.topic, args.correct)
    elif args.command == "focus":
        record_focus_block(args.topic, args.duration)
    elif args.command == "report":
        generate_daily_report()
    else:
        parser.print_help()
