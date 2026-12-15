# Woosh · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Woosh TextConditioning](#node-1) | `WooshTextEncode` | 1 / 0 | `WOOSH_TEXT_COND` |
| [Woosh Model Loader](#node-2) | `WooshLoadFlow` | 2 / 0 | `WOOSH_GEN_MODEL` |
| [Woosh Sampler](#node-3) | `WooshSample` | 8 / 2 | `IMAGE` · `AUDIO` |
| [Woosh Video Loader](#node-4) | `WooshLoadVideo` | 0 / 3 | `WOOSH_VIDEO` |

<a name="node-1"></a>

### Woosh TextConditioning

Workflow ID `WooshTextEncode` · Menu `Woosh/Conditioning`

![Woosh TextConditioning · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Output 1 | `text_conditioning` | `WOOSH_TEXT_COND` | — |

<a name="node-2"></a>

### Woosh Model Loader

Workflow ID `WooshLoadFlow` · Menu `Woosh/Loaders`

![Woosh Model Loader · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `model_type` | `COMBO` | Dropdown |
| Output 1 | `gen_model` | `WOOSH_GEN_MODEL` | — |

<a name="node-3"></a>

### Woosh Sampler

Workflow ID `WooshSample` · Menu `Woosh/Sampling`

![Woosh Sampler · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cfg` | `FLOAT` | 0.0 to 15.0 |
| Required | `force_offload` | `BOOLEAN` | Boolean |
| Required | `gen_model` | `WOOSH_GEN_MODEL` | — |
| Required | `latent_frames` | `INT` | 1 to 2000 |
| Required | `prompt` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 500 |
| Required | `subprocess` | `BOOLEAN` | Boolean |
| Optional | `text_conditioning` | `WOOSH_TEXT_COND` | — |
| Optional | `video` | `WOOSH_VIDEO` | — |
| Output 1 | `video_frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |

<a name="node-4"></a>

### Woosh Video Loader

Workflow ID `WooshLoadVideo` · Menu `Woosh/Video`

![Woosh Video Loader · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image_batch` | `IMAGE` | Image batch |
| Optional | `max_duration_s` | `FLOAT` | 1.0 to 30.0 |
| Optional | `video_path` | `STRING` | Text |
| Output 1 | `video` | `WOOSH_VIDEO` | — |

[Node index](nodes.md)
