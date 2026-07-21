#!/usr/bin/env python3
"""
配料表文本拆分 + 归一化脚本。
处理分隔符多样的配料表文本，输出标准化成分列表。
使用示例：python scripts/parse_ingredients.py "小麦粉, 白砂糖、果葡糖浆；起酥油"
仅依赖 Python 标准库，无需安装第三方包。
"""
import re
import sys


# 俗名 → 标准名 映射表
ALIAS_MAP = {
    "味精": "谷氨酸钠",
    "小苏打": "碳酸氢钠",
    "苏打": "碳酸钠",
    "泡打粉": "复合膨松剂（含碳酸氢钠+酸性物质）",
    "大苏打": "碳酸氢钠",
    "明矾": "硫酸铝钾",
    "糖精": "糖精钠",
    "阿斯巴甜": "阿斯巴甜（含苯丙氨酸）",
    "BHA": "丁基羟基茴香醚（BHA）",
    "BHT": "二丁基羟基甲苯（BHT）",
    "TBHQ": "特丁基对苯二酚（TBHQ）",
    "VC": "维生素C（抗坏血酸）",
    "VE": "维生素E（生育酚）",
    "果胶": "果胶",
    "明胶": "明胶（动物来源）",
    "吉利丁": "明胶（动物来源）",
    "琼脂": "琼脂（海藻提取物）",
    "洋菜": "琼脂（海藻提取物）",
    # 常见缩写
    "CMC": "羧甲基纤维素钠",
    "MSG": "谷氨酸钠",
    "I+G": "5'-呈味核苷酸二钠",
    "TBHQ": "特丁基对苯二酚",
}

# 容易被忽略的非添加剂成分（天然食物组分）
NATURAL_COMPONENTS = {
    "水", "饮用水", "食用盐", "食盐", "白砂糖", "蔗糖", "冰糖", "红糖",
    "小麦粉", "全麦粉", "玉米淀粉", "马铃薯淀粉", "木薯淀粉",
    "植物油", "菜籽油", "大豆油", "花生油", "玉米油", "葵花籽油", "橄榄油", "棕榈油", "起酥油",
    "鸡蛋", "全蛋液", "蛋清", "蛋黄",
    "牛奶", "全脂奶粉", "脱脂奶粉", "乳清粉", "奶油", "黄油", "稀奶油", "炼乳",
    "可可粉", "可可脂", "可可液块", "代可可脂",
    "蜂蜜", "麦芽糖", "麦芽糖浆", "果葡糖浆", "葡萄糖浆", "枫糖浆",
    "食用香精", "食品用香精", "食用香料",
    "酵母", "食用酵母",
    "酱油", "食醋", "料酒", "蚝油",
    "复合调味料", "鸡精调味料", "牛肉粉调味料",
}

# 添加剂列表（常见关键词，用于区分"天然成分"和"添加剂"）
ADDITIVE_KEYWORDS = [
    "酸", "钠", "钾", "钙", "镁", "铁", "锌", "铝", "铵",
    "酯", "胶", "酶", "素", "红", "黄", "蓝", "绿", "白",
    "醇", "酚", "酮", "醛", "胺", "砜", "腈",
    "纤维素", "淀粉", "磷脂", "蛋白",
    "碳酸", "磷酸", "柠檬", "酒石", "苹果", "乳酸", "琥珀",
    "山梨", "苯甲", "脱氢", "丙酸", "双乙",
    "黄原", "卡拉", "瓜尔", "刺槐", "阿拉伯", "结冷", "明胶",
    "糊精", "环糊精",
    "蔗糖酯", "甘油酯", "丙二醇",
]

# 复合成分拆解
COMPOUND_SPLITS = {
    "复合膨松剂": ["碳酸氢钠", "酸性物质（如磷酸二氢钙/酒石酸氢钾）"],
    "复合调味料": ["多种调味成分（具体成分需查看包装详细标注）"],
    "食品用香精": ["食用香精（成分不公开）"],
    "食用香精香料": ["食用香精（成分不公开）"],
}


