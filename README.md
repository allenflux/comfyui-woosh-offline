# Woosh

简体中文 · [English](README.en.md)

## 简介

用 Woosh 根据文字描述或视频画面生成音效。

**主要功能**

- 根据文字描述或视频内容生成音效
- 可接收视频文件路径或成批图像
- 通过 `max_duration_s` 限制生成音效的时长

<a name="catalog"></a>

[查看全部 4 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>为画面动作生成音效</summary>

为视频中的脚步、撞击等动作制作音效时，载入片段并描述要听到的声音。合成后对照画面试听，检查声音起点与动作是否对齐。

相关节点　[Woosh Video Loader](docs-cn/ports-01.md#node-4) · [Woosh TextConditioning](docs-cn/ports-01.md#node-1) · [Woosh Sampler](docs-cn/ports-01.md#node-3)

![为画面动作生成音效](docs-cn/art/workflow.svg)

![Woosh Video Loader 接线图](docs-cn/art/node-004.svg)

</details>

<details>
<summary>将图像批次封装为视频</summary>

把两张 `8 × 8` 的纯色图作为 `image_batch` 输入，生成带帧率信息的视频对象。

示例节点　[Woosh Video Loader](docs-cn/ports-01.md#node-4)

![将图像批次封装为视频](docs-cn/art/node-004.svg)

</details>

<details>
<summary>分别用视频和文字生成音效</summary>

![分别用视频和文字生成音效](example_workflows/woosh_example_workflow.png)

</details>

## ComfyUI 工作流

[将图像批次封装为视频 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/115-video-from-images.json)

预览文本应包含 `rate`。

[分别用视频和文字生成音效 · JSON](example_workflows/woosh_example_workflow.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-woosh-offline@0.2.13 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Woosh Sampler`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-woosh-offline

Offline-ready, memory-guarded ComfyUI custom node pack (`ComfyUI-Woosh`) prepared for air-gapped deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats (`1` call sites) via ComfyUI `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM checks.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced `local_files_only=True` on `7` HuggingFace loader/download call(s) (overridable via `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `2` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Public sanitization**: 公开化元数据脱敏.
- **MotionFormer configuration**: The three YAML files under `Woosh/ext_weights/` are included in the package.

## 模型文件

文本条件器所需的 `roberta-base` 或 `roberta-large` 快照按对应 Woosh 模型的 `config.yaml` 准备。将 Hugging Face 完整缓存放在 `<ComfyUI>/models/woosh/hf_cache/hub`，或用 `HF_HUB_CACHE` 指定已挂载的缓存路径。

视频工作流还会查找 `synchformer_state_dict.pth`。将权重放在 `<ComfyUI>/models/mmaudio/`、该目录的 `ext_weights/`，或用 `WOOSH_MMAUDIO_DIRS` 配置已有目录。默认从本地加载。需要在联网环境准备缓存时可显式设置 `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`。


</details>
