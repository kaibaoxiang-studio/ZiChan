---
name: character-image-prompt
description: "成熟设计保真编译；仅有剧本或身份标签时先完成本次角色设计，再交完整提示词"
---

# 角色图像提示词

## 部门定位与负责人职责（v0.3.0）
**所属**：交付部（兼任部门负责人）
**上游依赖**：头像交接卡 + 形体交接卡 + 服饰交接卡（三张卡全部完成后启动）
**负责人职责**：
1. 读取三张交接卡的锁定决定和提示词片段
2. 拼合为完整四类提示词（avatar、expression、full_body、execution）
3. 检查锁定决定是否全部体现在最终提示词中（防漂移检查）
4. 返回给 Boss，Boss 写入同一文档

**不做**：生图、自动审图、重跑；交付后直接展示用户

角色资产背景硬规则：每条新建／重写提示词明确使用“18%中性灰纯色无缝背景”，覆盖头像、表情、模卡及各状态执行图；多格背景一致。细则及用户明确覆盖见[背景基准](../../references/background-baseline.md)。

先判断已有的是成熟造型，还是仅有剧本、身份标签或粗略方向。“仅提示词”限定交付形式，不代表设计已经完成：后一种输入先按[人物设计方法](../../references/director-understanding.md)自主形成连贯造型，再按画面用途表达；不从版式模板逐项填词。成熟稿复核接续，缺哪处只设计哪处，不因缺typed设计、body_form、专项收据或冻结而重做。深度设计与写词同轮完成，按[普通文档合同](../../references/prompt-document.md)保存，不让用户选内部模式或填字段。

读[出图规则](../../references/prompting.md)与当前阶段规则，形成可独立复制的自然正文。所选且入画的骨点、左右、比例、衣片数量、叠压连接、色材、佩戴及状态不能静默删改；主次调整排序和强调。完整身体五组比例与实际剪裁直接入词，不以关键词覆盖证明质量。理由、方法名、弃选与旧值不入正文。

每角色一份文档含头像、表情、全身模卡与按状态分段的execution。只完成当前委托，分阶段追加，局部只更新受影响词，其余原文保留。后台JSON/TXT、来源与版本由工具派生，模型不手造台账。仅用户明确只对话时免文件，仍交完整词。

普通候选词无图可完成，不等正式图片批准。参考图存在才声明身份/体型/衣装/风格职责，否则词自足，不编已批锚点。执行图先读[准确版式](../../references/execution-sheet.md)，先写完整布局与视觉主次再衣装细节：人形9:16、2×2，上约1/3面孔、下约2/3服饰；左上正脸、右上约45°、左下颈肩以下至鞋且头彻底出画、右下完整头至鞋背面。单独全身必须有头。群像与非人走适用布局。

正式或旧typed提示词包继续[保真合同](../../references/prompt-detail-contract.md)和[阶段批准](../../references/phased-design.md)，不被普通路径静默替换。已批试改只读旧约束，不污染active。本专项不生图；主控获授权用同一正文生成，生成前仅轻量格式检查，生成后直接交用户。默认不自动审图、修补、复核或重跑；明确请求才审图/编辑，不自称通过。

## Packaged references

- [references/background-baseline.md](../../references/background-baseline.md)
- [references/director-understanding.md](../../references/director-understanding.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/prompting.md](../../references/prompting.md)
- [references/execution-sheet.md](../../references/execution-sheet.md)
- [references/prompt-detail-contract.md](../../references/prompt-detail-contract.md)
- [references/phased-design.md](../../references/phased-design.md)
