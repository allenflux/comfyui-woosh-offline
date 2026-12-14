# Woosh · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Woosh TextConditioning](#node-1) | `WooshTextEncode` | 1 / 0 | `WOOSH_TEXT_COND` |
| [Woosh Model Loader](#node-2) | `WooshLoadFlow` | 2 / 0 | `WOOSH_GEN_MODEL` |
| [Woosh Sampler](#node-3) | `WooshSample` | 8 / 2 | `IMAGE` · `AUDIO` |
| [Woosh Video Loader](#node-4) | `WooshLoadVideo` | 0 / 3 | `WOOSH_VIDEO` |

<a name="node-1"></a>

### Woosh TextConditioning

工作流标识 `WooshTextEncode`　·　菜单 `Woosh/Conditioning`

![Woosh TextConditioning · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 输出 1 | `text_conditioning` | `WOOSH_TEXT_COND` | — |

<a name="node-2"></a>

### Woosh Model Loader

工作流标识 `WooshLoadFlow`　·　菜单 `Woosh/Loaders`

![Woosh Model Loader · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 输出 1 | `gen_model` | `WOOSH_GEN_MODEL` | — |

<a name="node-3"></a>

### Woosh Sampler

工作流标识 `WooshSample`　·　菜单 `Woosh/Sampling`

![Woosh Sampler · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 15.0 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `gen_model` | `WOOSH_GEN_MODEL` | — |
| 必填 | `latent_frames` | `INT` | 1 ～ 2000 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 500 |
| 必填 | `subprocess` | `BOOLEAN` | 布尔值 |
| 可选 | `text_conditioning` | `WOOSH_TEXT_COND` | — |
| 可选 | `video` | `WOOSH_VIDEO` | — |
| 输出 1 | `video_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |

<a name="node-4"></a>

### Woosh Video Loader

工作流标识 `WooshLoadVideo`　·　菜单 `Woosh/Video`

![Woosh Video Loader · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image_batch` | `IMAGE` | 图像批次 |
| 可选 | `max_duration_s` | `FLOAT` | 1.0 ～ 30.0 |
| 可选 | `video_path` | `STRING` | 文本 |
| 输出 1 | `video` | `WOOSH_VIDEO` | — |

[返回节点索引](../README.md#catalog)
