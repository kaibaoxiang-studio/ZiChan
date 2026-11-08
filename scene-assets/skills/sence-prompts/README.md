# sence-prompts

中文 AI 漫剧静态场景图提示词技能。根据资产表、剧本和已确认的场景基准，设计可直接用于出图的中文场景提示词，也支持改光、纹理修复、反打和其他角度。

当前源码版本：`v1.15.0`

## 适用范围

- 静态场景图的首次设计与重设计
- 已有场景的局部修改、改光和纹理修复
- 基于可靠场景基准的反打图及其他角度

不用于资产提取、视频分镜、视频动作/运镜、置景施工或自动生成场景图。

## 正式输出契约

- 每个场景正式生成一个 `.md` 文件。
- 文件正文只放一条完整、可直接使用的中文场景提示词。
- 资产说明、分析、自评、五行草图、来源、流程教学和下一步建议只作内部核对或必要对话，不写入正式文件。
- 关键事实缺失、冲突或授权不足时，先在对话中提出最小必要问题，不生成含假设的正式文件。

## 目录

- `SKILL.md`：运行时入口和核心工作流。
- `agents/openai.yaml`：界面展示元数据。
- `references/`：按任务阶段读取的设计、材质、光影、取景、交付与验证参考；入口见 [`references/index.md`](references/index.md)。
- `scripts/`：结构检查和辅助脚本。
- `tests/`：维护回归输入、断言和登记信息。
- `knowledge/`：按需检索的设计案例、理论、色彩和灯光数据，不是默认必读的运行时参考文档。

## 维护与验证

本 README 是开发维护和交接文档，不是运行时必读指令。维护源码以本目录为准，安装目录是发布副本。

在仓库根目录运行：

```sh
./init.sh --report reports/check-YYYYMMDD-vXXXX.json
python3 -B /Users/heiweigougo/.codex/skills/.system/skill-creator/scripts/quick_validate.py skill
git diff --check
```

完整维护流程、证据要求和发布边界见上级目录的 `AGENTS.md` 与 `maintenance/workflow.md`。源码包不应包含 `.DS_Store`、`__pycache__/` 或 `.pyc` 等生成文件。
