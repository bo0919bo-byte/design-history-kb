# Section 层（v3 主干 L3）

每条一个文件，`node_type: section`，文件名 `<chapter_code>-<s序号>-<slug>.md`（如 `ch01-s04-earliest-tools.md`）。

## 必填字段

```yaml
node_type: section
section_code: ch01.S04     # 必须以 primary_chapter 开头，审计据此判 section_chapter_mismatch
title: 最早的工具
primary_domain: world-design-history
primary_chapter: ch01
status: active
source_chapter: 第1章 L33–L84
```

## 约定

1. 节的边界取自解析稿的 `## ` 标题行，不按内容重划；一个 `## ` 一节，含 `## ·简介`。
2. 节文件末尾维护 `## KU 材料（显式链接）`，与卡片 frontmatter 的 `primary_section` 双向对应；两者不一致时以卡片为准并回改本节。
3. 与 v2 的 `themes/` 同层同职责：`audit_rule_drift.py` 的 `theme_unit_missing` / `theme_deprecated_unit_type` 检查同时扫描这两个目录。
4. 节的「研究边界」要写清**本节不处理什么**，这是后续拆 Topic 的依据。
