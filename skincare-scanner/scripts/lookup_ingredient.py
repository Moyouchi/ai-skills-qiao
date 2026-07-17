#!/usr/bin/env python3
# 依赖：Python 3.7+ 标准库（无第三方依赖）
"""
护肤品成分查找脚本——通过 INCI 名、中文名或别名精确匹配成分安全数据。
用法：
    python lookup_ingredient.py <成分名>
    python lookup_ingredient.py --list  # 列出所有可用成分
    python lookup_ingredient.py --stats # 数据库统计

在 SKILL.md 执行流程中，Agent 可调用此脚本进行精确成分匹配，
替代纯LLM模糊匹配，提高冷门成分识别准确率。
"""

import json
import sys
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "references", "ingredient-database.json")


def load_db():
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def lookup(query, db):
    """通过 INCI、中文名、别名多路径匹配。返回匹配结果或 None。"""
    query_lower = query.strip().lower()

    for ing in db:
        # 精确匹配 INCI
        if ing["inci"].lower() == query_lower:
            return ing
        # 精确匹配中文名
        if ing["zh_name"].lower() == query_lower:
            return ing
        # 模糊匹配别名列表
        for alias in ing["aliases"]:
            if alias.lower() == query_lower:
                return ing
        # 包含匹配（冷门成分/脱敏场景）
        if query_lower in ing["inci"].lower():
            return ing
        if query_lower in ing["zh_name"].lower():
            return ing
        for alias in ing["aliases"]:
            if query_lower in alias.lower():
                return ing

    return None


def format_result(ing, for_llm=True):
    """格式化单个成分为可读文本或 JSON。"""
    if for_llm:
        return (
            f"成分：{ing['zh_name']} ({ing['inci']})\n"
            f"EWG评分：{ing['ewg']}/10 ({'低危害' if ing['ewg']<=2 else '中危害' if ing['ewg']<=6 else '高危害'})\n"
            f"安全分类：{ing['safety_class']}\n"
            f"致粉刺评分：{ing['comedogenic']}/5\n"
            f"功效标签：{'/'.join(ing['efficacy'])}\n"
            f"成分类别：{ing['category']}\n"
            f"孕妇：{ing['pregnancy']}\n"
            f"敏感肌：{ing['sensitive_skin']}\n"
            f"备注：{ing['notes']}"
        )
    else:
        return json.dumps(ing, ensure_ascii=False, indent=2)


def list_all(db):
    """列出数据库中所有成分的 INCI + 中文名。"""
    for ing in db:
        print(f"{ing['inci']}  ({ing['zh_name']})")


def show_stats(db):
    """显示数据库统计信息。"""
    total = len(db)
    by_category = {}
    by_efficacy = {}
    by_pregnancy = {}
    by_sensitive = {}

    for ing in db:
        c = ing["category"]
        by_category[c] = by_category.get(c, 0) + 1
        for e in ing["efficacy"]:
            by_efficacy[e] = by_efficacy.get(e, 0) + 1
        p = ing["pregnancy"]
        by_pregnancy[p] = by_pregnancy.get(p, 0) + 1
        s = ing["sensitive_skin"]
        by_sensitive[s] = by_sensitive.get(s, 0) + 1

    print(f"数据库成分总数：{total}")
    print(f"\n按类别分布：")
    for k, v in sorted(by_category.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")
    print(f"\n按功效标签分布：")
    for k, v in sorted(by_efficacy.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")
    print(f"\n孕妇安全分布：")
    for k, v in sorted(by_pregnancy.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")
    print(f"\n敏感肌安全分布：")
    for k, v in sorted(by_sensitive.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")


def main():
    db = load_db()

    if len(sys.argv) < 2:
        print("用法：python lookup_ingredient.py <成分名>")
        print("     python lookup_ingredient.py --list")
        print("     python lookup_ingredient.py --stats")
        sys.exit(1)

    arg = sys.argv[1]

    if arg == "--list":
        list_all(db)
    elif arg == "--stats":
        show_stats(db)
    else:
        query = " ".join(sys.argv[1:])
        result = lookup(query, db)
        if result:
            print(format_result(result))
        else:
            print(f"NOT_FOUND: 数据库中未找到成分「{query}」")
            print("建议：1) 检查拼写 2) 尝试 INCI 英文名 3) 使用 --list 查看所有可用成分")
            sys.exit(2)


if __name__ == "__main__":
    main()