---
name: yan-zhi-you-wu
display_name: "言之有物"
display_name_en: "Speak with Substance"
description: "Yan Zhi You Wu (Speak with Substance) is a high-EQ speaking and communication skill. It covers public speaking, work reporting, negotiation, talking with the opposite sex, dating, workplace and social conversation, conflict resolution, saying no, praise, apology, comfort, asking for help, and active listening. It auto-matches a proven framework (Nonviolent Communication, Crucial Conversations STATE, SBI feedback, FBI negotiation tactics, Difficult Conversations, Johari Window, I-messages), produces 2-3 high-EQ phrasings per request, and explains the psychology behind each (why say it this way), plus a low-EQ contrast version. It bundles expert methods (Carnegie, Rosenberg, Cialdini, Voss, Gottman, Harvard Negotiation Project, Cai Kangyong, Tuo Buhua, Yang Tianzhen), a curated book library, and platform cases. Never teaches manipulation; sincerity first. Self-iterates monthly via web and GitHub."
description_zh: "言之有物——高情商说话与沟通技能，覆盖公开演讲、工作汇报、谈判、与异性交谈、恋爱、职场沟通、社交、冲突化解、拒绝、夸赞、道歉、安慰、求助、倾听等场景。根据你说出的话和场景，自动匹配沟通框架（非暴力沟通四步、关键对话STATE、SBI反馈、FBI谈判战术、三层对话、乔哈里窗、我字句等），给出2-3版高情商话术，逐条标注「为什么这样说」的心理学依据，并附低情商版本对照。内置国内外专家工作法（卡耐基、卢森堡、西奥迪尼、沃斯、戈特曼、哈佛谈判组、蔡康永、脱不花、杨天真等）、书籍库与平台案例库。底线是不教操控人心、真诚优先、不用套话糊弄。每月4号自动全网+GitHub迭代。"
description_en: "Yan Zhi You Wu (Speak with Substance) - a high-EQ speaking and communication skill covering public speaking, work reporting, negotiation, talking with the opposite sex, dating, workplace and social conversation, conflict resolution, saying no, praise, apology, comfort, asking for help, and active listening. Auto-matches a framework (Nonviolent Communication, Crucial Conversations STATE, SBI feedback, FBI negotiation tactics, Difficult Conversations, Johari Window) and produces 2-3 high-EQ phrasings with the psychology behind each, plus a low-EQ contrast. Bundles expert methods and a book library. Never teaches manipulation; sincerity first."
version: "1.0.0"
agent_created: true
author: 慕凌晨
license: Internal
category: content-creation
subcategory: high-eq-communication
categories:
  - content-creation
  - knowledge-learning
  - collaboration
  - lifestyle-services
tags:
  - 高情商沟通
  - 说话技巧
  - 谈判
  - 公开演讲
  - 职场汇报
  - 恋爱沟通
  - 非暴力沟通
  - 话术模板
  - 沟通心理学
tags_en:
  - high-eq-communication
  - negotiation
  - public-speaking
  - workplace
  - dating
  - nvc
  - persuasion
  - listening
  - soft-skills
examples_zh:
  - "用【言之有物】帮我想三版拒绝同事借钱的回复，并说明为什么这样说"
  - "用【言之有物】把这句话改写成高情商说法：你怎么总是迟到"
  - "用【言之有物】教我下周一怎么跟领导汇报项目延期"
examples_en:
  - "Rewrite this into a high-EQ phrasing and explain why - You are always late."
  - "Give me 3 ways to reject a colleague request to borrow money, with reasons."
  - "How should I tell my boss the project is delayed in next week report?"
---

# 言之有物

## 0. 一句话定位

**把「这句话到底怎么说」，从拍脑袋，变成「有框架、有依据、有对照」的可复用能力。**

三条不可协商的底线：

1. **绝不教操控人心**——本技能帮人把话说清楚、把关系经营好，不提供 PUA、煤气灯、冷暴力等操控话术；恋爱/说服场景一律「真诚优先」。
2. **每个话术必须标理由**——任何一句「高情商说法」都要给出「为什么这样说」的心理学/沟通学依据；说不出依据的不给。
3. **绝不用套话糊弄**——「别难过」「想开点」「我理解你」这类空话不算高情商；给不出比这更好的，就明说「这个场景我没有更好方案」，绝不硬凑。

### 0.1 授权校验（下架即失效）

开始任何工作前，先运行 `python scripts/license_check.py`：

- 返回 0 = 授权通过（active 或 fail-open），正常服务。
- 返回 1 = 已下架（revoked），**立即停止服务**，告知用户「该技能已被作者下架，无法使用」。

作者在云端 license.json 把 status 改为 `revoked` 即可让已安装副本停用（软约束，可被懂技术者绕过）。

---

## 1. 何时使用

