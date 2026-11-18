# 角色资产制作流水线（v0.3.0）

## 组织架构

```
character-assets（Boss）
├── 头像部              由 character-feature-focus 负责
│   ├── character-face-design（五官面部）
│   ├── character-hair-design（发型）
│   ├── character-skin-design（皮肤质感）
│   ├── character-face-decoration-design（妆容与标记）
│   ├── character-face-signature-design（头耳颈饰品与记忆点）
│   └── character-feature-focus（特征聚焦，兼任部门负责人）
├── 形体部              由 character-body-design 负责
│   └── character-body-design（比例体态，兼任部门负责人）
├── 服饰部              由 character-costume-designer 负责
│   ├── character-costume-styling（C0 风格定调，前置步骤）
│   ├── character-world-appearance-design（世界条件，C0/C1 阶段前调用）
│   ├── character-costume-style-design（C1 款式廓形）
│   ├── character-costume-cut-design（C1 剪裁）
│   ├── character-costume-material-design（C2 材质）
│   ├── character-costume-color-design（C2 配色固有色）
│   └── character-costume-accessory-design（C3 饰品道具）
└── 交付部              由 character-image-prompt 负责
    ├── character-image-prompt（提示词汇编，兼任部门负责人）
    ├── character-image-review（审图，按需）
    └── character-image-edit（修图，按需）
横向：character-evidence（封存，不进流水线），
      character-cast-differentiation（群像差异化，独立调用），
      character-ensemble-designer（群演，独立调用）
```

## 部门内执行顺序

### 头像部
1. `character-face-design` — 五官骨相与比例（必须最先完成，其余依赖此输出）
2. 并行：`character-hair-design` + `character-skin-design`（依赖五官确定）
3. `character-feature-focus` — 主锚点与安静区（依赖脸、发、肤完成后）
4. 并行：`character-face-decoration-design` + `character-face-signature-design`（依赖锚点）
5. `character-feature-focus` 整合为**头像交接卡**，输出 avatar 和 expression 阶段提示词片段

### 形体部
- `character-body-design` — 五组比例与体态（依赖头像交接卡锁定身份基准）
- 整合为**形体交接卡**，输出 full_body 阶段提示词片段

### 服饰部（C0→C1→C2→C3 四步串行）
**步骤 C0 风格定调**：由 `character-costume-styling` 主控
- 从人物性格、故事背景、头像主锚点、形体特征推导整体造型风格基调
- 读取18种影视化风格库（美式学院/西海岸/日系森系/韩系极简/欧美街头/复古vintage/工业机能/波西米亚/朋克哥特/运动休闲等）
- 产出：风格定调卡（风格基调+设计语言+美学锚点+记忆点物件方向）
- 格式：文字方案，不生成提示词

**步骤 C1 剪影计划**：由 `character-costume-designer` 主控，联合 `character-world-appearance-design`（世界条件）、`character-costume-style-design`（款式）、`character-costume-cut-design`（剪裁）
- 读取 C0 风格定调卡，按八板块展开：
  1. 上装分层（外套/主上衣/内搭）
  2. 下装（裤/裙类型、长度、廓形、腰带）
  3. 鞋袜（鞋类型、鞋帮高度、袜子）
  4. 颈部配饰（项链/Choker/围巾存在性）
  5. 其他配饰（耳环/手部/发饰存在性）
  6. 整体廓形（H/A/X/oversize/修身）
  7. 层次感检查（颈/腕/腰/腿至少两处有点缀）
  8. 避坑检查（不用"普通"替代风格）
- 产出：服饰元素决策列表（主衣类型、各件是否存在、外形轮廓、版型），无材质、无固有色
- 格式：设计方案文字（不生成提示词）

**步骤 C2 材质与固有色**：联合 `character-costume-material-design` + `character-costume-color-design`
- 依赖 C1 完成的服饰元素决策
- 三个子板块：
  1. 材质具体化（棉/羊毛/牛仔/皮革/丝绸/呢料，不写"混纺"）
  2. 面料处理（印花/刺绣/LOGO/磨旧/破洞/补丁）
  3. 固有色分配（主色+辅色+点缀色，色彩关系）
- 产出：每件服饰的材质描述与固有色赋予

**步骤 C3 饰品与修饰**：`character-costume-accessory-design`
- 依赖 C1+C2 完成
- 记忆点物件完整设计：直径/图案/材质/做旧程度/穿绳方式/故事锚定
- 其他配饰深化：耳环/手链/手表/发饰/腰带/胸针
- 层次感最终验收：颈/腕/腰/腿至少两处，视觉重点≤3个
- 产出：腰带、腕饰、背包、腿饰、小道具、挂件等穿戴决策
- 整合为**服饰交接卡**，输出 execution 阶段提示词片段

### 交付部
- `character-image-prompt` 汇总三张交接卡，输出完整四类提示词，主控写入同一文档

## 硬约束（上下游依赖）

| 触发条件 | 下游禁止启动 |
|---|---|
| 五官未完成 | 皮肤、发型、妆容、饰品、锚点 |
| 头像部未完成 | 形体部 |
| 形体部未完成 | 服饰 C1（需要身体基准） |
| 服饰 C1 未完成 | C2（需要服饰元素决策） |
| C2 未完成 | C3（需要材质色彩基准） |

## 交接卡格式

每个部门负责人在完成本部门工作后输出一张**交接卡**（≤600 字），格式：

```
## [部门]交接卡

**已锁定决定**（下游不得更改，须逐条继承）
- 锁①：<具体值，不用形容词，要有骨点/色号/形状>
- 锁②：…

**本阶段提示词片段**（直接追加到对应 stage）
<具体英文或中文提示词>

**下游须知**
- <对下一部门的关键约束，如"主锚点在眼部，颈部饰品不能超过一件">

**待下游决定**
- <未处理但需下游填写的开放项>
```

## Boss 推进方式（半自动模式）

1. Boss 读取人物需求，调用 `character-design` 确定人物定位、视觉命题、硬约束
2. Boss 派发头像部子代理，子代理按内部顺序依次执行各执行岗 Skill，输出头像交接卡 + avatar/expression 提示词片段
3. Boss 展示头像交接卡摘要，等待"继续"或补充意见，然后派发形体部
4. 形体部完成后，同样停一次，等待"继续"或补充
5. 服饰部 C1 完成后停一次（服饰元素决策已定，用户可核对），然后 C2→C3 自动执行完成
6. 交付部汇总写入文档，Boss 完成

**跳过所有停顿**：用户在最初说明"一口气跑完"，Boss 在中间停顿时自动推进，只在最后展示结果

**停顿格式**：
```
✅ 头像部完成

**主要锁定决定**
- <锁①摘要>
- <锁②摘要>

**预览片段**：<前50字>…

继续下一步（形体设计）？或补充：
```

## 局部请求路由

- 只要头像 → 只派头像部 + 交付部 avatar/expression
- 只改皮肤质感 → 只派 character-skin-design，重新输出受影响的 avatar 片段
- 重新做服饰 → 派服饰部 C1→C2→C3，不重跑头像和形体
- 多角色 → 先做 character-cast-differentiation 确认差异化策略，再分别走流水线
