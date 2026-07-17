# 致粉刺评分表（0-5级）

> 维护方式：定期更新。最后更新：2026-07
> 数据来源：Fulton JE, Kligman AM. "Pomade acne." Arch Dermatol. 1968（兔耳实验分级原始方法）；后续研究扩展

## 评分标准

| 评分 | 风险等级 | 标识 | 说明 |
|:----:|---------|:----:|------|
| 0 | 不致粉刺 | ✅ | 无致粉刺风险 |
| 1 | 极低风险 | ✅ | 几乎不致粉刺 |
| 2 | 低风险 | 🟢 | 正常肤质安全，痘肌注意 |
| 3 | 中风险 | 🟡 | 痘肌慎用 |
| 4 | 高风险 | 🟠 | 痘肌不建议 |
| 5 | 极高风险 | 🔴 | 痘肌禁用 |

> **判定阈值：** 评分≥`comedogenic_warning_threshold`（默认3）时标记"痘肌慎用"

## 评分表

### 评分 0-1（不致粉刺，痘肌安全）

| 成分 | INCI名 | 评分 | 类别 |
|------|--------|:----:|------|
| 水 | Aqua | 0 | 溶剂 |
| 甘油 | Glycerin | 0 | 保湿 |
| 透明质酸钠 | Sodium Hyaluronate | 0 | 保湿 |
| 神经酰胺 | Ceramide | 0 | 屏障修复 |
| 角鲨烷 | Squalane | 1 | 保湿油脂 |
| 泛醇 | Panthenol | 0 | 修护 |
| 烟酰胺 | Niacinamide | 0 | 美白控油 |
| 维C | Ascorbic Acid | 0 | 抗氧化 |
| 水杨酸 | Salicylic Acid | 0 | 角质剥脱（反而治痘） |
| 壬二酸 | Azelaic Acid | 0 | 祛痘 |
| 过氧化苯甲酰 | Benzoyl Peroxide | 0 | 祛痘 |
| 尿素 | Urea | 0 | 保湿 |
| 海藻糖 | Trehalose | 0 | 保湿 |
| 甜菜碱 | Betaine | 0 | 保湿 |
| 氧化锌 | Zinc Oxide | 1 | 物理防晒 |
| 二氧化钛 | Titanium Dioxide | 1 | 物理防晒 |
| 矿油(化妆品级) | Mineral Oil | 0 | 封闭保湿 |
| 凡士林(化妆品级) | Petrolatum | 0 | 封闭保湿 |
| 辛酸/癸酸甘油三酯 | Caprylic/Capric Triglyceride | 1 | 中性油脂 |

### 评分 2（低风险，正常肤质安全）

| 成分 | INCI名 | 评分 | 类别 |
|------|--------|:----:|------|
| 维E | Tocopherol | 2 | 抗氧化（高浓度致痘） |
| 霍霍巴油 | Jojoba Oil | 2 | 油脂（低致痘） |
| 角鲨烯 | Squalene | 2 | 油脂（注意氧化） |
| 荷荷巴酯 | Jojoba Esters | 2 | 酯类 |
| 卡波姆 | Carbomer | 2 | 增稠剂 |

### 评分 3（中风险，痘肌慎用）

| 成分 | INCI名 | 评分 | 类别 |
|------|--------|:----:|------|
| 芦荟油 | Aloe Vera Oil | 3 | 油脂 |
| 橄榄油 | Olive Oil | 3 | 油脂 |
| 花生油 | Peanut Oil | 3 | 油脂 |
| 大豆油 | Soybean Oil | 3 | 油脂 |
| 羊毛脂 | Lanolin | 3 | 油脂（部分人过敏） |
| 硬脂酸 | Stearic Acid | 3 | 脂肪酸 |
| 鲸蜡醇 | Cetyl Alcohol | 3 | 脂肪醇 |

### 评分 4（高风险，痘肌不建议）

| 成分 | INCI名 | 评分 | 类别 |
|------|--------|:----:|------|
| 椰子油 | Coconut Oil | 4 | 油脂（高致粉刺） |
| 可可脂 | Cocoa Butter | 4 | 油脂 |
| 棕榈酸异丙酯 | Isopropyl Palmitate | 4 | 合成酯 |
| 肉豆蔻酸异丙酯 | Isopropyl Myristate | 4 | 合成酯 |
| 棕榈酸乙基己酯 | Ethylhexyl Palmitate | 4 | 合成酯 |
| 月桂酸 | Lauric Acid | 4 | 脂肪酸 |
| 油醇 | Oleyl Alcohol | 4 | 脂肪醇 |

### 评分 5（极高风险，痘肌禁用）

| 成分 | INCI名 | 评分 | 类别 |
|------|--------|:----:|------|
| 异丙基肉豆蔻酸酯 | Isopropyl Myristate (高浓度) | 5 | 合成酯 |
| 异丙基棕榈酸酯 | Isopropyl Palmitate (高浓度) | 5 | 合成酯 |
| 小麦胚芽油 | Wheat Germ Oil | 5 | 油脂 |
| 亚麻籽油 | Linseed Oil | 5 | 油脂 |

## 痘肌护肤建议

1. **避开评分≥3的成分**：尤其合成酯类（异丙基XX酸酯）和椰子油
2. **选择非致痘保湿**：透明质酸、甘油、神经酰胺、角鲨烷
3. **防晒选物理**：氧化锌/二氧化钛（评分1），避免化学防晒剂
4. **注意"无油"陷阱**：标"oil-free"的产品可能含合成酯替代，仍可能致痘
5. **矿油争议澄清**：化妆品级矿油致粉刺评分0，不会致痘（工业级矿油才有问题）