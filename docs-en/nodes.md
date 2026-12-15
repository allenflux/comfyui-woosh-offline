# Woosh · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [Woosh/Conditioning](#group-1) (1)
- [Woosh/Loaders](#group-2) (1)
- [Woosh/Sampling](#group-3) (1)
- [Woosh/Video](#group-4) (1)

</details>

<a name="group-1"></a>

### Woosh/Conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Woosh TextConditioning](ports-01.md#node-1) | `WooshTextEncode` | 1 / 0 | `WOOSH_TEXT_COND` |

<a name="group-2"></a>

### Woosh/Loaders

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Woosh Model Loader](ports-01.md#node-2) | `WooshLoadFlow` | 2 / 0 | `WOOSH_GEN_MODEL` |

<a name="group-3"></a>

### Woosh/Sampling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Woosh Sampler](ports-01.md#node-3) | `WooshSample` | 8 / 2 | `IMAGE` · `AUDIO` |

<a name="group-4"></a>

### Woosh/Video

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Woosh Video Loader](ports-01.md#node-4) | `WooshLoadVideo` | 0 / 3 | `WOOSH_VIDEO` |
