---
name: character-face-signature-design
description: "面部记忆点与锁骨以上饰品设计"
---

# 头耳颈识别与穿戴

## 部门定位（v0.3.0）
**所属**：头像部　**阶段**：P4（与 character-face-decoration-design 并行）
**上游依赖**：P3 特征聚焦 + P2 发型（需要知道发型遮挡关系，才设计头耳颈饰品）
**范围边界**：锁骨以上的头/耳/颈饰品；锁骨以下归服饰部 C3

读[头耳颈方法](../../references/knowledge/character-face-signature-design/avatar-head-ear-neck-16.md)。先看脸发是否已承担辨识，再按世界、功能、个人选择与资源判断是否需要头戴、发饰、耳饰、面部穿戴或颈饰；全部留空也是完整设计，不设件数／部位候选配额。

采用物逐件给人物左右、形状尺度、固定／开合、重量运动、与发耳领口遮挡、正侧背可见及佩戴起止。头发本体归发型，彩绘归面部装饰，锁骨以下归服饰饰品；跨区物件指定一个主责。新家世、宗教／组织含义须作为重大创作选择提出，不从材质推定。

仪式只核禁令准确范围与旧物摘除时点，不能从禁大件扩大到全禁，也不能反向强加小件。重点接口按[部件方法](../../references/costume-component-design.md)深化；其他知识按部位加载。交付见[普通文档](../../references/prompt-document.md)。不调用生图。

普通成果直接写本次完整提示词并更新同一文档，默认一个整合方向；局部只改受影响结构，不重设计未改域。不前置typed设计、body_form、方法/知识SHA、逐field成果证明或freeze；实际具体结构仍须完成。解释和弃选不塞词。明确正式或旧typed调用才按[旧专项合同](../../references/specialist-contract.md)封装。

## Packaged references

- [references/knowledge/character-face-signature-design/avatar-head-ear-neck-16.md](../../references/knowledge/character-face-signature-design/avatar-head-ear-neck-16.md)
- [references/costume-component-design.md](../../references/costume-component-design.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
