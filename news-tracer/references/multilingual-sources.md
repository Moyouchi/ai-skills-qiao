# 多语种信息源参考

执行步骤2和步骤2b时，若待验证消息涉及非中文/非英语地区，使用对应语种的搜索模板。以下覆盖全球话者排名前20语言 + 贸易关键语种，总计23种。

## 语言覆盖确认

| 语言 | 总话者(百万) | 全球排名 | 前20？ | 纳入原因 |
|------|:--:|:--:|:--:|------|
| 英语 | 1,528 | 1 | ✅ | 全球通用 |
| 中文(普通话) | 1,184 | 2 | ✅ | 母语 |
| 印地语 | 609 | 3 | ✅ | 印度市场 |
| 西班牙语 | 558 | 4 | ✅ | 拉美/西班牙市场 |
| 阿拉伯语 | 335 | 5 | ✅ | 中东/北非市场 |
| 法语 | 312 | 6 | ✅ | 非洲/欧洲 |
| 孟加拉语 | 284 | 7 | ✅ | 南亚 |
| 葡萄牙语 | 267 | 8 | ✅ | 巴西市场 |
| **俄语** | **253** | **9** | **✅** | **东欧/中亚市场** |
| 印尼语 | 252 | 10 | ✅ | 东南亚市场 |
| 乌尔都语 | 246 | 11 | ✅ | 巴基斯坦 |
| 德语 | 134 | 12 | ✅ | 欧洲市场 |
| 日语 | 126 | 13 | ✅ | 日本市场 |
| 尼日利亚洋泾浜 | 121 | 14 | ✅ | 西非 |
| 埃及阿拉伯语 | 119 | 15 | ✅ | 埃及 |
| 马拉塔语 | 99 | 16 | ✅ | 印度 |
| 越南语 | 97 | 17 | ✅ | 越南制造业 |
| 泰卢固语 | 96 | 18 | ✅ | 印度 |
| 豪萨语 | 94 | 19 | ✅ | 西非 |
| 土耳其语 | 91 | 20 | ✅ | 土耳其/中亚桥梁 |
| 韩语 | 82 | 28 | ➕ 额外 | 韩国半导体/科技 |
| 波斯语 | 83 | 27 | ➕ 额外 | **伊朗市场(B端高频)** |
| 意大利语 | 66 | 31 | ➕ 额外 | 欧洲贸易 |

> 波斯语排第27位，不在前20。但考虑到伊朗是重要贸易伙伴（原油/石化/机械/B端外贸高频场景），额外纳入。同样韩语(28)和意大利语(31)因贸易价值高，也额外纳入。

---

## 多语种搜索模板

### 模板格式

所有语种搜索使用统一格式：`"{关键词(对应语言)} {动作词(对应语言)} OR {近义词(对应语言)}"`

搜索目标为对应语言地区的新闻门户、政府网站、行业协会站点。

---

### 欧洲语言

**西班牙语**（4.85亿母语，西班牙+拉美）
```
"{palabra_clave} noticias OR comunicado oficial"
"{empresa} sanciones OR lista negra site:boe.es"
"{producto} prohibición importación site:gob.mx"
```

**葡萄牙语**（2.52亿母语，巴西+葡萄牙）
```
"{palavra_chave} notícias OR comunicado oficial"
"{empresa} sanções OR proibição site:gov.br"
"{produto} restrição importação site:in.gov.br"
```

**法语**（3.12亿总话者，法/非/加）
```
"{mot_clé} actualités OR communiqué officiel"
"{entreprise} sanctions OR interdiction site:legifrance.gouv.fr"
"{produit} restriction importation site:douane.gouv.fr"
```

**德语**（1.34亿总话者，德/奥/瑞士）
```
"{Stichwort} Nachrichten OR Pressemitteilung"
"{Unternehmen} Sanktionen OR Verbot site:bundesanzeiger.de"
"{Produkt} Einfuhrbeschränkung site:zoll.de"
```

**俄语**（2.53亿总话者，俄/白俄/中亚）——✅ 前20
```
"{ключевое_слово} новости OR официальное заявление"
"{компания} санкции OR запрет site:government.ru"
"{товар} ограничение импорта site:customs.ru"
"{компания} санкционный список site:fsvts.gov.ru"
```

