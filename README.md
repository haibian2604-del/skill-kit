# skill-kit

可复用 skills 的制作、整理与沉淀。

## 结构

- `skills/<name>/SKILL.md` — 每个 skill 一个目录

## CI

Pull request 和 push 到 `main` 时会运行 `.github/workflows/validate-skills.yml`，用 `.github/scripts/validate_skills.py` 逐个校验 `skills/*/SKILL.md`：

- frontmatter 以 `---` 开头并闭合；
- `name` 只含小写字母、数字、连字符，且与目录名一致；
- `description` 非空且不超过 1024 字符（超过 500 字符只 warning）；
- 正文非空并含一级标题；
- Markdown 相对链接指向的文件存在。

本地运行：`python3 .github/scripts/validate_skills.py`。脚本只用 Python 标准库。

## 状态

- `project-to-resume` — 把一个项目（repo / README / 文档 / 口述）提取成中文项目条目、英文 resume bullets 和面试展开要点；所有数字与归属可追溯，不编造。
