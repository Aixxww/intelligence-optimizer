#!/usr/bin/env python3
"""
Intelligence Optimizer Skill v2.0
人类智能优化学习系统 - 完整可执行版

核心理念：
将零散信息 → 结构化知识 → 模式识别 → 自动化直觉

日循环（强力闭环）：
收集 → 结构化 → 测试 → 奖励 → 下一轮

使用方式：
/learn <知识点>           # 开始学习新主题
/learn continue           # 继续上次学习
/learn practice           # 开始练习测试
/learn report             # 查看今日报告
/learn week               # 查看周报告
"""

import sys
import os

# 添加模块路径
sys.path.insert(0, os.path.expanduser("~/.claude/skills/intelligence-optimizer"))

from core_logic import (
    IntelligenceOptimizerV2,
    DAILY_TARGETS,
    REWARDS,
    KnowledgeBlock,
    Pattern
)

import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path.home() / ".intelligence-optimizer"

def learn_topic(topic: str):
    """
    学习新主题 - 主入口
    自动收集 → 结构化 → 计划生成
    """

    optimizer = IntelligenceOptimizerV2()

    print(f"\n🎯 开始学习: {topic}")
    print("="*50)

    # Phase 1: 搜索引导
    print("\n📚 Phase 1: 信息收集")
    print("请提供以下信息（我可帮你搜索）:\n")
    print(f"1. {topic} 的核心定义？")
    print(f"2. 学习 {topic} 的前置条件？")
    print(f"3. 掌握 {topic} 能达成什么？")
    print(f"4. 有哪些经典案例？\n")

    # 引导输入
    print("💡 输入示例（JSON格式）:")
    example = '''
{
  "concept": "MA均线判断趋势",
  "conditions": ["价格站稳MA60上方", "MA5>MA20"],
  "results": ["大概率上涨"],
  "example": "BTC站上MA60后涨幅30%"
}
'''
    print(example)

    return {
        "phase": "collecting",
        "topic": topic,
        "next_action": "请提供知识块信息，或让我搜索"
    }


def add_knowledge_interactive():
    """交互式添加知识块"""

    print("\n📝 添加知识块")
    print("-"*50)

    concept = input("概念（一句话）: ").strip()
    if not concept:
        print("⚠️ 概念不能为空")
        return None

    print("条件（多个用逗号分隔）:")
    conditions_input = input("> ").strip()
    conditions = [c.strip() for c in conditions_input.split(",") if c.strip()]

    print("结果（多个用逗号分隔）:")
    results_input = input("> ").strip()
    results = [r.strip() for r in results_input.split(",") if r.strip()]

    print("案例:")
    example = input("> ").strip()

    if not conditions or not example:
        print("⚠️ 条件和案例不能为空")
        return None

    # 创建知识块
    optimizer = IntelligenceOptimizerV2()
    block = optimizer.add_knowledge_block(
        concept=concept,
        conditions=conditions,
        results=results,
        example=example
    )

    print(f"\n✅ 知识块已创建: {block.id}")
    print(optimizer.generate_daily_report())

    return block


def start_practice_session(topic: str = None):
    """
    开始练习会话
    随机抽取知识块和模式进行测试
    """

    optimizer = IntelligenceOptimizerV2()

    # 加载所有知识块
    knowledge_dir = BASE_DIR / "knowledge"
    knowledge_blocks = []
    patterns = []

    for f in knowledge_dir.glob("kb_*.json"):
        with open(f) as fp:
            knowledge_blocks.append(json.load(fp))

    for f in knowledge_dir.glob("pat_*.json"):
        with open(fp) as fp:
            patterns.append(json.load(fp))

    if not knowledge_blocks and not patterns:
        print("⚠️ 暂无知识块或模式可供练习")
        print("请先添加知识: /learn <知识点>")
        return None

    print("\n🏋️ 开始练习会话")
    print("="*50)

    import random

    score = 0
    total = 0

    # 测试知识块
    if knowledge_blocks:
        kb = random.choice(knowledge_blocks)
        print(f"\n📚 知识块测试:")
        print(f"概念: {kb['concept']}")
        print(f"案例: {kb['example']}")
        print("\n问题: 这个知识块的条件是什么？")

        answer = input("> ").strip()

        # 简单匹配
        correct = any(c.lower() in answer.lower() for c in kb['conditions'])

        if correct:
            print("✅ 正确！")
            score += 1
        else:
            print(f"❌ 正确答案: {', '.join(kb['conditions'])}")

        total += 1

        # 记录结果
        optimizer.record_practice(correct)

    # 测试模式
    if patterns:
        pat = random.choice(patterns)
        print(f"\n🎯 模式测试:")
        print(f"触发条件: {pat['trigger']}")
        print(f"\n问题: 应该怎么快速判断？")

        answer = input("> ").strip()

        correct = pat['quick_rule'].lower() in answer.lower()

        if correct:
            print("✅ 正确！")
            print(f"规则: {pat['quick_rule']}")
            score += 1
        else:
            print(f"❌ 正确规则: {pat['quick_rule']}")

        total += 1

        optimizer.record_practice(correct)

    print("\n" + "="*50)
    print(f"本次得分: {score}/{total}")
    print(optimizer.generate_daily_report())

    return {"score": score, "total": total}