def is_additive(name: str) -> bool:
    """判断一个成分是否为食品添加剂（非天然成分）。"""
    if name in NATURAL_COMPONENTS:
        return False
    for kw in ADDITIVE_KEYWORDS:
        if kw in name:
            return True
    # 带"色"的色素类
    if "色" in name and len(name) > 1 and name != "焦糖色":
        return True
    return False


def parse_slashes(name: str) -> list:
    """处理成分中的斜杠分隔（如 单，双甘油脂肪酸酯）。"""
    if "/" in name:
        parts = re.split(r"/", name)
        base = parts[0].strip()
        return [base, name.strip()]
    return [name.strip()]


def normalize(name: str) -> str:
    """
    成分名称归一化：
    1. 去除括号内容（如 柠檬酸（食品添加剂）→ 柠檬酸）
    2. 查 ALIAS_MAP 映射
    3. 返回标准名
    """
    name = name.strip()
    # 去除中英文括号内容
    name = re.sub(r"[（(][^)）]*[)）]", "", name).strip()
    # 去除 E 编号（如 E330→柠檬酸）
    name = re.sub(r"\bE\d{3,4}[a-z]?\b", "", name, flags=re.IGNORECASE).strip()
    # 别名映射
    if name in ALIAS_MAP:
        return ALIAS_MAP[name]
    return name


def parse_ingredients(text: str, max_length: int = 2000) -> dict:
    """
    主解析函数。
    输入：配料表文本字符串
    输出：{"ingredients": [...], "additives": [...], "natural": [...],
           "additive_count": int, "total_count": int, "warnings": [...]}
    """
    warnings = []
    if not text or not text.strip():
        return {"ingredients": [], "additives": [], "natural": [],
                "additive_count": 0, "total_count": 0,
                "warnings": ["输入为空"]}

    # 长度截断
    if len(text) > max_length:
        text = text[:max_length]
        warnings.append(f"配料表较长（>{max_length}字符），已截断分析")

    # 按多分隔符拆分
    raw_parts = re.split(r"[,，、;；\s]+", text)
    raw_parts = [p.strip() for p in raw_parts if p.strip()]
    raw_parts = [p for p in raw_parts if len(p) > 0 and not p.isdigit()]

    # 归一化
    ingredients = []
    for part in raw_parts:
        normalized = normalize(part)
        if normalized:
            # 检查是否需要拆解复合成分
            if normalized in COMPOUND_SPLITS:
                sub_ingredients = COMPOUND_SPLITS[normalized]
                ingredients.extend(sub_ingredients)
                warnings.append(f"复合成分'{normalized}'已拆解为：{', '.join(sub_ingredients)}")
            else:
                # 处理斜杠分隔
                sub_parts = parse_slashes(normalized)
                ingredients.extend(sub_parts)

    # 去重（保持顺序）
    seen = set()
    unique_ingredients = []
    for ing in ingredients:
        if ing not in seen:
            seen.add(ing)
            unique_ingredients.append(ing)

    # 分类
    additives = [i for i in unique_ingredients if is_additive(i)]
    natural = [i for i in unique_ingredients if not is_additive(i)]

    return {
        "ingredients": unique_ingredients,
        "additives": additives,
        "natural": natural,
        "additive_count": len(additives),
        "total_count": len(unique_ingredients),
        "warnings": warnings,
    }


if __name__ == "__main__":
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
    else:
        text = sys.stdin.read().strip()

    result = parse_ingredients(text)
    print(f"总成分数：{result['total_count']}")
    print(f"添加剂数：{result['additive_count']}")
    print(f"\n天然成分（{len(result['natural'])}个）：")
    for i, ing in enumerate(result['natural'], 1):
        print(f"  {i}. {ing}")
    print(f"\n添加剂（{len(result['additives'])}个）：")
    for i, ad in enumerate(result['additives'], 1):
        print(f"  {i}. {ad}")
    if result['warnings']:
        print(f"\n⚠️ 提示：")
        for w in result['warnings']:
            print(f"  - {w}")
