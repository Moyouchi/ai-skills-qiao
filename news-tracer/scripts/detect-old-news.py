#!/usr/bin/env python3
"""
旧闻翻新自动检测脚本 (Old News Recycling Detector)
配合 news-tracer 技能的步骤2b使用。

功能：接收当前消息和一组历史搜索结果，自动计算核心事实重叠率、
      识别包装手法、判定是否为旧闻翻新。

用法：
    python detect-old-news.py --current "当前消息JSON" --history "历史报道JSON数组" --threshold 6

输入格式 (JSON via stdin)：
{
    "current": {
        "claims": [
            {"subject": "比亚迪", "event": "裁员", "value": "80%", "location": "深圳"},
            ...
        ],
        "publish_date": "2026-07-03"
    },
    "history": [
        {
            "source": "财经网",
            "claims": [...],
            "publish_date": "2025-03-15",
            "url": "https://..."
        },
        ...
    ],
    "threshold_months": 6
}

输出格式 (JSON to stdout)：
{
    "is_old_news": true/false,
    "detection_method": "keyword_match" | "fact_overlap" | "narrative_match",
    "original_publish_date": "2025-03-15" | null,
    "interval_months": 16,
    "overlap_rate": 0.85,
    "packaging_tactics": ["标题更换", "时间戳删除", "情绪词添加"],
    "matched_historical_article": {...} | null,
    "confidence": "high" | "medium" | "low"
}
"""

import json
import sys
from datetime import datetime
from typing import Any


