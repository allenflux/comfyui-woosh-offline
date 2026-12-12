# Packaging & Hardening Summary — `comfyui-woosh-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-woosh-offline` |
| Version | `0.2.9` |
| PublisherId | `thirdparty` |
| Python Files Modified | `4` / `53` |
| OOM Preflight Call Sites Guarded | `1` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `7` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `2` |
| Public Sanitization | 公开化元数据脱敏 |
| Non-Runtime Bloat / Venv Files Stripped | `3` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled) |
| Strict Public Safety Scan (text + binary) | **PASS** (0 internal domains/IPs/secrets) |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- 优先使用模型本地目录并关闭自动下载，保留显式允许联网的配置。
- ZIP 候选版本为 `0.2.9`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。
