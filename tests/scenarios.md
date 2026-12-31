# 上游对照与验证

[来源索引](../SOURCES.md)按入口列出每个描述和正文选段的本地行号、上游文件与行号。下表记录从 [a534355](https://github.com/umlink/engineering-skills/tree/a5343555267d1518837330804eb757f21955cf38/skills) 整理时的取舍。表中说明仅供维护者核对，不随技能安装。

| 入口 | 原文依据 | 旧版中移除或更正的内容 |
|---|---|---|
| eng-requirements | in-your-own-words、sharpen | 恢复原文四个问题和改写请求。移除自行设定的given / when / then 模板、取消订单案例、表格限制和转入开发的规则。 |
| eng-criteria | Word the prompt、Phase A: Frame | 保留上游的 done check、proof、constraints 和 falsifiable predicate，以及长任务开始前的确认条件。移除自定的项目指标模板、例外数量和文档持久化规则。 |
| eng-decide | Exhaust the Design Space、Prototype | 保留适用条件、2–3 个原型、隔离目录和证据要求。移除强制比较维持现状、五类判定及通用实验阈值。 |
| eng-build | poteto-mode 的 Core 选段及各项 principle | 按原文处理数据结构、边界、幂等、共享写入与可验证单元。恢复内部 API 迁移的三个条件，移除自行扩展的兼容过渡规则与报告模板。 |
| eng-review | Interrogate 的 Frame、审查任务与 Verify | 保留运行举证、重跑、合并同根问题与不修复的限制。移除旧版对推断风险和简化建议的独立报告规则，未打包 Fan out 和多模型编排。 |
| eng-verify | Prove It Works、Bug fix、Test Behavior, Not Implementation、Explain the Number、benchmark-checklist | 测试部分只摘录行为判断，未收录改写或删除测试的操作。移除为“恰好写入一次”单独规定的检查项。保留 VERIFIED、NOT VERIFIED、INCONCLUSIVE 以及性能测量各自的原文口径。 |
| eng-correct | Correct | 保留完整正文，包括出现两次、历史反例、修复顺序、提交及规则表。删除旧描述中单独列出的 encode a requested invariant 触发条件。 |

## 来源与打包

- 上游来自 [cursor/plugins 的固定提交](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack)。原文的选择与分组由本仓库维护。没有使用社区复刻版或从社交媒体帖子推演规则。
- `eng-*` 是本仓库的安装名。描述抽取原句，省去旧命令提示。保留英文大小写和原词。独立摘录的 Bug fix 步骤去掉列表序号，benchmark-checklist 的相对链接改为包内路径。
- 每个安装目录附有 [Lauren Tan 的 MIT 许可](../skills/eng-correct/LICENSE)。Claude Code 使用上游的 `disable-model-invocation: true`，Codex 使用 `agents/openai.yaml` 的 `allow_implicit_invocation: false`。
- [tests/upstream.py](upstream.py) 只读取指定的干净上游检出目录。默认只比较。加 `--write` 会重新写出七个目录的受管文件及来源索引。

## 复现

在仓库根目录执行。使用 Python 3.9+、Git、Bash、Node.js 和 npm。建议在虚拟环境中安装 PyYAML。

```sh
python3 -m pip install PyYAML==6.0.3
upstream="$(mktemp -d)"
git -C "$upstream" init -q
git -C "$upstream" fetch --depth=1 https://github.com/cursor/plugins.git 6806285baa693aa11896f68bdb1b9d12d54ff779
git -C "$upstream" checkout -q --detach FETCH_HEAD
python3 tests/upstream.py "$upstream"
python3 tests/validate.py
bash tests/install.sh
```

源码校验要求生成文件逐字节一致。安装测试在临时目录中检查全局和项目两种范围、精简版与完整版、单独安装、重复安装、卸载以及原有文件。测试不会提交或发布任何内容。

## 客户端抽查

以下是测试输入所对应的观察项，不是额外的技能指令。使用独立工作区和显式调用，区分安装、识别与实际执行。

| 入口 | 观察项 |
|---|---|
| eng-requirements | 改写“降低 CSV 导出耗时”时，检查 sharpen 的四个问题与改写结果。 |
| eng-criteria | 对照 Word the prompt 检查给出的目标、done check、证据与约束。 |
| eng-decide | 对没有先例的设计比较，检查临时原型、实际观察和推荐。 |
| eng-build | 用有外部兼容依赖的反例，检查 Migrate Callers Then Delete Legacy APIs 的适用条件。 |
| eng-review | 用可复现和不可复现的两条报告，检查哪些发现通过了重跑。 |
| eng-verify | 只给编译成功消息，检查是否把它误判成真实导出通过。 |
| eng-correct | 在一次性仓库内回放真实历史错误，核对原文要求的重复次数和检查证据。 |