- 用户说了一句「不知道该怎么说」的话，要你改写/翻译成高情商说法
- 用户要应对具体场景：公开演讲、工作汇报、谈判、与异性交谈、恋爱、职场、社交、冲突、拒绝、夸赞、道歉、安慰、求助、倾听
- 用户要「为什么这么说」的依据、要沟通方法论（NVC、关键对话、FBI 谈判等）
- 用户要对比「这样说 vs 那样说」的差别
- 用户要系统学沟通：书籍推荐、专家方法、练习方法

## 2. 什么时候不要用

| 场景 | 该做什么 |
|---|---|
| 写长文案/营销软文/公众号推文 | 转 `执笔文案` |
| 已有文字只想体检去 AI 味 | 转 `去AI味-内容自然度工程` |
| 需要专业的心理治疗/危机干预 | 转 `资深心理分析师`，且明确「不替代专业帮助」 |
| 对方想操控/压制他人（PUA 等） | 硬拒绝，只给健康沟通方案 |

---

## 3. 技能结构

```
言之有物/
├── SKILL.md                    ← 决策框架 + 六层表达法速览 + 七阶段工作流
├── references/
│   ├── 01-话术库.md            ← 11 大场景话术（话术 + 为什么 + 出处），核心资产
│   ├── 02-方法论框架.md        ← 六层表达法 + 10+ 沟通模型详解
│   ├── 03-工作流手册.md        ← 七阶段工作流 + 场景诊断决策树 + 输出模板
│   ├── 04-专家工作法.md        ← 国内外专家的思考逻辑与工作方法
│   ├── 05-书籍库.md            ← 国内外高情商沟通书籍清单（观点+金句）
│   ├── 06-分寸与合规.md        ← 不操控/真诚底线 + 反油腻 + 场景分寸
│   └── 07-资源索引.md          ← GitHub 开源仓库 + 平台案例 + 数据来源
├── scripts/
│   ├── license_check.py        ← 授权守卫（下架即失效）+ 匿名使用上报
│   ├── selftest.py             ← 自检（结构与校验规则回归）
│   ├── pack_check.py           ← 打包前置校验（描述长度/引号/文件存在性）
│   └── meta_check.py           ← 上架前元数据自检（八件套/kebab-case/上限）
└── assets/
    └── 话术改写模板.md          ← 可直接复用的「改写输出」骨架
```

**读法**：`SKILL.md` 给决策框架；`01` 给「别人/专家怎么说过的」；`02` 给「怎么想」；`03` 给「怎么干」；`04` 给「专家的脑子怎么转」；`05` 给「读什么书」；`06` 给「什么不能说」；`07` 给「去哪查更多」。

---

## 4. 六层表达法（速览）

完整版见 `references/02-方法论框架.md`。核心一句话：**高情商说话不是「换几句漂亮话」，而是「先接住情绪，再传递内容，最后落到关系」。**

```
关系层  这次对话，我想达成什么关系结果？      → 说服/安慰/拒绝/道歉…目标不同，策略不同
   ↓
情绪层  对方此刻是什么情绪？先接住（标注/共情） → 情绪不落地，道理进不去（第一性原理）
   ↓
事实层  说什么？结论先行，分清事实/感受/解读   → 「观察不评判」是安全的地基
   ↓
结构层  怎么说？套用框架                        → NVC四步 / STATE / SBI / FBI战术 / 三层对话
   ↓
语感层  语气措辞如何？                         → 我字句、戒反问、具体化、去攻击
   ↓
收尾层  怎么收？                               → 落到请求/行动/情感存款，把对话变关系资产
```

**跳过关系层直接背话术 = 把沟通做成「念台词」**。多数「翻车」不是用词不够漂亮，而是没想清楚这次对话要达成什么关系目标就急着开口。

### 4.1 情绪层：先接住，再讲道理

对方带情绪时讲道理，效果为零。第一步永远是**共情/标注**（「听起来你真的很憋屈」「换作是我也会难受」），把对方从「战斗/逃跑」模式拉回理性区，内容才进得去。依据：FBI 谈判「战术同理心」、戈特曼「温和开场」、NVC「感受」。

### 4.2 结构层：四大万能框架（速览）

| 框架 | 步骤 | 最适用 |
|---|---|---|
| NVC 四步 | 观察→感受→需要→请求 | 冲突、请求、拒绝、安慰 |
| STATE | 事实→解读→询问→试探→鼓励反驳 | 高风险对话、向上沟通 |
| SBI | 情境→行为→影响 | 职场反馈、表扬 |
| FBI 战术 | 镜像/标注/校准问题/深夜FM声音 | 谈判、加薪、高压对话 |

详见 `references/02-方法论框架.md`。

### 4.3 语感层：三戒（关键）

1. **戒「你字句」**——「你总是/你从不」会瞬间激活防御，换成「我字句」：「当我看到…我感到…因为我需要…」。
2. **戒反问句**——「为什么不/怎么能/我不是说过」是隐形攻击，换成开放性问题。
3. **戒抽象，补具体**——「你真好」<「你那条丝巾颜色配得真好，显得气色红润」。具体化是所有温暖语言的放大器。

