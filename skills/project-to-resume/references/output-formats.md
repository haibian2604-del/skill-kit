# 三种输出形态

## 1. 中文简历项目条目

结构：

```
**项目名** | 角色（团队规模） | 起止时间
技术栈：只列真实用到的

- 2–4 条，按重要性排序；每条都要讲到“问题/约束—用了什么—解决了什么”，按自然语序写
项目地址：<远程仓库 URL，仅当已确认公开>
```

三件事是内容要求，不是固定句式：自然语序，句式可变化，开头也可以变化——从做了什么或用的技术开头、从场景或原做法开头、从可验证的结果开头都行；不要所有 bullet 都用“针对……”开头或套同一骨架。三件事一件都不能少。

示例（事实：3 人团队；本人负责前端与部分接口；运营团队在用，人数未统计；原先每周手工 Excel 约半天）：

```
**内部经营数据看板** | 前端开发（3 人团队） | 2025.03 – 2025.06
技术栈：React、TypeScript、ECharts、Node.js、PostgreSQL

- 运营团队原先每周要花约半天手工汇总 Excel 指标；用 React、TypeScript 与 ECharts 实现指标展示、筛选联动和图表下钻，替代了手工汇总，并上线供运营团队日常使用。
- 负责前端页面开发并参与部分 Node.js 接口实现，解决 3 人团队中页面与接口对齐的问题，使看板页面与接口数据打通。
```

两条分别从“原做法/场景”和“做了什么”开头，都答出了问题、用了什么、解决了什么。“使用人数未统计”“起止年月待确认”放在交付的待确认清单里，不写进 bullet 或标题。技术栈只列本人用过的；Redis、Docker 若只是团队使用而本人没碰，注明或移出。

上面的示例没有可确认公开的远程仓库，所以不写项目地址。有公开仓库时，在最后一条 bullet 之后加一行 `项目地址：https://…`，URL 从 `gh repo view --json url,visibility` 原样取（remote 是 SSH 时也用它返回的 https URL），不改写、不补全。私有仓库、无远程或可见性不确定：不写这一行，列入待确认或先问用户。

时间栏只允许用户确认的 `YYYY.MM – YYYY.MM`；只有时长时写成空白占位 `____.____ – ____.____`，把“实际起止年月”列进待确认，不写“约 4 个月/待补/待确认”。

## 2. 英文 resume bullets

XYZ：Accomplished **X** by **Y**, measured by **Z**。Z 没有量化出处时只写 X by Y，并补上可验证的具体改变或结果，不编数字；每条同样要讲清问题/目的、用了什么、解决了什么，但句式要变化，避免每条以 To address… 或同一骨架开头。

- 开头用过去式动词：Built / Implemented / Designed / Migrated / Reduced / Automated / Led（仅当真的领导）；动词后的结构可变化（结果收尾、场景/原做法收尾、动作与结果分句等）。
- 不写 "Responsible for"；不把技术名词当句子。
- 团队成果用 "Contributed to" / "As part of a three-person team"。

同一组事实的英文版：

```
- Built dashboard views with React, TypeScript, and ECharts, including filter interactions and chart drill-down, replacing the operations team's manual weekly Excel summary that took about half a day.
- Delivered the dashboard's frontend pages and contributed to Node.js APIs as part of a three-person team, aligning page and API data so the dashboard could go live for the operations team.
```

远程仓库已确认公开时，在 bullets 之后加一行 `Repository: <URL>`；私有或不确定不写。URL 以 `gh repo view` 返回值为准。

## 3. 面试展开要点

每条 bullet 一张小表，填不满就说明这条 bullet 该删或该降级：

| bullet | 技术难点 | 取舍（备选方案 → 选择理由） | 结果（出处） |
|---|---|---|---|
| 替代手工 Excel | 多筛选联动时的重复渲染/请求竞态（待用户确认） | 前端聚合 vs 后端聚合（待用户确认） | 每周约半天，用户口述 |

补充“追问边界”：哪些是队友做的、哪些没做过、哪些数据没有。面试时主动划边界，比被问穿好。

## 坏 → 好对照

| 坏（基线常见） | 问题 | 好 |
|---|---|---|
| 主导看板从 0 到 1 的前端架构 | 用户只说“负责前端” | 在 3 人团队中负责前端页面开发 |
| 设计本地优先的简报流程：从文档提取片段、调用模型生成简报 | 功能/机制描述，看不出针对什么问题、解决了什么 | 外发简报前需人工逐段核对、来源难回查；用本地优先的提取与生成流程保留原文引用，使外发内容由用户逐段确认、来源可回查 |
| 使用 DeepEval 搭建 Agent 评测，用于对比改动前后 Agent 的表现 | 只写了用了什么和用途，没写针对的问题与解决结果 | Agent 改动后无法判断是否变差；用 DeepEval 在改动前后跑同一组用例，使每次改动都有可对比的评测结果（不写无出处的提升数字） |
| 每条都以“针对……”开头（如“针对 A……针对 B……针对 C……”；英文同理避免每条 To address…） | 三件事仍在，但套了同一开头模板，读起来像填空 | 三件事一件不删，换开头和语序：分别从原做法/场景、做了什么/技术、可验证结果等角度切入 |
| 引入 Redis 缓存与索引，降低数据库压力 | 用户未提，代码中也没有 | 删除；或确认后再写 |
| 按 48 周计算节省 24 人日/年 | 代理自行假设周数并推算 | 替代每周约半天的手工汇总（用户口述） |
| 成为周度经营数据的统一入口 | 无法验证的空话 | 替代了原先每周约半天的手工 Excel 汇总，上线后由运营团队日常使用 |
| 使用 React、TypeScript、ECharts、Redis、Docker | 技术名词罗列 | 用 React + ECharts 实现图表下钻 |
| 核心开发 / Owned three modules | 抬高角色 | 负责商品发布、搜索、聊天三个模块 |
| 使用 Nginx 部署（用户未提） | 编造技术 | 部署在学校服务器（用户口述） |
| 使用人数未统计（写在 bullet 里） | 简历不该带元注释 | 看板上线后由运营团队日常使用；人数放待确认清单 |
| 负责三个模块的前后端实现（范围未确认） | 用宽泛词扩写 | 负责商品发布、搜索、聊天三个模块 |
| 项目地址：https://github.com/…（由 SSH remote 改写，可见性未查） | 改写的 URL 是推断；私有仓库会泄露 | 先查 `gh repo view --json url,visibility`；非 PUBLIC 不写 |
| 先写上仓库地址，末尾提示“若私有请删除” | 读者只看成稿，链接已经在简历里 | 可见性未确认就不进成稿 |
