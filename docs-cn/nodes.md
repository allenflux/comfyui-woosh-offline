# Woosh · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<details>
<summary>跳转到菜单分组</summary>

- [Woosh/Conditioning](#group-1) (1)
- [Woosh/Loaders](#group-2) (1)
- [Woosh/Sampling](#group-3) (1)
- [Woosh/Video](#group-4) (1)

</details>

<a name="group-1"></a>

### Woosh/Conditioning

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Woosh TextConditioning](ports-01.md#node-1) | `WooshTextEncode` | 1 / 0 | `WOOSH_TEXT_COND` |

<a name="group-2"></a>

### Woosh/Loaders

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Woosh Model Loader](ports-01.md#node-2) | `WooshLoadFlow` | 2 / 0 | `WOOSH_GEN_MODEL` |

<a name="group-3"></a>

### Woosh/Sampling

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Woosh Sampler](ports-01.md#node-3) | `WooshSample` | 8 / 2 | `IMAGE` · `AUDIO` |

<a name="group-4"></a>

### Woosh/Video

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Woosh Video Loader](ports-01.md#node-4) | `WooshLoadVideo` | 0 / 3 | `WOOSH_VIDEO` |
