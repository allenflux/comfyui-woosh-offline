<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Woosh · 根据画面动作与文字描述生成音效"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/115-video-from-images.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用 Woosh 根据文字描述或视频画面生成音效。可以单独描述目标声音，也可以载入视频，让采样器参考画面中的动作节奏生成配套音轨。

## 使用示例

![载入待配音视频 → 描述目标音效 → 编码文字并采样 → 对照画面试听音轨](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **0.2.13**　·　**4** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-woosh-offline@0.2.13 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Woosh TextConditioning**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Woosh TextConditioning](docs-cn/ports-01.md#node-1) | `WooshTextEncode` | 1 / 0 | `WOOSH_TEXT_COND` |
| [Woosh Model Loader](docs-cn/ports-01.md#node-2) | `WooshLoadFlow` | 2 / 0 | `WOOSH_GEN_MODEL` |
| [Woosh Sampler](docs-cn/ports-01.md#node-3) | `WooshSample` | 8 / 2 | `IMAGE` · `AUDIO` |
| [Woosh Video Loader](docs-cn/ports-01.md#node-4) | `WooshLoadVideo` | 0 / 3 | `WOOSH_VIDEO` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
