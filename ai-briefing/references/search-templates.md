# AI行业情报搜索模板参考

执行步骤2时选择对应模板组合。注意使用通用关键词格式，不使用 `before:` / `after:` 等搜索引擎限定语法。

## 一、核心搜索模板（必执行）

### 模板组A：国内技术新闻

```
# A1：大模型/技术突破
"大模型 发布 OR 更新 OR 突破 {当前年份} {当前月份}"
# A2：AI应用/产品
"AI产品 上线 OR 发布 {当前年份} {当前月份}"
# A3：行业政策/监管
"人工智能 政策 OR 监管 {当前年份} {当前月份}"
```

### 模板组B：国际技术新闻

```
# B1：LLM/Foundation Model
"LLM release OR update OR breakthrough {current month} {current year}"
# B2：AI product/research
"AI product launch OR research {current month} {current year}"
# B3：AI policy/regulation
"AI regulation OR policy {current month} {current year}"
```

### 模板组C：行业与资本（投资者画像时全部执行）

```
# C1：中国AI融资
"AI行业 融资 OR 投资 {当前年份} {当前月份}"
# C2：全球AI投资
"AI startup funding OR investment {current month} {current year}"
# C3：AI上市公司动态
"AI公司 财报 OR 上市 OR 收购 {当前年份}"
```

## 二、细分赛道搜索模板（用户指定关注领域时追加）

| 用户关注领域 | 中文搜索词 | English Keywords |
|------------|----------|-----------------|
| AI编程/代码 | "AI编程 工具 Cursor Copilot 更新" | "AI coding tool Cursor Copilot update" |
| 大模型/LLM | "GPT Claude Gemini 新版本 OR 更新" | "GPT Claude Gemini new release OR update" |
| 多模态 | "多模态 文生图 视频生成 Sora 新发布" | "multimodal text-to-image video generation new release" |
| AI Agent | "AI Agent 智能体 自主代理 新框架" | "AI agent autonomous agent new framework" |
| 开源模型 | "开源模型 Llama Gemma Mistral 新版本" | "open source model Llama Gemma Mistral release" |
| AI安全 | "AI安全 对齐 红队测试 新研究" | "AI safety alignment red teaming new research" |
| 机器人/具身 | "具身智能 人形机器人 新品 OR 融资" | "embodied AI humanoid robot new product OR funding" |
| 搜索/检索 | "AI搜索 RAG 幻觉检测 新工具" | "AI search RAG hallucination detection new tool" |
| 芯片/算力 | "AI芯片 GPU 算力 新品 OR 发布" | "AI chip GPU compute new product OR release" |
| 视频生成 | "AI视频 Sora 可灵 视频生成 更新" | "AI video Sora video generation update" |
| AI硬件/眼镜 | "AI眼镜 AI硬件 智能穿戴 发布" | "AI glasses wearable hardware launch" |

## 三、信源独立性检测搜索（多源验证时使用）

```
# 检测是否为翻译转载
"{事件关键词} 据 报道 OR 援引 OR 根据"
# 检测是否为厂商通稿
"{厂商名} 官方 宣布 OR 发布 OR 推出 {事件关键词}"
# 检测外媒来源
"{事件关键词} TechCrunch OR The Verge OR VentureBeat OR Wired"
```

## 四、搜索执行策略

**搜索层级（三层递进）：**

1. **第一层：一线信源优先** — 直接访问厂商官方Blog/GitHub Release/Twitter/X公告
2. **第二层：媒体搜索** — 使用模板组A/B/C进行中英文搜索
3. **第三层：垂直赛道搜索** — 用户指定关注领域时追加第二节模板

**画像调整搜索权重：**

| 画像 | 搜索权重分配 |
|------|------------|
| 通用 | A组:B组:C组 = 4:4:2 |
| 投资者 | A组:B组:C组 = 2:2:6 |
| 开发者 | A组:B组:C组 = 2:6:2 |
| 产品经理 | A组:B组:C组 = 5:3:2 |

**搜索结束后，执行信源独立性校验**（参考 `references/ai-media-ecosystem.md` 的第四章流程）。
