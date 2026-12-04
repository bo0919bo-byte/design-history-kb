# Chapter 层（v3 主干 L2）

每条一个文件，`node_type: chapter`，文件名 `<chapter_code>-<slug>.md`（如 `ch01-prehistory.md`）。

## 必填字段

```yaml
node_type: chapter
chapter_code: ch01          # 唯一；子节的 section_code 必须以此开头
title: 第1章 史前时代
primary_domain: world-design-history
book_order: 1               # 全书顺序
period: 约260万年前—前2300年
status: active
source_chapter: 第1章 L3–L113
```

## 约定

1. 一章一个文件，不合并、不拆分。`chapter_code` 取自书的章号（`ch01`…`ch37`）。
2. 章节点只声明**范围与问题**，不承载 KU。KU 挂在 Section 与 Topic 上。
3. 解析缺陷（断句、错置段落、人名与英文名不符）写入章文件的「解析质量注记」，不写进卡片，避免污染证据。
4. 现有 v2 的 `dimensions/` 不迁入本目录；迁移方案见 `../hierarchy/index.md`。
