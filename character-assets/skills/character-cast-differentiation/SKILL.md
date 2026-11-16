---
name: character-cast-differentiation
description: "群像差异化总控：比较组、五轴矩阵与回图防撞型复核"
---

# 群像差异与近邻复核

## 部门定位（v0.3.0）
**所属**：横向（不进主流水线）
**触发条件**：同框多角色时，Boss 在正式启动流水线前调用，输出差异化策略，各角色再走各自流水线

读[差异化框架](../../references/differentiation-framework.md)，从真实同框与叙事近邻建立本次比较；普通单人请求没有近邻时说明未做比较，不先要求全员资料。用轮廓、脸、体态、发型块面与衣装色块等当前可见结构找重复组合；五轴是索引，不代替人物理解。

保留世界圈层共性，给具体改动与保留建议，避免全员模板脸或只换色；不能为差异强造疤痕、怪发或极端体型。控制每人主锚点和安静区，普通相貌也完整可画。

区分文本判断和实图证据；需要视觉结论就实际打开图片并排，未见侧背写未验证。复核结果合入同一角色提示词文档，正式工程不自动改已批卡；普通交付见[普通文档](../../references/prompt-document.md)。

普通成果直接写本次完整提示词并更新同一文档，默认一个整合方向；局部只改受影响结构，不重设计未改域。不前置typed设计、body_form、方法/知识SHA、逐field成果证明或freeze；实际具体结构仍须完成。解释和弃选不塞词。明确正式或旧typed调用才按[旧专项合同](../../references/specialist-contract.md)封装。

## Packaged references

- [references/differentiation-framework.md](../../references/differentiation-framework.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
