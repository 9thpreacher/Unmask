# Unmask (去伪存真) `v2.1.1`

> **Original Author / 原创作者:** `9thpreacher`  
> **Repository / 官方仓库:** https://github.com/9thpreacher/Unmask  
> **License / 开源协议:** CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike)

**Unmask** is a bilingual (Chinese / English) text anatomy and critical auditing skill built for **OpenClaw** and local/cloud LLM workflows. It strips away rhetorical packaging to extract core facts, evaluate substantive value, and pinpoint structural omissions and logical fallacies.

**Unmask** 是一款专为 **OpenClaw** 及大语言模型工作流设计的中英双语文本解剖技能。核心定位为：**提炼核心内容（脱水事实）+ 解剖结构漏洞与逻辑漏洞**，帮助读者迅速穿透修辞迷雾，做出客观判断。

---

## Core Capabilities / 核心应用场景

1. **Books & Long-Form Non-Fiction (书籍与长文研判)**
   - **核心主张提炼**：用最少的字数还原全书/全文究竟在讲什么、核心论据链条是什么。
   - **结构与逻辑体检**：指出章节拼凑、论据单薄、循环论证或幸存者偏差。
   - **阅读价值评估**：基于信息密度与论证严谨度，直接给出**是否值得精读、略读或跳过**的客观判据。

2. **News & Media Reports (新闻与舆论报道穿透)**
   - **剥离情绪与立场滤镜**：将渲染性形容词还原为时间、主体、动作、数据等裸事实。
   - **识别叙事重心与真实诉求**：通过信源选择、版面权重与省略项，判断报道真正想推动的议题或隐藏的利益关联。

3. **Official Documents, Speeches & Corporate Memos (公文、演讲稿与商业声明解剖)**
   - **主语与责任定位**：揪出“无主被动句”“自然化包装”和“名物化转译”，还原到底是谁在推进什么动作。
   - **留白与权责核查**：暴露缺失的预算数字、执行主体、考核标准与兑现时间表。

---

## Output Protocol / 标准四段式输出协议

Every audit strictly follows a deterministic four-stage pipeline without psychological guesswork or emotional filler:

1. **一、 核心提炼 (Core Dehydrated Facts)** — Core facts, triggers, substantive rule changes, missing metrics, and objective reading value judgment for books.
2. **二、 作者意图反推 (Functional Author Intent)** — Speech acts, presupposition triggers (negation test), deontic obligation-permission asymmetry, and game-theoretic screening.
3. **三、 结构拆解 (Structural Anatomy)** — Syntactic positioning shifts, agent deletion, nominalization, information-entropy padding, and negative space.
4. **四、 逻辑拆解 (Logical Audit)** — Exact SVO sentence quotes, reasoning breakpoints, concept shifting, and one-line verdicts.

---

## Evolution & New Capabilities / 能力演进与新增介绍 (v2.1.1)

- **大白话输出与零乱码铁律 (Plain-Language Output Rule, v2.1.1)**：内核依托前沿科学逻辑推演，但所有小标题与结论必须先用直白通俗的日常汉语说透（如“干活的人藏起来了”“没给及格线和截止日期”），学术术语仅作括号标注，彻底消除阅读门槛。

- **语用预设反推 (Pragmatic Presupposition & Speech Acts)**：通过否定测试锁定未证前提，区分表面断言与实际指令/免责，彻底消除“画饼”“制造焦虑”等主观心理猜测。
- **道义逻辑权责分析 (Deontic Logic Obligation-Permission Audit)**：精确识别文本中谁增加了刚性义务 $O(p)$、谁保留了单方面自由裁量权 $P(p)$，还原博弈筛选机制。
- **书籍阅读价值判读 (Book Rigor & Reading Value)**：针对非虚构书籍与长文，强制输出核心论点骨架（≤3条）、论据硬度评级及“值得精读 / 建议略读 / 可以跳过”的客观依据。
- **新闻与公文诉求还原 (News & Policy Claim Extraction)**：结合信息熵冗余度与负空间审计，剥离立场滤镜与名物化包装，定位缺失的分母、预算与执行主体。

---

## Attribution & Anti-Plagiarism Notice / 版权声明

This methodology, prompt architecture, and workflow were originally created and published by **`9thpreacher`**. Any redistribution, derivative skill packaging, or commercial training use must retain explicit attribution to `9thpreacher` and link back to `https://github.com/9thpreacher/Unmask` under **CC BY-NC-SA 4.0**.
