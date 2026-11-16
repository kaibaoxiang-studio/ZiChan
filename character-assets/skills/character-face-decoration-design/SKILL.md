---
name: character-face-decoration-design
description: "面部装饰与妆容设计：稳定、施加与临时状态"
---

# 标记、妆面与临时表面

## 部门定位（v0.3.0）
**所属**：头像部　**阶段**：P4（与 character-face-signature-design 并行）
**上游依赖**：P3 特征聚焦（主锚点确定后，才设计不影响焦点的妆容与标记）
**上游约束**：妆面不得抢夺已锁定主锚点的视觉权重

读[面部装饰方法](../../references/knowledge/character-face-decoration-design/face-decoration.md)。按稳定原生标记、可卸妆面、短时效果分层，逐项给位置、形状／边界、颜色／强度、状态起止；素颜与低覆盖裸妆不能混称。当前任务可明确无妆无标记，不强加故事痕迹。

状态需要妆面时，落实底妆覆盖／光泽、眉填色、眼部范围、颊与唇的颜色边缘及45°连续；不能用“清透妆感”代替结构。婚礼只是评估场合，不自动添妆。状态妆不得更改已批骨相、肤色或五官。按需读[状态需求](../../references/scene-styling-needs.md)及state-makeup／13号快照。

彩绘只在人物世界或当前方向触发时设计，写载体、面积、左右、可卸或稳定性质；新增宗教阵营或经历含义集中提出。交付见[普通文档](../../references/prompt-document.md)。不调用生图。

普通成果直接写本次完整提示词并更新同一文档，默认一个整合方向；局部只改受影响结构，不重设计未改域。不前置typed设计、body_form、方法/知识SHA、逐field成果证明或freeze；实际具体结构仍须完成。解释和弃选不塞词。明确正式或旧typed调用才按[旧专项合同](../../references/specialist-contract.md)封装。

## Packaged references

- [references/knowledge/character-face-decoration-design/face-decoration.md](../../references/knowledge/character-face-decoration-design/face-decoration.md)
- [references/scene-styling-needs.md](../../references/scene-styling-needs.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
