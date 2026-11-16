---
name: character-feature-focus
description: "特征聚焦：主锚点、安静区与自然不对称"
---

# 特征主次与辨识

## 部门定位与负责人职责（v0.3.0）
**所属**：头像部　**阶段**：P3（整合步，兼任头像部负责人）
**上游依赖**：P1 五官 + P2 发型/皮肤 均完成后
**负责人职责**：
1. 判断主锚点（眼/发型/骨相等）与安静区
2. 检查 P1-P2 结果是否有互抢焦点，给出取舍建议
3. 完成本岗特征聚焦设计后，整合 P1-P4 全部结果，输出头像交接卡
4. 写 avatar 和 expression 阶段提示词片段

**交接卡格式**见 [组织流水线](../../references/org-pipeline.md)。
**不做**：派发子代理给 P1-P2，直接整合已返回的结果

读[聚焦方法](../../references/knowledge/character-feature-focus/feature-focus.md)。从人物处境与观众读取提出辨识命题，比较近邻，在已有形状、比例、发流、衣装或动作中选择主锚点与安静区。其余部分仍具体设计，不能以次要为由删已选入画结构。

注明当前画幅及正侧背可见性，指出同质化和互抢焦点的地方，给保留、退为次要、改哪里的一套推荐。自然不对称是可选方法，不自动加痣、伤痕或极端比例；未实际看图不报剪影／遮挡测试通过。需要群像时再读[差异化框架](../../references/differentiation-framework.md)，交付按[普通文档](../../references/prompt-document.md)。不调用生图。

普通成果直接写本次完整提示词并更新同一文档，默认一个整合方向；局部只改受影响结构，不重设计未改域。不前置typed设计、body_form、方法/知识SHA、逐field成果证明或freeze；实际具体结构仍须完成。解释和弃选不塞词。明确正式或旧typed调用才按[旧专项合同](../../references/specialist-contract.md)封装。

## Packaged references

- [references/org-pipeline.md](../../references/org-pipeline.md)
- [references/knowledge/character-feature-focus/feature-focus.md](../../references/knowledge/character-feature-focus/feature-focus.md)
- [references/differentiation-framework.md](../../references/differentiation-framework.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
