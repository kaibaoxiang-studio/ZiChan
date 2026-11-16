---
name: character-costume-material-design
description: "服饰材质设计：重量、光泽、垂坠与磨损"
---

# 材质分区与物理表现

## 部门定位（v0.3.0）
**所属**：服饰部　**阶段**：C2（与 character-costume-color-design 串行，材质先于固有色）
**上游依赖**：C1 服饰元素决策（需要知道是哪些服饰才能分配材质）
**产出**：每件服饰的材质描述（厚薄/垂坠/反射/织面），此时不写固有色

读[材质方法](../../references/knowledge/character-costume-material-design/costume-material.md)，把材料选择落到各衣层／部件的厚薄、重量、织面、透度、反射、垂坠和动作表现，解释连接和边缘如何受力。磨损遵循真实接触与维护，不以阶层加统一污纹。

保持已选轮廓和配色，材料差别不能只靠“高级质感”；重点件说明材质分区与纹样载体，平面印花不冒充浮雕饰件。按[普通文档](../../references/prompt-document.md)交具体结果；质感伪影出现时才读对应纹理规则。不调用生图。

承接[服饰设计师的整体主张与局部创新边界](../../references/costume-designer.md)。可探索支撑与垂坠、厚薄、光哑及工艺表面的对照，不止证明物理可用；不能借换材质把克制主张变成全身昂贵/闪亮材料。

普通成果直接写本次完整提示词并更新同一文档，默认一个整合方向；局部只改受影响结构，不重设计未改域。不前置typed设计、body_form、方法/知识SHA、逐field成果证明或freeze；实际具体结构仍须完成。解释和弃选不塞词。明确正式或旧typed调用才按[旧专项合同](../../references/specialist-contract.md)封装。

## Packaged references

- [references/knowledge/character-costume-material-design/costume-material.md](../../references/knowledge/character-costume-material-design/costume-material.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/costume-designer.md](../../references/costume-designer.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