def parse_date(date_str: str | None) -> datetime | None:
    """解析日期字符串，支持多种格式。"""
    if not date_str:
        return None
    formats = [
        "%Y-%m-%d",
        "%Y-%m-%dT%H:%M:%S",
        "%Y/%m/%d",
        "%Y年%m月%d日",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except (ValueError, TypeError):
            continue
    return None


def months_between(d1: datetime, d2: datetime) -> int:
    """计算两个日期间的月份差（向下取整）。纯标准库实现，无外部依赖。"""
    return abs((d2.year - d1.year) * 12 + (d2.month - d1.month))


def extract_narrative_skeleton(claims: list[dict]) -> dict:
    """提取消息的叙事骨架：因果链、冲突结构、结论导向。"""
    subjects = {c.get("subject", "") for c in claims if c.get("subject")}
    events = {c.get("event", "") for c in claims if c.get("event")}
    values = {c.get("value", "") for c in claims if c.get("value")}
    locations = {c.get("location", "") for c in claims if c.get("location")}

    return {
        "subjects": list(subjects),
        "events": list(events),
        "values": list(values),
        "locations": list(locations),
        "claim_count": len(claims),
    }


def claim_key(claim: dict) -> str:
    """生成声明的标准化键值（忽略主体名称，保留事件类型和数值）。"""
    parts = []
    if claim.get("event"):
        parts.append(claim["event"])
    if claim.get("value"):
        parts.append(claim["value"])
    if claim.get("location"):
        parts.append(claim["location"])
    return "|".join(parts)


def compute_fact_overlap(current_skeleton: dict, history_skeleton: dict) -> float:
    """计算两个消息的事实重叠率（0.0 ~ 1.0）。"""
    cur_keys = {claim_key(c) for c in current_skeleton.get("claims", [current_skeleton])}
    hist_keys = {claim_key(c) for c in history_skeleton.get("claims", [history_skeleton])}

    if not cur_keys:
        return 0.0

    intersection = cur_keys & hist_keys
    return len(intersection) / len(cur_keys)


def detect_packaging_tactics(
    current: dict, history_item: dict, interval_months: int
) -> list[str]:
    """检测翻新包装手法。"""
    tactics = []

    cur_title = current.get("title", "")
    hist_title = history_item.get("title", "")

    # 标题相似但不同 → 标题更换
    if cur_title and hist_title and cur_title != hist_title:
        # 简单判断：标题长度差异>30% 或 关键词重合<50%
        cur_words = set(cur_title)
        hist_words = set(hist_title)
        if cur_words and hist_words:
            overlap = len(cur_words & hist_words) / max(len(cur_words), len(hist_words))
            if overlap < 0.5:
                tactics.append("标题更换")
            elif overlap >= 0.5 and cur_title != hist_title:
                tactics.append("标题微调")

    # 时间差超过阈值 → 可能删除了原始时间戳
    if interval_months >= 3:
        tactics.append("时间戳删除/隐藏")

    # 检测情绪词（简单版）
    emotional_words = [
        "震惊", "惊呆", "恐怖", "炸裂", "紧急", "突发", "不看后悔",
        "快看", "删前速看", "惊天", "万万没想到", "太可怕了",
    ]
    for word in emotional_words:
        if word in cur_title:
            tactics.append("情绪词添加")
            break

    return list(set(tactics))  # 去重


def detect(
    current: dict,
    history: list[dict],
    threshold_months: int = 6,
) -> dict[str, Any]:
    """主检测逻辑。"""

    current_date = parse_date(current.get("publish_date"))
    current_skeleton = extract_narrative_skeleton(current.get("claims", []))

    if not current_date:
        return {
            "is_old_news": False,
            "detection_method": "none",
            "original_publish_date": None,
            "interval_months": None,
            "overlap_rate": 0.0,
            "packaging_tactics": [],
            "matched_historical_article": None,
            "confidence": "low",
            "error": "无法解析当前消息日期",
        }

    best_match = None
    best_overlap = 0.0

    for hist_item in history:
        hist_date = parse_date(hist_item.get("publish_date"))
        if not hist_date:
            continue

        interval = months_between(current_date, hist_date)
        if interval < threshold_months:
            continue  # 未超过阈值，不判定为旧闻

        hist_skeleton = extract_narrative_skeleton(hist_item.get("claims", []))
        overlap = compute_fact_overlap(current_skeleton, hist_skeleton)

        if overlap > best_overlap:
            best_overlap = overlap
            best_match = {
                "item": hist_item,
                "date": hist_date,
                "interval": interval,
            }

    if best_match is None or best_overlap < 0.3:
        # 关键词直接匹配失败，尝试叙事结构匹配
        narrative_hits = []
        cur_narrative = extract_narrative_skeleton(current.get("claims", []))
        cur_events = " ".join(cur_narrative.get("events", []))
        cur_values = " ".join(cur_narrative.get("values", []))

        for hist_item in history:
            hist_date = parse_date(hist_item.get("publish_date"))
            if not hist_date:
                continue
            hist_narrative = extract_narrative_skeleton(hist_item.get("claims", []))
            hist_events = " ".join(hist_narrative.get("events", []))
            hist_values = " ".join(hist_narrative.get("values", []))

            if cur_events and hist_events and cur_events == hist_events:
                if cur_values and hist_values and cur_values == hist_values:
                    interval = months_between(current_date, hist_date)
                    if interval >= threshold_months:
                        narrative_hits.append({
                            "item": hist_item,
                            "date": hist_date,
                            "interval": interval,
                        })

        if narrative_hits:
            best = narrative_hits[0]
            tactics = detect_packaging_tactics(current, best["item"], best["interval"])
            tactics.append("叙事匹配（主体名/地点已替换）")
            return {
                "is_old_news": True,
                "detection_method": "narrative_match",
                "original_publish_date": best["date"].strftime("%Y-%m-%d"),
                "interval_months": best["interval"],
                "overlap_rate": 0.5,  # 叙事匹配无法精确计算重叠率
                "packaging_tactics": tactics,
                "matched_historical_article": best["item"],
                "confidence": "low",
                "note": "关键词未直接命中，通过叙事结构匹配发现疑似翻新，建议手动核实",
            }

        return {
            "is_old_news": False,
            "detection_method": "fact_overlap",
            "original_publish_date": None,
            "interval_months": None,
            "overlap_rate": best_overlap,
            "packaging_tactics": [],
            "matched_historical_article": None,
            "confidence": "high",
        }

    match_date = best_match["date"].strftime("%Y-%m-%d")
    tactics = detect_packaging_tactics(current, best_match["item"], best_match["interval"])
    confidence = "high" if best_overlap >= 0.7 else "medium"

    return {
        "is_old_news": best_overlap >= 0.7,
        "detection_method": "fact_overlap",
        "original_publish_date": match_date,
        "interval_months": best_match["interval"],
        "overlap_rate": round(best_overlap, 2),
        "packaging_tactics": tactics,
        "matched_historical_article": best_match["item"],
        "confidence": confidence,
    }


def main():
    """从stdin读取JSON，输出检测结果。"""
    try:
        if len(sys.argv) > 1 and sys.argv[1] == "--help":
            print(__doc__)
            sys.exit(0)

        # 从stdin读取
        raw_input = sys.stdin.read()
        if not raw_input.strip():
            print(json.dumps({"error": "无输入数据，请通过stdin提供JSON"}, ensure_ascii=False))
            sys.exit(1)

        data = json.loads(raw_input)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"JSON解析失败: {e}"}, ensure_ascii=False))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)

    current = data.get("current", {})
    history = data.get("history", [])
    threshold = data.get("threshold_months", 6)

    if not current.get("claims"):
        print(json.dumps({"error": "缺少current.claims字段"}, ensure_ascii=False))
        sys.exit(1)

    result = detect(current, history, threshold)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