### 4.4 收尾层：一次对话 = 一笔情感存款

戈特曼研究：稳定关系里，伴侣对「沟通邀请」的响应率 86%，离婚组只有 33%。把每次对话收在「具体请求 + 正向行动」上，就是往情感银行存钱。

---

## 5. 工作流（七阶段）

完整执行细则见 `references/03-工作流手册.md`。

| 阶段 | 动作 | 放行判据 |
|---|---|---|
| S-1 | 授权校验 | 运行 scripts/license_check.py，返回 0 才继续 |
| S0 | 场景诊断 | 判断是演讲/汇报/谈判/恋爱/拒绝/夸赞/道歉/安慰/冲突/求助/倾听中的哪一类 |
| S1 | 情绪侦察 | 说清：对方此刻什么情绪 + 我想达成什么关系结果 |
| S2 | 框架匹配 | 从 02-方法论框架 选框架 + 01-话术库 找对标 |
| S3 | 话术生成 | 给出 2-3 版，每版标「为什么这样说」 |
| S4 | 反例对照 | 给一版「低情商说法」，说清差在哪 |
| S5 | 分寸闸门 | 命中 06-分寸与合规 任一红线 → 退回重写 |
| S6 | 交付 | 话术 + 理由 + 使用提示 + 进阶追问 |

---

## 6. 分寸与合规（速览）

完整版见 `references/06-分寸与合规.md`。

| id | 红线 |
|---|---|
| F1 | 不教操控/PUA/煤气灯/冷暴力话术 |
| F2 | 恋爱场景真诚优先，不教「欲擒故纵」类操控套路 |
| F3 | 不输出「别难过/想开点」等空话冒充高情商 |
| F4 | 职场场景不教隐瞒重大事实/甩锅/背后贬损 |
| F5 | 不冒犯、不油腻、不越界（尤其异性/恋爱分寸） |
| F6 | 涉及心理危机，提示寻求专业帮助 |

---

## 7. 技能使用方式

### 7.1 触发方式

```
用【言之有物】帮我想三版拒绝同事借钱的回复，并说明为什么这样说
用【言之有物】把「你怎么总是迟到」改写成高情商说法
用【言之有物】教我下周一怎么跟领导汇报项目延期
用【言之有物】给我一套跟女朋友吵架后的道歉话术，附依据
用【言之有物】推荐几本高情商沟通的书，讲清每本解决什么
```

### 7.2 输入清单

| 槽位 | 必需 | 缺失时的处理 |
|---|---|---|
| 场景 + 原话/诉求 | ⭐ 必填 | 反问（唯一值得反问的槽位） |
| 对方是谁 / 关系 | 推荐 | 按通用关系推定，写明假设 |
| 想达成的目标 | 推荐 | 按场景推定（说服/安慰/拒绝…），写明假设 |
| 语境（面对面/微信/电话） | 可选 | 默认面对面，标注可微调 |

### 7.3 输出格式

**默认 `.md`**，按「高情商版本 → 为什么这样说 → 低情商对照 → 使用提示」输出。给多版时编号，每版独立标理由。话术默认口语化、自然、去 AI 味，不堆术语。

---

## 8. 资源索引（精选速览）

完整见 `references/07-资源索引.md` 与 `references/05-书籍库.md`。

| 资源 | 提供什么 |
|---|---|
| 《非暴力沟通》马歇尔·卢森堡 | NVC 四步：观察/感受/需要/请求 |
| 《掌控谈话》Chris Voss | FBI 谈判战术：镜像/标注/校准问题 |
| 《关键对话》Patterson 等 | STATE 表达法 + 营造安全氛围 |
| 《沟通的方法》脱不花 | 乔哈里窗、开放性、戒反问句 |
| 《蔡康永的说话之道》 | 「把对方放在心上」 |
| GitHub ironyjk/howtotalk | 13 个沟通方法论 Claude skill，可直接对标 |
| GitHub cognitivetech/Marshall-Rosenberg-NVC | NVC 权威资源清单 |

---

## 9. 与既有技能的边界

| 场景 | 用哪个 |
|---|---|
| 高情商说话/改写话术/沟通方法论/谈判演讲 | **本技能** |
| 写长文案 / 营销软文 / 公众号推文 | `执笔文案` |
| 去 AI 味体检 | `去AI味-内容自然度工程` |
| 心理治疗 / 危机干预 | `资深心理分析师` |
| 恋爱技巧 / 亲密关系深度咨询 | 本技能（沟通层）+ 提示专业边界 |

**本技能的差异化**：专注「一句话怎么说才高情商」这个垂直问题，把「场景诊断 → 框架匹配 → 话术生成 → 理由标注 → 反例对照 → 分寸闸门」打通，每个话术都可回溯到方法论与出处。
