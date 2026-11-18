---
name: character-body-design
description: "形体体态设计：年龄比例、骨架、重心与动作习惯"
---

# 身体比例与体态

## 部门定位与负责人职责（v0.3.0）
**所属**：形体部（兼任部门负责人，唯一成员）  
**上游依赖**：头像交接卡（需要已锁定的脸型/肤色/主锚点作为身份基准）  
**负责人职责**：完成五组比例与体态设计后，输出形体交接卡 + full_body 阶段提示词片段  
**全身模卡着装**：中性着装（白色背心/运动背心+短裤+赤脚），呈现身体比例，不涉及正式服装  
**交接卡格式**见 [组织流水线](../../references/org-pipeline.md)

## 影视化美型标准（优先加载）

影视角色体型需要针对镜头成像与大众审美做**10-15%的适度优化**，使角色在画面中呈现舒展、挺拔、协调的视觉效果。先读[影视化美型体态的底层逻辑](../../references/knowledge/character-body-design-filmstyle/01-影视化美型体态的底层逻辑.md)，理解三个关键词：**有限度、成系统、可回退**。

### 五组比例的影视化标准

按以下标准设计，参考各模块详细内容：

**1. 头身比**（参考[头身比标准](../../references/knowledge/character-body-design-filmstyle/02-头身比标准.md)）
- 女性：7.5-8头身（普通人7.1-7.3）
- 男性：7.8-8.2头身（普通人7.3-7.5）
- 青少年：按年龄分层微调，参考[年龄分层的体型微调建议](../../references/knowledge/character-body-design-filmstyle/07-年龄分层的体型微调建议.md)
- 表达方式：写"7.5头身"或"8头身"，不用小数（如"7.15头身"）

**2. 腿长与下肢比例**（参考[腿长与下肢比例优化](../../references/knowledge/character-body-design-filmstyle/03-腿长与下肢比例优化.md)）
- 上下身比：51:49 或 52:48（腿占全高48-49%，比普通人的52.5:47.5更修长）
- 大腿小腿比：55:45（大腿略长更显修长）
- 膝盖位置：距头顶73-75%

**3. 关节与躯干比例**（参考[关节与躯干比例协调](../../references/knowledge/character-body-design-filmstyle/04-关节与躯干比例协调.md)）
- 头肩比：肩宽约2.8-3个头宽
- 腰臀比：女性0.68-0.72，男性0.85-0.9
- 大臂小臂比：1:0.95（接近1:1）
- 手臂与髋高比：整臂长约等于髋高到头顶距离

**4. 体块美型原则**（参考[体块美型原则](../../references/knowledge/character-body-design-filmstyle/05-体块美型原则.md)）
- 肩线：女性微斜（落差1-2cm），男性平直或微上扬
- 脊柱：轻微S曲线，不过度前倾或后仰
- 重心：略靠前，给人"准备出发"的动势感
- 软组织：保留真实体积，不夸张肌肉也不过度瘦削

**5. 边界与反例**（参考[边界与反例](../../references/knowledge/character-body-design-filmstyle/08-边界与反例.md)）
- 不做9头身以上（会失真）
- 避免头大身小、腿短躯长
- 18岁不用25岁的肌肉量

### 常见失衡类型与修正

读[常见失衡类型与修正方向](../../references/knowledge/character-body-design-filmstyle/06-常见失衡类型与修正方向.md)，遇到以下情况时修正：
- 腿短问题：调整上下身比到51:49
- 肩窄问题：调整头肩比到2.8-3
- 头大问题：调整头身比到7.5以上

## 原有设计方法（影视化标准优先，此为补充）

按本次人物／动作与已选身份设计身体。定测量姿态和端点，给头身、肩胯、同端点躯腿、肘腕和膝踝参照；完整身体保留五组锚点，局部只改相关关系。用户明确比例不能被通用模板覆盖。参考[形体方法](../../references/knowledge/character-body-design/body.md)与[比例体块](../../references/knowledge/character-body-design/body-proportion-3d.md)。

区分骨架、软组织、体重分布和姿态，写颅胸盆体块、重心与正侧背连接，用剧本动作检验关节和衣装余量；身高体重、“瘦高”不构成设计。职业动作不证明天生骨架，未知比例作为创作推荐。不要重做未改脸发。具体身体结果直接在本次词中，执行方式及必要生产封装见[普通文档](../../references/prompt-document.md)。

特殊下肢仅在给定形态触发时读31号快照，先定关节、承重、移动和腰盆过渡再交服饰适配；不为普通人造兽化或机械器官。不调用生图。

普通成果直接写本次完整提示词并更新同一文档，默认一个整合方向；局部只改受影响结构，不重设计未改域。不前置typed设计、body_form、方法/知识SHA、逐field成果证明或freeze；实际具体结构仍须完成。解释和弃选不塞词。明确正式或旧typed调用才按[旧专项合同](../../references/specialist-contract.md)封装。

## Packaged references

- [references/org-pipeline.md](../../references/org-pipeline.md)
- [references/knowledge/character-body-design-filmstyle/01-影视化美型体态的底层逻辑.md](../../references/knowledge/character-body-design-filmstyle/01-影视化美型体态的底层逻辑.md)
- [references/knowledge/character-body-design-filmstyle/02-头身比标准.md](../../references/knowledge/character-body-design-filmstyle/02-头身比标准.md)
- [references/knowledge/character-body-design-filmstyle/07-年龄分层的体型微调建议.md](../../references/knowledge/character-body-design-filmstyle/07-年龄分层的体型微调建议.md)
- [references/knowledge/character-body-design-filmstyle/03-腿长与下肢比例优化.md](../../references/knowledge/character-body-design-filmstyle/03-腿长与下肢比例优化.md)
- [references/knowledge/character-body-design-filmstyle/04-关节与躯干比例协调.md](../../references/knowledge/character-body-design-filmstyle/04-关节与躯干比例协调.md)
- [references/knowledge/character-body-design-filmstyle/05-体块美型原则.md](../../references/knowledge/character-body-design-filmstyle/05-体块美型原则.md)
- [references/knowledge/character-body-design-filmstyle/08-边界与反例.md](../../references/knowledge/character-body-design-filmstyle/08-边界与反例.md)
- [references/knowledge/character-body-design-filmstyle/06-常见失衡类型与修正方向.md](../../references/knowledge/character-body-design-filmstyle/06-常见失衡类型与修正方向.md)
- [references/knowledge/character-body-design/body.md](../../references/knowledge/character-body-design/body.md)
- [references/knowledge/character-body-design/body-proportion-3d.md](../../references/knowledge/character-body-design/body-proportion-3d.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