def generate_learning_plan(topic: str, days: int = 7):
    """
    生成学习计划
    """

    plan = {
        "topic": topic,
        "duration_days": days,
        "daily_plan": []
    }

    for day in range(1, days + 1):
        daily = {
            "day": day,
            "phase": get_phase(day),
            "tasks": get_daily_tasks(day),
            "targets": DAILY_TARGETS.copy()
        }
        plan["daily_plan"].append(daily)

    return plan


def get_phase(day: int) -> str:
    """获取对应阶段"""
    if day <= 2:
        return "收集信息"
    elif day <= 4:
        return "结构化整理"
    elif day <= 5:
        return "模式积累"
    else:
        return "自动化训练"


def get_daily_tasks(day: int) -> list:
    """获取每日任务"""
    base_tasks = [
        f"完成 {DAILY_TARGETS['knowledge_blocks']} 个知识块",
        f"完成 {DAILY_TARGETS['patterns']} 个模式",
        f"完成 {DAILY_TARGETS['practice_reps']} 次练习",
        f"完成 {DAILY_TARGETS['focus_blocks']} 个专注块",
    ]

    if day <= 2:
        return ["搜索相关资料", "提取核心概念"] + base_tasks[:2]
    elif day <= 4:
        return ["整理知识块", "建立索引"] + base_tasks
    elif day <= 5:
        return ["分析案例", "提取模式"] + base_tasks[1:]
    else:
        return ["重复练习", "压力测试"] + base_tasks[2:]


def show_status():
    """显示当前状态"""

    optimizer = IntelligenceOptimizerV2()

    print("\n" + "="*50)
    print("📊 Intelligence Optimizer 状态")
    print("="*50)

    # 今日进度
    print(optimizer.generate_daily_report())

    # 知识库统计
    knowledge_dir = BASE_DIR / "knowledge"
    kb_count = len(list(knowledge_dir.glob("kb_*.json")))
    pat_count = len(list(knowledge_dir.glob("pat_*.json")))

    print(f"\n📚 知识库:")
    print(f"   知识块: {kb_count}")
    print(f"   模式: {pat_count}")

    # 建议
    stats = optimizer.daily_log
    incomplete = []

    if stats.knowledge_blocks < DAILY_TARGETS["knowledge_blocks"]:
        incomplete.append(f"知识块差 {DAILY_TARGETS['knowledge_blocks'] - stats.knowledge_blocks} 个")

    if stats.patterns < DAILY_TARGETS["patterns"]:
        incomplete.append(f"模式差 {DAILY_TARGETS['patterns'] - stats.patterns} 个")

    if stats.practice_correct + stats.practice_wrong < DAILY_TARGETS["practice_reps"]:
        incomplete.append(f"练习差 {DAILY_TARGETS['practice_reps'] - stats.practice_correct - stats.practice_wrong} 次")

    if stats.focus_blocks < DAILY_TARGETS["focus_blocks"]:
        incomplete.append(f"专注块差 {DAILY_TARGETS['focus_blocks'] - stats.focus_blocks} 个")

    if incomplete:
        print(f"\n💡 今日待完成:")
        for item in incomplete:
            print(f"   • {item}")
    else:
        print("\n✅ 今日目标已全部完成！")


# ===== 主入口 =====

def main(action: str = "status", topic: str = None):
    """
    主入口
    """

    if action == "learn" and topic:
        return learn_topic(topic)

    elif action == "add":
        return add_knowledge_interactive()

    elif action == "practice":
        return start_practice_session(topic)

    elif action == "report":
        optimizer = IntelligenceOptimizerV2()
        print(optimizer.generate_daily_report())

    elif action == "week":
        optimizer = IntelligenceOptimizerV2()
        print(optimizer.generate_weekly_report())

    elif action == "status":
        return show_status()

    elif action == "plan" and topic:
        plan = generate_learning_plan(topic)
        print(json.dumps(plan, indent=2, ensure_ascii=False))

    else:
        print("""
使用方式:
  /learn <知识点>      开始学习新主题
  /learn add          交互式添加知识块
  /learn practice     开始练习测试
  /learn report       查看今日报告
  /learn week         查看周报告
  /learn status       查看状态
  /learn plan <主题>  生成学习计划
        """)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("action", nargs="?", default="status")
    parser.add_argument("topic", nargs="?", default=None)

    args = parser.parse_args()
    main(action=args.action, topic=args.topic)
