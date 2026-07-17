# 联网搜索模板

> 随 Skill 分发，用于步骤1b（产品名搜索）和步骤5（联网校准）

## 产品成分表搜索模板

当用户输入产品名时，搜索该产品的成分表：

```
{产品名} 成分表 全成分
{产品名} ingredients full list
{产品名} INCI 成分
site:bevol.cn {产品名} 成分
site:incidecoder.com {产品名}
{产品名} 成分 分析 安全
```

**推荐成分查询网站：**
- bevol.cn（美丽修行）— 中文，含EWG评分
- incidecoder.com — 英文，含详细成分分析
- cosdna.com（CosDNA）— 中文，含致粉刺/敏感评分
- ewg.org/skindeep — EWG Skin Deep数据库

## 法规校准搜索模板

每 `search_refresh_days`（默认30天）校准一次禁用/限用清单：

```
化妆品禁用原料目录 最新 {YYYY-MM} 国家药监局
化妆品安全技术规范 更新 {YYYY}
site:nmpa.gov.cn 化妆品 禁用原料 公告 {YYYY}
site:nifdc.org.cn 化妆品安全技术规范 更新
化妆品 禁用原料目录 最新 {YYYY-MM}
国家药监局 化妆品原料 公告 {YYYY}
```

## 单成分安全查询模板

对数据库中未收录的成分，联网查询其安全评分：

```
{成分名} EWG rating safety
{成分名} 致粉刺 评分 comedogenic
{成分名} 禁用 限用 法规
{成分名} 孕妇 安全 pregnancy
{成分名} 敏感肌 刺激 sensitive skin
site:ewg.org {成分INCI名}
site:cosdna.com {成分名}
```

## 成分类别查询模板

当需要查询某一类成分的安全性时：

```
{类别} 防腐剂 安全 风险
{类别} 防晒剂 孕妇 安全
{类别} 表面活性剂 温和 敏感肌
{类别} 精油 孕妇 禁用
cosmetic ingredient {category} safety assessment
```

## 搜索执行规则

1. **占位符替换：** `{YYYY}` → 当前年份，`{YYYY-MM}` → 当前年月，`{YYYY-MM-DD}` → 当前日期
2. **超时控制：** 每组搜索≤5秒，总计≤30秒
3. **结果筛选：** 优先官方来源（nmpa.gov.cn、nifdc.org.cn、ewg.org），过滤营销内容
4. **网络不可用：** 使用内置知识库，报告末尾标注「未联网校准」警告
5. **并发执行：** 产品搜索和法规校准可并行