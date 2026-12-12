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
