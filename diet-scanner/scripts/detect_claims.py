#!/usr/bin/env python3
"""
营销话术检测脚本——仅处理配料表层矛盾。
NRV 类宣称（高钙/高蛋白/非油炸）需要营养成分数据，由 calc_nrv.py（SKILL.md 步骤4）覆盖。
本脚本只检测：配料表与正面宣称的直接矛盾。
使用示例：python scripts/detect_claims.py --claim "全麦" --ingredients "小麦粉,白砂糖,全麦粉,起酥油"
仅依赖 Python 标准库，无需安装第三方包。
"""
import argparse
import os
import re
import sys

# 确保能找到同目录下的 parse_ingredients 模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from parse_ingredients import parse_ingredients, is_additive


# 检测规则：（宣称词, 矛盾成分列表, 判定逻辑, 输出模板）
CLAIM_RULES = [
    {
        "claim": "0蔗糖|无蔗糖|不添加蔗糖",
        "conflict_ingredients": [
            "果葡糖浆", "麦芽糖浆", "麦芽糖", "蜂蜜", "浓缩果汁",
            "葡萄糖浆", "枫糖浆", "龙舌兰糖浆", "椰子糖",
        ],
        "output": "没加蔗糖，但加了{conflict}——两者代谢路径几乎一样。这不算真正的'无糖'。",
    },
    {
        "claim": "全麦",
        "check_position": 1,  # 检查配料表第1位
        "expected_first": ["全麦粉", "全粒小麦粉", "whole wheat flour"],
        "also_check": ["焦糖色（色素）", "焦糖色"],  # 用于伪装颜色
        "output": "配料表第一位是'{first}'不是全麦粉——这不是真全麦。{caramel}",
    },
    {
        "claim": "无添加|0添加|不含防腐剂",
        "detect_additives": True,
        "output": "配料表里含有{additive_list}，和包装上写的'无添加'矛盾。",
    },
    {
        "claim": "儿童|宝宝|婴幼儿|kids|baby",
        "check_thresholds": {
            "sugar_g_per_100g": 10,
            "sodium_mg_per_100g": 200,
        },
        "check_colors": ["柠檬黄", "日落黄", "诱惑红", "胭脂红", "亮蓝", "靛蓝"],
        "output": "糖含量{value}，这'儿童食品'成年人吃都嫌甜。{colors}",
    },
]


def detect_claim(claim_text: str, ingredients_text: str) -> list:
    """
    主检测函数。
    输入：claim_text = 包装正面宣称文字，ingredients_text = 配料表文字
    输出：[{"claim": str, "detected": bool, "output": str}, ...]
    """
    ingredients_lower = ingredients_text.lower()
    ingredients_list = re.split(r"[,，、;；\s]+", ingredients_text)
    ingredients_list = [i.strip() for i in ingredients_list if i.strip()]

    results = []

    for rule in CLAIM_RULES:
        # 检查宣称是否匹配
        claim_pattern = re.compile(rule["claim"], re.IGNORECASE)
        if not claim_pattern.search(claim_text):
            continue

        detected = False
        output = ""

        # 检测矛盾成分
        if "conflict_ingredients" in rule:
            conflicts_found = []
            for ci in rule["conflict_ingredients"]:
                if ci.lower() in ingredients_lower:
                    conflicts_found.append(ci)
            if conflicts_found:
                detected = True
                output = rule["output"].format(conflict="、".join(conflicts_found))

        # 检测配料表位次
        if "check_position" in rule:
            pos = rule["check_position"]
            if len(ingredients_list) >= pos:
                first = ingredients_list[pos - 1]
                expected = rule["expected_first"]
                if not any(e.lower() in first.lower() for e in expected):
                    detected = True
                    caramel = ""
                    if "also_check" in rule:
                        for ac in rule["also_check"]:
                            if ac.lower() in ingredients_lower:
                                caramel = f"还检测到{ac}（可能用于伪装全麦颜色）"
                                break
                    output = rule["output"].format(first=first, caramel=caramel)

        # 检测添加剂存在性
        if "detect_additives" in rule:
            parsed = parse_ingredients(ingredients_text)
            if parsed["additive_count"] > 0:
                detected = True
                additive_list = "、".join(parsed["additives"][:5])
                if parsed["additive_count"] > 5:
                    additive_list += f"等{parsed['additive_count']}种添加剂"
                output = rule["output"].format(additive_list=additive_list)

        # 检测儿童食品（色素 + 糖/钠阈值）
        if "check_thresholds" in rule and "check_colors" in rule:
            thresholds = rule["check_thresholds"]
            colors_found = []
            # 检测人工色素
            for c in rule["check_colors"]:
                if c.lower() in ingredients_lower:
                    colors_found.append(c)
            # 构建输出
            parts = []
            if colors_found:
                parts.append(f"含人工合成色素：{'、'.join(colors_found)}——多国已限制在儿童食品中使用")
                detected = True
            # 糖/钠阈值检测（尽力提取——如果配料表无营养成分数据则跳过）
            # 注：精确的糖/钠数值需要调用 calc_nrv.py，此处做初步筛查
            sugar_kw = ["白砂糖", "蔗糖", "果葡糖浆", "麦芽糖浆", "葡萄糖浆", "蜂蜜"]
            sugar_found = [kw for kw in sugar_kw if kw.lower() in ingredients_lower]
            if sugar_found and len(ingredients_list) > 0:
                # 粗略判断：糖类在配料表前 3 位 = 高糖风险
                sugar_positions = []
                for idx, ing in enumerate(ingredients_list):
                    for kw in sugar_kw:
                        if kw.lower() in ing.lower():
                            sugar_positions.append(idx + 1)
                            break
                if sugar_positions and min(sugar_positions) <= 3:
                    parts.append(f"糖类成分排配料表第 {min(sugar_positions)} 位（前三位意味含量高），对儿童食品来说过高")
                    detected = True
            salt_kw = ["食用盐", "食盐", "钠"]
            if any(kw.lower() in ingredients_lower for kw in salt_kw):
                parts.append("含添加盐——儿童食品建议低钠")
                detected = True
            value = "偏高" if detected else "需结合营养成分表确认"
            colors_msg = "；".join(parts) if parts else ""
            output = rule["output"].format(value=value, colors=colors_msg)

        results.append({
            "claim": rule["claim"],
            "detected": detected,
            "output": output if detected else "未检测到矛盾",
        })

    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="食品营销话术检测")
    parser.add_argument("--claim", type=str, required=True, help="包装正面宣称文字")
    parser.add_argument("--ingredients", type=str, required=True, help="配料表文字")
    args = parser.parse_args()

    results = detect_claim(args.claim, args.ingredients)

    found_any = False
    for r in results:
        if r["detected"]:
            found_any = True
            print(f"🕵️ 检测到可疑宣称：{r['output']}")

    if not found_any:
        print("✅ 未检测到与配料表矛盾的营销宣称")
