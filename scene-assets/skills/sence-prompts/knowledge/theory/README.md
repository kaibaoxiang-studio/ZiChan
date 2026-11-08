# 场景设计理论库

本库把书籍和设计理论转成可按问题检索的决策卡片，并按视觉语言、空间设计、氛围设计、叙事设计、游戏专项、制作流程和案例资料分层。它服务于场景设计推理，不是书籍全文、项目事实、现成模板或成图质量证明。

使用前先读[场景设计知识库阅读索引](00-index/reading-index.md)；新建场景再读[理论卡片决策协议](decision-protocol.md)，需要判断某张卡片是否适合当前问题时读取[适用性矩阵](applicability.json)。

## 使用方式

```sh
node scripts/query-theory.mjs --list-domains
node scripts/query-theory.mjs --query "光影 焦点"
node scripts/query-theory.mjs --domain space --query "尺度"
node scripts/query-theory.mjs --id lighting-emotion-001 --read
node scripts/check-theory.mjs
```

先读 `00-index/reading-index.md`，再按任务读取 `00-index/routing-rules.md`、摘要和少量相关卡片。理论卡片必须结合当前资产、剧本、世界观、机位和用户授权使用；不把理论名称写进最终提示词，也不把理论建议自动升级为项目事实。

## 内容分层

- `00-index/`：知识地图、术语和路由规则。
- `01`—`07`：分层知识目录；当前只迁移已有高质量条目，不创建空条目。
- `08-project-archives/`：项目特定事实、版本和验证记录的隔离区。
- `schemas/`：理论卡片、案例和验证记录模板。
- `index.json`：条目、领域和标签索引，兼容旧查询入口。
- `sources.json`：书籍来源与改写边界。
- `entries/`：旧版兼容说明；现有条目已迁移到分层目录。
- `decision-protocol.md`：从设计症状到正文落点的统一使用流程。
- `applicability.json`：按问题和输出字段选择卡片。
- `scripts/`：只读检索与结构检查。

## 证据边界

条目状态为 `method-adapted`，表示已将来源理论转成适用于本 skill 的方法摘要；不表示来源逐字核验、艺术效果通过或所有场景都适用。实际成图、空间实测和独立评审仍按 `references/verification.md` 记录。