**意大利语**（6,600万总话者）——➕ 贸易额外
```
"{parola_chiave} notizie OR comunicato ufficiale"
"{azienda} sanzioni OR divieto site:gazzettaufficiale.it"
```

---

### 中东/中亚语言

**阿拉伯语**（3.35亿总话者，中东/北非）——✅ 前20
```
"{الكلمة_المفتاحية} أخبار OR بيان رسمي"
"{الشركة} عقوبات OR حظر"
"{المنتج} قيود استيراد site:customs.gov.sa"
"{كيان} قائمة عقوبات site:uaecabinet.ae"
```

**土耳其语**（9,100万总话者）——✅ 前20
```
"{anahtar_kelime} haber OR resmi açıklama"
"{şirket} yaptırım OR yasak site:resmigazete.gov.tr"
"{ürün} ithalat kısıtlaması site:ticaret.gov.tr"
```

**波斯语（法尔西语）**（8,300万总话者，伊朗）——➕ 额外(B端高频)
```
"{کلمه_کلیدی} اخبار OR بیانیه رسمی"
"{شرکت} تحریم OR ممنوعیت"
"{محصول} محدودیت واردات site:irica.gov.ir"
"{نهاد} لیست تحریم site:cbi.ir"
```

---

### 南亚语言

**印地语**（6.09亿总话者，印度）——✅ 前20
```
"{कीवर्ड} समाचार OR आधिकारिक बयान"
"{कंपनी} प्रतिबंध OR रोक site:dgft.gov.in"
"{उत्पाद} आयात प्रतिबंध site:cbic.gov.in"
```

**乌尔都语**（2.46亿总话者，巴基斯坦）——✅ 前20
```
"{کلیدی_لفظ} خبریں OR سرکاری بیان"
"{کمپنی} پابندی OR ممانعت site:fbr.gov.pk"
```

**孟加拉语**（2.84亿总话者，孟加拉+印度西孟加拉）——✅ 前20
```
"{কীওয়ার্ড} সংবাদ OR সরকারি বিবৃতি"
"{কোম্পানি} নিষেধাজ্ঞা OR নিষেধ site:nbr.gov.bd"
```

---

### 东亚语言

**日语**（1.26亿总话者）——✅ 前20
```
"{キーワード} ニュース OR 公式発表"
"{企業} 制裁 OR 禁止 site:mof.go.jp"
"{製品} 輸入規制 site:customs.go.jp"
```

**韩语**（8,200万总话者）——➕ 额外(贸易)
```
"{키워드} 뉴스 OR 공식 발표"
"{기업} 제재 OR 금지 site:korea.kr"
"{제품} 수입 제한 site:customs.go.kr"
```

**越南语**（9,700万总话者）——✅ 前20
```
"{từ_khóa} tin_tức OR thông_cáo"
"{công_ty} trừng_phạt OR cấm site:customs.gov.vn"
```

---

### 东南亚语言

**印尼语**（2.52亿总话者）——✅ 前20
```
"{kata_kunci} berita OR pernyataan_resmi"
"{perusahaan} sanksi OR larangan site:beacukai.go.id"
"{produk} pembatasan_impor site:kemendag.go.id"
```

---

## 小语种搜索优先级

在多语种搜索时，按以下优先级选择语种，避免对单一事件发起过多语种的搜索：

| 优先级 | 触发条件 | 搜索语种 |
|:--:|------|------|
| 1（必须） | 事件明确涉及某国/某地区 | 该国官方语言 + 英语（覆盖国际报道） |
| 2（建议） | 事件涉及地区不确定 | 英语 + 阿拉伯语 + 西班牙语（覆盖最广） |
| 3（补充） | 步骤2常规搜索无结果 | 按事件地域补充对应语种 |

**示例：**
- "伊朗客户说被制裁" → 优先波斯语 + 英语（OFAC/EU sanctions）
- "土耳其限制进口" → 优先土耳其语 + 英语
- "东南亚某国政策变化" → 优先英语 + 印尼语
