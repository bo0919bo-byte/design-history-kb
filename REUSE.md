# 通用知识蒸馏系统 — 派生、调试与配置说明

本系统由 `F:\知识元分析\copys\knowledge-distillation-workflow\`（源项目 *Infographic Knowledge Distillation* v5.3.0）派生，是一套**领域可替换的通用骨架**。架构、18 个 Skill、41 个脚本、39 个测试、治理规则与双客户端适配全部保留；源领域的实例配置已清除或替换为占位。

## 一、当前状态

| 项 | 状态 |
|---|---|
| 领域配置 | 空。`01-domain/` 只保留通用规则与占位（`<your-domain>` / `needs_configuration`）。 |
| 知识元类型 | **保留源项目的 8 类**（person/institution/place/work/publication/term/procedure/event）。后续要增减时，须同步目录、脚本与测试。 |
| 知识数据 | 空。`02-sources/`、`03-processing/`、`04-knowledge/units/`、`04-knowledge/structure/` 均无源项目语料。 |
| 展示页 | `05-outputs/knowledge-graph*.html` 已改为通用占位总览，保留图谱渲染区与本地 D3；4 张源项目封面图已删除。 |
| 导出清单 | `workflow-copy-manifest.json` 现仅作为 `portable/run_tests.py` 的文件清单；`source_file_count` 已从 187 调整为 183。其 sha256/bytes 为**派生前基线**，与当前已编辑文件不再一致（属预期）。 |

## 二、本次调试做了什么

### 1. Python 环境
本机 `python` / `python3` 是 Windows 商店占位 stub（exit 49，静默失败）。真解释器：

```
C:\Users\Administrator\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe
```

已在项目内建立 `.venv`（Python 3.12.14），安装 `PyYAML 6.0.3`、`pytest 9.2.0`。

### 2. 双客户端 Hook
两个客户端的 Hook 都只调用 `scripts/agent_guard.py`，不改守卫逻辑：

- `.claude/settings.json`：
  ```json
  "command": "\"${CLAUDE_PROJECT_DIR}/.venv/Scripts/python.exe\" \"${CLAUDE_PROJECT_DIR}/scripts/agent_guard.py\""
  ```
- `.codex/hooks.json`：
  ```json
  "command": ".venv/Scripts/python.exe scripts/agent_guard.py"
  ```

Codex 的相对路径假设 **Hook 以项目根为 cwd** 运行。若你的 Codex 不是这样运行 Hook，请改成绝对路径（例如 `"F:/知识元分析/My-Agent/.venv/Scripts/python.exe" "F:/知识元分析/My-Agent/scripts/agent_guard.py"`），并把该文件视为本机专属配置。

### 3. Claude Code Skill 发现
`.claude/skills/` 的 18 个文本占位已改为**目录符号链接**，指向 `.agents/skills/` 下对应 Skill 目录。

- 为什么用 symlink 而不用 junction：`scripts/skill_registry.py` 的 `external_skill_files()` 用 `os.walk` 全仓扫描；Windows 的 junction 会被跟进，导致 `.claude/skills/*/SKILL.md` 被误判为“第二套 Skill 根”。目录 symlink 不会被 `os.walk(followlinks=False)` 跟进，且 `audit_repo.py` 的 `alias.is_symlink()` 分支能正确解析。
- 该方案需要 Windows 开发者模式或管理员权限（本机已验证可用）。

### 4. 去领域化
- `README.md`、`AGENTS.md`、`pyproject.toml`：项目名 `knowledge-distillation-system`、版本 `0.1.0`、通用描述。
- `01-domain/{index,domain-registry,dimension-registry,taxonomy-registry,workflow-overrides}.md`：A–E 维度与信息可视化史配置替换为 TBD 模板。
- 6 个引用领域示例的 Skill 文档：改为通用占位。
- `05-outputs/knowledge-graph*.html`：品牌文案、三书、进度与历史归档替换为通用占位。
- `workflow-copy-manifest.json`：移除 4 张封面图条目，`source_file_count` 187 → 183。

### 5. 修正的两个文档缺陷
- `.agents/skills/01-intake/ingest/references/taxonomy.md` 的「类型总览」：原写作「Structure Nodes（5 类）」且把 Cluster 算作节点、Topic 标为 L3、Theme 标为“跨材料涌现主题”；已按 v4.0 注册表改为 **4 类节点 + Theme L3 / Topic L4**，并注明 Cluster 不是 structure node。
- `.agents/skills/01-intake/ingest/references/distillation-system-contract.md`：删去写死的「A-E 五维度、33 个稳定 Theme」，改为「已定义的 Level 2 维度、Level 3 Theme 代码」。

### 6. Windows 路径修复
`portable/run_tests.py` 第 42 行改为 `Path(temp).resolve()`：Windows 临时目录使用 8.3 短名（`ADMINI~1`），否则 `is_relative_to` 会误判为“Manifest path escapes package”。

## 三、验证

在项目根执行：

```
.venv\Scripts\python.exe -X utf8 -B scripts/skill_registry.py
.venv\Scripts\python.exe -X utf8 -B portable/run_tests.py
.venv\Scripts\python.exe -X utf8 -B scripts/audit_repo.py --summary
```

预期：
- `skill_registry.py`：`OK: 18 个 Skill（18 leaf, 0 router）`
- `portable/run_tests.py`：`250 passed`
- `audit_repo.py --summary`：空骨架跑通，`adapter_issues: []`、`legacy_references: 0`

离线验证 Hook 契约（向 stdin 灌事件 JSON）：

```
echo {"tool_name":"Bash","tool_input":{"command":"rm -rf build"}} | .venv\Scripts\python.exe scripts\agent_guard.py
# 返回 permissionDecision=deny；只读命令应无输出（放行）
```

## 四、首次配置步骤

1. **填写领域**：按 `01-domain/index.md` 填写领域名与研究对象。
2. **定义层级**：在 `01-domain/domain-registry.md` 登记 Domain；在 `01-domain/dimension-registry.md` 定义 Level 2 维度；随后在 `04-knowledge/structure/{domains,dimensions,themes,topics}/` 建立结构节点。
3. **确认类型**：`01-domain/taxonomy-registry.md` 默认 8 类 KU 与 4 类 structure node。若要增删类型，须同步脚本与测试（部分脚本硬编码 8 类目录名与字段）。
4. **摄入来源**：按 `ingest` 使用 `compact-v4`，由 Agent 完成语义阅读与类型判断，脚本负责校验、索引与受控写回。

## 五、已知残留（不影响骨架运行）

为保持 250 项测试全绿，本次未改动脚本逻辑中的少量源项目身份字符串：

- `scripts/audit_rule_drift.py` 的 `EXPECTED_ORIGIN_URL` 仍为源仓库 URL；初始化自己的 git 远端后，请同步该常量与 `tests/test_audit_rule_drift.py` 中的 mock 值。
- `scripts/verify_collect_{lcnaf,openalex,openlibrary}.py` 的 `User-Agent` 仍带源项目名与 URL，可按需替换。
- `scripts/audit_unverified_queue.py` 的展示标签（`Brinton 1914` / `Rendgen 2019` / `Lima`）仅为显示映射，可按新项目来源改写。
- `.agents/skills/01-intake/ingest/references/taxonomy.md` 中的命名示例（`charles-joseph-minard.md`、`choropleth-map.md` 等）仍为源领域示例，仅用于说明命名规则。
- `.agents/settings.json` 的权限名单使用 `python scripts/...` 形式，不匹配 `.venv` 解释器；核心硬阻断已由 `agent_guard.py` 兜底。若要原生权限名单也精确命中，可统一替换为 `.venv/Scripts/python.exe`。

## 六、两个必须知道的边界

1. **Hook 已安装 ≠ 客户端已信任 Hook**：离线只能验证配置与 `agent_guard.py` 的 JSON 契约。首次在 Claude Code / Codex 打开本项目时，须确认客户端已识别并信任项目 Hook；未确认前，不得声称硬门禁已生效。
2. **Git 未初始化**：源系统采用 `main` 单主线治理。本项目当前不是 Git 仓库；需要时再执行 `git init` 并首次提交，且须由你明确授权。

## 七、迁移到具体领域

替换 `01-domain/` 与 `04-knowledge/structure/` 内容即可；脚本与测试本身领域无关（8 类 KU 为通用默认，测试中的 `B.2`/`C.6` 仅为样例代码）。源项目的既有数量、健康分数与验收状态不得移植为本项目证据。
