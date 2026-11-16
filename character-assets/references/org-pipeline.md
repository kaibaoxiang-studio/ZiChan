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
│   ├── character-world-appearance-design（世界条件，服饰阶段前调用）
│   ├── character-costume-style-design（款式廓形）
│   ├── character-costume-cut-design（剪裁）
│   ├── character-costume-material-design（材质）
│   ├── character-costume-color-design（配色固有色）
│   └── character-costume-accessory-design（饰品道具）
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

### 服饰部（三步串行）
**步骤 C1 剪影计划**：由 `character-costume-designer` 主控，联合 `character-world-appearance-design`（世界条件）、`character-costume-style-design`（款式）、`character-costume-cut-design`（剪裁）
- 产出：服饰元素决策列表（主衣类型、各件是否存在、外形轮廓、版型），无材质、无固有色
- 格式：设计方案文字（不生成提示词）

**步骤 C2 材质与固有色**：联合 `character-costume-material-design` + `character-costume-color-design`
- 依赖 C1 完成的服饰元素决策
- 产出：每件服饰的材质描述与固有色赋予

**步骤 C3 饰品与修饰**：`character-costume-accessory-design`
- 依赖 C1+C2 完成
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
