# 行业与信息源映射表

执行步骤2时，若能从待验证消息中解析出明确的行业，除普适性搜索模板外，从下表中查找对应的专业信息源进行定向搜索。

## 使用方式

1. 从步骤1提取的关键声明中识别涉及行业
2. 在下表中匹配行业 → 获取对应信息源列表
3. 在常规搜索模板之外，针对每个匹配的信息源发起定向搜索（格式：`"{关键词} site:{信息源域名}"`）

---

## 行业信息源映射

### 国际贸易 / 外贸

| 类型 | 信息源 | 域名 | 用途 |
|------|------|------|------|
| 海关政策 | 中国海关总署 | `customs.gov.cn` | 进出口政策、禁令、税率调整 |
| 贸易救济 | 中国商务部贸易救济局 | `trb.mofcom.gov.cn` | 反倾销/反补贴公告 |
| 国际关税 | 欧盟TARIC | `ec.europa.eu/taxation_customs` | 欧盟关税与贸易限制 |
| 制裁名单 | 美国OFAC | `sanctionssearch.ofac.treas.gov` | 实体/个人制裁查询 |
| 制裁名单 | 欧盟制裁地图 | `sanctionsmap.eu` | 欧盟制裁实体查询 |
| WTO通报 | WTO官方 | `docs.wto.org` | 贸易技术壁垒(TBT)/卫生检疫(SPS)通报 |
| 原产地规则 | 各地自贸协定文本 | `fta.mofcom.gov.cn` | FTA原产地规则 |

**搜索示例：**
```
制裁核查："{company_name} sanctions site:sanctionssearch.ofac.treas.gov"
出口禁令："{产品} 禁止出口 公告 site:customs.gov.cn"
反倾销："{产品} 反倾销 立案 site:trb.mofcom.gov.cn"
```

### 政策法规

| 类型 | 信息源 | 域名 | 用途 |
|------|------|------|------|
| 中国法律 | 国家法律法规数据库 | `flk.npc.gov.cn` | 法律/行政法规原文 |
| 中国法律 | 北大法宝 | `pkulaw.com/law` | 法律法规+司法解释 |
| 中国判决 | 中国裁判文书网 | `wenshu.court.gov.cn` | 判决书原文 |
| 中国政策 | 中国政府网 | `gov.cn` | 国务院/部委政策文件 |
| 欧盟法律 | EUR-Lex | `eur-lex.europa.eu` | 欧盟法规/指令原文 |
| 美国法律 | Federal Register | `federalregister.gov` | 联邦法规/总统行政令 |
| 英国法律 | legislation.gov.uk | `legislation.gov.uk` | 英国成文法原文 |
| 国际条约 | UN Treaty Collection | `treaties.un.org` | 国际条约文本 |

**搜索示例：**
```
法规原文："{法规名称} site:flk.npc.gov.cn"
欧盟指令："{directive_name} site:eur-lex.europa.eu"
判决书："{案由} {当事人} site:wenshu.court.gov.cn"
```

### 金融投资

| 类型 | 信息源 | 域名 | 用途 |
|------|------|------|------|
| 上市公司公告 | 巨潮资讯网 | `cninfo.com.cn` | A股公告/年报原文 |
| 财报 | 美国SEC EDGAR | `sec.gov/edgar` | 美股公司财报/重大事项 |
| 央行政策 | 中国人民银行 | `pbc.gov.cn` | 货币政策/利率调整 |
| 央行政策 | 美联储 | `federalreserve.gov` | 联邦基金利率/FOMC声明 |
| 监管处罚 | 中国证监会 | `csrc.gov.cn` | 行政处罚/市场禁入 |
| 评级报告 | 中诚信/联合资信等 | — | 信用评级报告 |

**搜索示例：**
```
A股公告："{公司} 公告 年报 site:cninfo.com.cn"
SEC文件："{company} 10-K OR 8-K site:sec.gov"
证监会处罚："{公司} 行政处罚 site:csrc.gov.cn"
```

### 医疗健康

| 类型 | 信息源 | 域名 | 用途 |
|------|------|------|------|
| 药品审批 | 国家药监局(NMPA) | `nmpa.gov.cn` | 药品/器械注册审批 |
| 药品审批 | 美国FDA | `fda.gov` | 药品审批/安全警告 |
| 药品审批 | 欧洲EMA | `ema.europa.eu` | 欧盟药品评估 |
| 公共卫生 | WHO | `who.int` | 疫情通报/健康指南 |
| 公共卫生 | 中国疾控中心 | `chinacdc.cn` | 传染病/公共卫生事件 |
| 致癌物 | IARC(国际癌症研究机构) | `iarc.who.int` | 致癌物分类清单 |
| 临床试验 | ClinicalTrials.gov | `clinicaltrials.gov` | 临床试验注册信息 |

**搜索示例：**
```
药品审批："{药名} 注册 site:nmpa.gov.cn"
FDA警告："{drug} warning OR recall site:fda.gov"
致癌物："{物质} IARC classification site:iarc.who.int"
```

### 科技/AI

| 类型 | 信息源 | 域名 | 用途 |
|------|------|------|------|
| 公司公告 | 各公司投资者关系页 | — | 重大事项/财报原文 |
| 专利申请 | 中国国家知识产权局 | `cnipa.gov.cn` | 专利公告 |
| 专利申请 | 美国USPTO | `uspto.gov` | 美国专利 |
| 技术标准 | 国际电信联盟(ITU) | `itu.int` | 通信技术标准 |
| 技术标准 | IEEE | `ieee.org` | 工程技术标准 |
| 芯片出口管制 | 美国BIS | `bis.doc.gov` | 出口管制实体清单 |

### 知识产权

| 类型 | 信息源 | 域名 | 用途 |
|------|------|------|------|
| 商标查询 | 中国商标网 | `sbj.cnipa.gov.cn` | 商标注册/争议 |
| 版权登记 | 中国版权保护中心 | `ccopyright.com.cn` | 著作权登记 |
| 国际商标 | WIPO Madrid | `wipo.int/madrid` | 国际商标注册 |

### 能源/环保

| 类型 | 信息源 | 域名 | 用途 |
|------|------|------|------|
| 能源政策 | 国家能源局 | `nea.gov.cn` | 能源规划/项目审批 |
| 环保政策 | 生态环境部 | `mee.gov.cn` | 环保法规/环评公告 |
| 碳交易 | 全国碳市场 | `cneeex.com` | 碳排放配额/交易数据 |
| 国际能源 | IEA | `iea.org` | 全球能源数据/展望 |

---

## 行业识别关键词

在步骤1提取声明后，通过以下关键词快速匹配行业：

| 行业 | 识别关键词 |
|------|------|
| 国际贸易 | 关税/反倾销/制裁/禁运/进出口/原产地/HS编码/黑名单 |
| 政策法规 | 出台/施行/修订/废止/司法解释/判决/裁定/行政法规 |
| 金融投资 | 上市/退市/停牌/分红/回购/利率/降息/涨停/跌停 |
| 医疗健康 | 药品/疫苗/致癌/集采/审批/临床/召回/疫情 |
| 科技/AI | 芯片/模型/API/开源/闭源/参数/GPU/算力 |
| 知识产权 | 专利/商标/版权/侵权/许可 |
| 能源/环保 | 光伏/风电/储能/碳达峰/碳中和/环评 |
