---
name: project-to-resume
description: Use when the user provides a project repository, README, design document, commit history, portfolio link, or a personal account of a project and wants it turned into resume/CV material — Chinese project experience entries, English resume bullets, or portfolio descriptions (简历, 项目经历, 简历 bullet, 作品集). Also use when asked to make a project sound stronger without inventing facts.
---

# Project to Resume

## 核心原则

简历里的每一句，都必须能追溯到项目文件或用户确认。做不到的进“待确认清单”，不进简历。

## 流程

### 1. 先盘点，再提问

读 README、依赖、目录、`git log`/`git shortlog -sn`、issue/PR（有 `gh` 时）、部署链接。再看远程仓库：`git remote -v` 取地址，`gh repo view --json url,visibility` 取可见性。事实台账标注来源：文件/commit = 已验证，口述 = 已确认，其余 = 待确认。

只问会改变写法的事实：git 里哪个作者是你、个人负责哪部分、团队规模与角色、起止时间、上线与使用情况、可量化结果。一次问完；缺答案用中性表述，不替用户补。问题库见 [references/intake.md](references/intake.md)。

### 2. 划清贡献归属

- 个人写“我”，团队写“团队/项目”，不合并。
- “参与”不写“主导”，“负责某模块”不写“负责人/Owned”。
- 边界不清用最窄表述（“负责三个模块”），不扩写成“前后端实现/参与架构”。
- 确认不了就列为待确认，或用中性表述。

### 3. 数字纪律

- 指标只来自项目文件或用户确认；不推算、不换周数、不凑利好数字。
- 没有量化结果就写“做了什么 + 怎么做 + 解决什么”，不写结果。
- 没有数字不扣分；编数字会在面试和背调中爆炸。

### 4. 三种输出

1. **中文条目**：项目名 / 角色 / 时间 / 技术栈 + 2–4 条 bullet。
2. **英文 bullets**：动词开头，XYZ；Z 无出处就只写 X by Y。
3. **面试展开**：每条 bullet 配“难点 / 取舍 / 结果”；填不满两层就删 bullet。

技术栈只列本人用过的，且要出现在“用 X 做了什么”里。

项目地址只写**可见性确认为公开**的远程仓库：中文条目在最后一条 bullet 之后加 `项目地址：<URL>`，英文加 `Repository: <URL>`；URL 以 `gh repo view` 的 `url` 为准，不改写 SSH 地址、不补全、不猜。私有仓库、无远程、查询失败或可见性不确定：不写进简历，列入待确认或先问用户；绝不编造 URL，也不把内部仓库链接放进公开简历。模板见 [references/output-formats.md](references/output-formats.md)。

### 5. 交付前审计

数字有出处吗？每个“我”都是本人做的吗？动词开头、能追问两层吗？bullet 里有没有“待确认/未统计”这类元注释？

**未确认内容不能先写进 bullet、再在末尾免责。** 它属于待确认清单；缺的时间、人数、范围也放清单，别让用户带着问号投出去。

时间字段只允许用户确认的 `YYYY.MM – YYYY.MM`；否则留空白占位 `____.____ – ____.____` 并列入待确认。标题和条目里禁止出现“约 X 个月”“待补”“待确认”等字样。完整审计表见 [references/audit.md](references/audit.md)。

## 硬规则

- 不编造数字、用户、客户、技术、实现细节或上线状态。
- 项目地址只用验证过且可见性为公开的远程仓库 URL；私有或不确定的不进简历。
- 不把团队成果写成个人，不抬高角色；技术栈只列本人用过的。
- 没有量化结果就不写结果；不确定的事实不进 bullet。
- 每条 bullet 都要经得起“这是你做的吗？怎么做的？结果呢？”三连问。

## 常见借口

| 借口 | 现实 |
|---|---|
| “缺信息，我按常理补” | 补出来的就是编造。问，或写中性表述。 |
| “末尾加一句请按实际替换就行” | 读者只看 bullet。未确认内容不进 bullet。 |
| “团队项目，写成我主导更有竞争力” | 面试一问就穿帮。写清个人贡献反而可信。 |
| “项目用了 Redis/Docker，就写进我的技术栈” | 项目用过不等于你用过；只列本人讲得出的。 |
| “先写宽泛范围，细节放待确认清单” | 宽泛动词掩盖不了未确认边界；用最窄表述。 |
| “先放上仓库链接，私有的话用户自己会删” | 用户会直接投出去，链接已经在成稿里。可见性没确认就不写。 |

完整借口表见 [references/audit.md](references/audit.md)。

## Red Flags — 出现就停

- 正在写用户没说过、文件里也没有的数字或技术。
- 把“参与/负责一部分”写成“主导/负责人/Owned”。
- bullet 是技术名词串，没有动词和目的。
- bullet 或标题里出现“待确认/未统计/约 X 个月/待补”。
- 时间栏不是 `YYYY.MM – YYYY.MM` 或空白占位 `____.____ – ____.____`。
- 用“前后端实现/参与架构”盖住没确认的个人范围。
- 技术栈里有本人没碰过的团队技术。
- 末尾出现“请按实际替换/如与实际不符请修改”。
- 面试要点是“一般怎么做”，不是“你当时怎么做”。
- 时间、职级、上线状态是推断出来的。
- 项目地址是推断或改写出来的 URL，或私有仓库未经确认就写进公开简历。
- 用“可访问 GitHub 仓库”这类空话代替真实地址。
