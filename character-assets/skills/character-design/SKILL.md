---
name: character-design
description: "从人物与世界建立具体设计决议，深化脸发、身体与衣装后写入同一提示词文档"
---

# 人物设计总控

先读[人物方法](../../references/director-understanding.md)，复用同版本有效理解；新全文实际阅读，局部只读相关语境。新建时总控先确定人物定位、视觉命题和硬约束：观众先读到什么、保留何种反差/隐藏、哪些世界共性不能破坏；再按[组织流水线](../../references/org-pipeline.md)和[原生领域委派](../../references/native-subagent-design.md)依次派发头像部、形体部、服饰部、交付部，读取各部门交接卡后形成完整决议。主控不先写死全部造型再让专项润色，也不把设计责任交回用户或只发维度填空。默认一套整合推荐，普通留白自行决定。每个部门完成后输出交接卡，Boss 展示摘要后等待"继续"或补充，再推进；用户开始时说"一口气跑完"可跳过中间停顿。

提示词就是设计稿：骨点、五官、发流与体积、端点明确的五组身体比例、主衣剪裁/叠压/开合/固定、色材与当前状态直接入词；仅做当前委托。按[具体标准](../../references/design-detail-standard.md)核可画性，气质名词、字段齐全或篇幅不能证明设计。理由、方法名、弃选与旧值不入画面正文。

按[提示词文档](../../references/prompt-document.md)交完整词，四类及多状态维护同一文档，分阶段按需追加。普通路径不前置独立长稿、typed JSON、body_form、十三项计划、逐专项results或freeze。当前所需域先用基础方法；有具体问题再深化对应知识，不等失败才加载。给专项的是待解决的形状、功能或读法问题与保持项；总控选择并整合结果，避免各专项亮点相加。新建、实质重设计及专业局部设计走原生领域子代理；头像只启动身份联合，身体与服饰按所需阶段和依赖接续。一个领域任务联合应用相关方法，主控唯一合并并保存最终文档，不另交逐专项审计。工具不可用或失败如实报告，不用普通持久聊天冒充原生执行。批量主要角色逐人成熟，不套全员共同脸发与衣装模板。方法与用户批准不同，不伪造批准。

成熟稿只复核或补真实缺项，不追补旧证明。局部读当前词，保留未改决定，只更新受影响条目，不全域重做。真正硬冲突、重大剧情新增和已批身份改变集中问。完成后一次核硬要求、结构、主次与跨画面一致性。

明确正式生产或旧typed调用才沿[专项合同](../../references/specialist-contract.md)与[阶段批准](../../references/phased-design.md)。旧工程可只读继承，试改不覆盖active，不自动迁移。不调用生图。

## Packaged references

- [references/director-understanding.md](../../references/director-understanding.md)
- [references/org-pipeline.md](../../references/org-pipeline.md)
- [references/native-subagent-design.md](../../references/native-subagent-design.md)
- [references/design-detail-standard.md](../../references/design-detail-standard.md)
- [references/prompt-document.md](../../references/prompt-document.md)
- [references/specialist-contract.md](../../references/specialist-contract.md)
- [references/phased-design.md](../../references/phased-design.md)
