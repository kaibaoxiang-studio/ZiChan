---
name: character-costume-accessory-design
description: "服饰附加物设计：肩胸背、臂手腕腰腿的装饰与挂载"
---

# 衣身与四肢穿戴物

## 部门定位（v0.3.0）
**所属**：服饰部　**阶段**：C3（最后一步）
**上游依赖**：C1 服饰元素决策 + C2 材质色彩方案
**范围边界**：锁骨以下的穿戴物与道具接口；锁骨以上归头像部 P4
**产出**：腰带、腕饰、背包、腿饰、小道具、挂件等，或明确不添加

读[饰品方法](../../references/knowledge/character-costume-accessory-design/costume-accessory.md)，主衣确定后判断肩胸背、臂手腕腰腿的独立穿戴／挂载。无物件可为完整决定，不因仪式、词表或专项存在而加饰。

采用件给形状尺度、人物左右、挂点、承重／晃动、固定拆装、邻衣遮挡、视角和状态起止；道具本体与服饰接口共用真实道具ID。耳颈归头耳颈专项，缝省和衣片归剪裁；跨区唯一主责。戒指依仪式时点，旧物摘除只约束那件旧物，禁大型珠宝不自动全禁。

重点扣件按[部件方法](../../references/costume-component-design.md)写部件与连接，不能悬浮；知识快照只按当前部位加载。按[普通文档](../../references/prompt-document.md)交成果，不调用生图。

承接[服饰设计师的整体主张与局部创新边界](../../references/costume-designer.md)。可用扣件、佩戴方式、局部形态或装饰节奏服务审美，不强迫每件附会身份故事；也可不新增物件，不为额度加配饰。

普通成果直接写本次完整提示词并更新同一文档，默认一个整合方向；局部只改受影响结构，不重设计未改域。不前置typed设计、body_form、方法/知识SHA、逐field成果证明或freeze；实际具体结构仍须完成。解释和弃选不塞词。明确正式或旧typed调用才按[旧专项合同](../../references/specialist-contract.md)封装。

## Packaged references

- [references/knowledge/character-costume-accessory-design/costume-accessory.md](../../references/knowledge/character-costume-accessory-design/costume-accessory.md)
- [references/costume-component-design.md](../../references/costume-component-design.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/costume-designer.md](../../references/costume-designer.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
