#!/usr/bin/env python3
"""
NRV% 自动计算脚本。
根据营养成分数值和食品份量，计算 NRV%（营养素参考值百分比）。
使用示例：python scripts/calc_nrv.py --sugar 12 --serving 60 --weight 100
仅依赖 Python 标准库，无需安装第三方包。
"""
import argparse
import sys


# NRV 基准值（GB 28050-2011，每日推荐摄入量）
NRV_BASELINE = {
    "energy_kj": 8400,        # kJ
    "energy_kcal": 2000,      # kcal
    "protein": 60,            # g
    "fat": 60,                # g (≤)
    "sat_fat": 20,            # g (≤)
    "trans_fat": 2,           # g (≤，实际应越低越好)
    "carbs": 300,             # g
    "sugar": 50,              # g (≤，WHO 建议 ≤25g 更优)
    "sodium": 2000,           # mg (≤)
    "fiber": 25,              # g
    "calcium": 800,           # mg
    "iron": 15,               # mg
    "vitamin_c": 100,         # mg
    "cholesterol": 300,       # mg (≤)
}


def calc_nrv_pct(value: float, nutrient: str) -> float:
    """计算 NRV%"""
    if nutrient not in NRV_BASELINE:
        raise ValueError(f"未定义的营养素：{nutrient}")
    baseline = NRV_BASELINE[nutrient]
    if baseline == 0:
        return 0
    return round((value / baseline) * 100, 1)


def threshold_level(nrv_pct: float, nutrient: str) -> str:
    """根据 NRV% 判定 🟢🟡🔴 等级"""
    # 反式脂肪特殊处理：>0 直接红色
    if nutrient == "trans_fat":
        return "🔴" if nrv_pct > 0 else "🟢"

    if nutrient in ("sugar", "sat_fat"):
        if nrv_pct <= 5:
            return "🟢"
        elif nrv_pct <= 15:
            return "🟡"
        else:
            return "🔴"
    elif nutrient == "sodium":
        if nrv_pct <= 5:
            return "🟢"
        elif nrv_pct <= 20:
            return "🟡"
        else:
            return "🔴"
    elif nutrient in ("energy_kj", "energy_kcal", "fat"):
        if nrv_pct <= 10:
            return "🟢"
        elif nrv_pct <= 20:
            return "🟡"
        else:
            return "🔴"
    # 蛋白质/纤维等正向指标
    elif nutrient in ("protein", "fiber", "calcium", "iron", "vitamin_c"):
        if nrv_pct >= 20:
            return "🟢"
        elif nrv_pct >= 10:
            return "🟡"
        else:
            return "⚪（偏低）"
    else:
        return "—"


def format_result(value: float, nrv_pct: float, nutrient: str, unit: str) -> str:
    """格式化单行输出"""
    level = threshold_level(nrv_pct, nutrient)
    return f"{value}{unit}（NRV {nrv_pct}%）→ {level}"


def analyze_nutrition(data: dict, serving_g: float = None, total_g: float = 100) -> dict:
    """
    主分析函数。
    输入：data = {"sugar": 12, "sodium": 280, ...}  # per 100g 值
          serving_g = 份量（g），如有则按份量折算 NRV%
          total_g = 总重（g），默认 100
    输出：{"results": [...], "one_liner": str, "warnings": [...]}
    """
    results = []
    warnings = []

    for nutrient, value in data.items():
        if nutrient not in NRV_BASELINE:
            warnings.append(f"未知营养素：{nutrient}，已跳过")
            continue

        if serving_g and total_g:
            # 按份量折算
            adjusted_value = (value / total_g) * serving_g
        else:
            adjusted_value = value
            serving_g = 100

        nrv_pct = calc_nrv_pct(adjusted_value, nutrient)

        # 单位映射
        unit_map = {
            "sodium": "mg", "calcium": "mg", "iron": "mg", "vitamin_c": "mg",
            "cholesterol": "mg",
        }
        unit = unit_map.get(nutrient, "g")

        results.append({
            "nutrient": nutrient,
            "value": adjusted_value,
            "unit": unit,
            "nrv_pct": nrv_pct,
            "level": threshold_level(nrv_pct, nutrient),
        })

    # 生成一句话摘要（取最差指标）
    highest_risk = None
    for r in results:
        if r["level"] in ("🔴", "⚪（偏低）"):
            highest_risk = r
            break
    if not highest_risk:
        for r in results:
            if r["level"] == "🟡":
                highest_risk = r
                break

    if highest_risk:
        one_liner = f"吃完这一份（{serving_g}g），{highest_risk['nutrient']}已占每日推荐摄入的{highest_risk['nrv_pct']}%"
    else:
        one_liner = f"营养成分整体在合理范围"

    return {"results": results, "one_liner": one_liner, "warnings": warnings}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="NRV% 营养计算器")
    parser.add_argument("--sugar", type=float, help="糖含量（g/100g）")
    parser.add_argument("--sodium", type=float, help="钠含量（mg/100g）")
    parser.add_argument("--fat", type=float, help="脂肪含量（g/100g）")
    parser.add_argument("--sat-fat", type=float, help="饱和脂肪（g/100g）")
    parser.add_argument("--trans-fat", type=float, help="反式脂肪（g/100g）")
    parser.add_argument("--protein", type=float, help="蛋白质（g/100g）")
    parser.add_argument("--carbs", type=float, help="碳水化合物（g/100g）")
    parser.add_argument("--energy", type=float, help="能量（kJ/100g）")
    parser.add_argument("--fiber", type=float, help="膳食纤维（g/100g）")
    parser.add_argument("--calcium", type=float, help="钙（mg/100g）")
    parser.add_argument("--serving", type=float, default=None, help="每份克数")
    parser.add_argument("--weight", type=float, default=100, help="总重（g），默认100")

    args = parser.parse_args()

    data = {}
    if args.sugar is not None: data["sugar"] = args.sugar
    if args.sodium is not None: data["sodium"] = args.sodium
    if args.fat is not None: data["fat"] = args.fat
    if getattr(args, 'sat_fat', None) is not None: data["sat_fat"] = getattr(args, 'sat_fat')
    if getattr(args, 'trans_fat', None) is not None: data["trans_fat"] = getattr(args, 'trans_fat')
    if args.protein is not None: data["protein"] = args.protein
    if args.carbs is not None: data["carbs"] = args.carbs
    if args.energy is not None: data["energy_kj"] = args.energy
    if args.fiber is not None: data["fiber"] = args.fiber
    if args.calcium is not None: data["calcium"] = args.calcium

    if not data:
        print("请提供至少一项营养成分数据。使用 --help 查看参数。")
        sys.exit(1)

    result = analyze_nutrition(data, serving_g=args.serving, total_g=args.weight)

    print(f"📊 每份 {args.serving or args.weight}g 营养分析：")
    for r in result["results"]:
        print(f"  {r['nutrient']}: {r['value']}{r['unit']}（NRV {r['nrv_pct']}%）→ {r['level']}")
    print(f"\n💡 {result['one_liner']}")
    if result["warnings"]:
        for w in result["warnings"]:
            print(f"⚠️ {w}")
