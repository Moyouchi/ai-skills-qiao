#!/usr/bin/env python3
"""CEI可信度评分计算器。

用于步骤3的可信度评分，避免AI手工计算错误。
从stdin读取JSON格式的评分数据，输出计算结果。
"""

import json
import sys


def calculate_cei(scores: dict, is_old_news: bool = False, is_over_30_days: bool = False,
                  independent_ratio: float = 1.0, authoritative_citation_bonus: float = 0.0) -> dict:
    """计算CEI综合可信度分数。

    Args:
        scores: 五维度评分字典，每维度1-10分
            - correction_rate: 信源更正率
            - cross_source_consistency: 跨信源一致性
            - attribution_completeness: 署名完整性
            - fact_check_citations: 事实核查引用
            - propagation_depth: 传播深度衰减
        is_old_news: 是否为旧闻翻新（触发-15分惩罚）
        is_over_30_days: 是否超过30天（调整权重）

    Returns:
        dict: 包含各维度加权得分、总分、判定结果
    """
    # 默认权重
    weights = {
        "correction_rate": 0.25,
        "cross_source_consistency": 0.30,
        "attribution_completeness": 0.15,
        "fact_check_citations": 0.20,
        "propagation_depth": 0.10,
    }

    # 时效性调整：传播深度衰减权重降为5%，差额给跨信源一致性
    if is_over_30_days:
        weights["propagation_depth"] = 0.05
        weights["cross_source_consistency"] = 0.35

    # 中文互联网信源独立性折扣
    independence_discount = 1.0
    if independent_ratio < 0.8:
        if independent_ratio >= 0.5:
            independence_discount = 0.8
        elif independent_ratio >= 0.3:
            independence_discount = 0.6
        else:
            independence_discount = 0.4

    # 应用折扣到跨信源一致性
    if independent_ratio < 1.0:
        scores["cross_source_consistency"] = round(scores["cross_source_consistency"] * independence_discount, 1)

    # 计算加权得分
    weighted_sum = sum(scores[k] * weights[k] for k in weights)
    total = weighted_sum * 20
    # 中文权威引用加分（在加权总分基础上叠加）
    total += authoritative_citation_bonus

    # 旧闻翻新惩罚
    if is_old_news:
        total -= 15

    total = round(max(0, min(100, total)), 1)

    # 判定
    if total >= 80:
        verdict = "可信"
    elif total >= 60:
        verdict = "基本可信"
    elif total >= 40:
        verdict = "存疑"
    else:
        verdict = "不可信"

    return {
        "weighted_details": {k: round(scores[k] * weights[k], 2) for k in weights},
        "weights_used": weights,
        "total_score": total,
        "verdict": verdict,
        "old_news_penalty_applied": is_old_news,
        "time_adjustment_applied": is_over_30_days,
        "independence_discount_applied": independence_discount if independent_ratio < 1.0 else None,
        "authoritative_citation_bonus": authoritative_citation_bonus,
    }


def main():
    """从stdin读取JSON输入，输出计算结果。"""
    try:
        input_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"JSON解析失败: {e}"}, ensure_ascii=False))
        sys.exit(1)

    # 提取参数
    claim_id = input_data.get("claim_id", "unknown")
    scores = {
        "correction_rate": input_data.get("correction_rate", 1),
        "cross_source_consistency": input_data.get("cross_source_consistency", 1),
        "attribution_completeness": input_data.get("attribution_completeness", 1),
        "fact_check_citations": input_data.get("fact_check_citations", 1),
        "propagation_depth": input_data.get("propagation_depth", 1),
    }
    is_old_news = input_data.get("is_old_news", False)
    is_over_30_days = input_data.get("is_over_30_days", False)
    independent_ratio = input_data.get("independent_ratio", 1.0)
    authoritative_citation_bonus = input_data.get("authoritative_citation_bonus", 0.0)

    result = calculate_cei(scores, is_old_news, is_over_30_days, independent_ratio, authoritative_citation_bonus)
    result["claim_id"] = claim_id

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    # 也可直接作为模块调用
    if sys.stdin.isatty():
        # 交互式演示
        demo = {
            "correction_rate": 7,
            "cross_source_consistency": 10,
            "attribution_completeness": 7,
            "fact_check_citations": 7,
            "propagation_depth": 7,
        }
        print("=== 演示计算（高分案例 - 标准模式）===")
        print(json.dumps(calculate_cei(demo), ensure_ascii=False, indent=2))

        # 中文互联网适配演示
        demo_zh = {
            "correction_rate": 10,
            "cross_source_consistency": 10,
            "attribution_completeness": 7,
            "fact_check_citations": 7,
            "propagation_depth": 10,
        }
        print("\n=== 演示计算（中文互联网 - 通稿链场景）===")
        print(json.dumps(
            calculate_cei(demo_zh, independent_ratio=0.33, authoritative_citation_bonus=1.5),
            ensure_ascii=False, indent=2
        ))
    else:
        main()
