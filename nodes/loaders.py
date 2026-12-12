"""Woosh model loaders — consolidated."""

import logging
import os
from omegaconf import OmegaConf
from woosh.components.base import LoadConfig
from woosh.model.ldm import LatentDiffusionModel
from woosh.model.flowmap_from_pretrained import FlowMapFromPretrained
from woosh.model.video_kontext import VideoKontext

import comfy.model_management as mm

from ..woosh_types import GEN_MODEL
from .model_paths import (
    get_model_root_for_path,
    list_woosh_model_names,
    resolve_woosh_path,
)
from .vram import WooshModelPatcher

log = logging.getLogger(__name__)


def _device():
    return mm.get_torch_device()


def _woosh_path(model_name: str) -> str:
    return resolve_woosh_path(model_name)


def _get_model_names():
    return list_woosh_model_names()


def _resolve_checkpoint_paths(value, preferred_root):
    """Resolve missing legacy references in memory; preserve configured paths."""
    if isinstance(value, list):
        return [_resolve_checkpoint_paths(item, preferred_root) for item in value]
    if not isinstance(value, dict):
        return value

    resolved = {}
    for key, item in value.items():
        if (
            key == "path"
            and isinstance(item, str)
            and item.startswith("checkpoints/")
            and not os.path.isfile(os.path.join(item, "config.yaml"))
        ):
            resolved[key] = resolve_woosh_path(
                item[len("checkpoints/"):], preferred_root=preferred_root
            )
        else:
            resolved[key] = _resolve_checkpoint_paths(item, preferred_root)
    return resolved


def _model_load_config(model_dir: str):
    """Supply path overrides through LoadConfig without ever writing YAML.

    Absolute paths and working relative references stay exactly as configured.
    Only missing legacy checkpoints/ references use the registered Woosh roots.
    The original model directory remains the source of the model weights.
    """
    config_file = os.path.join(model_dir, "config.yaml")
    if not os.path.isfile(config_file):
        return LoadConfig(path=model_dir)

    config = OmegaConf.to_container(OmegaConf.load(config_file), resolve=True)
    preferred_root = get_model_root_for_path(model_dir)
    resolved = _resolve_checkpoint_paths(config, preferred_root)
    # Do not override unrelated root options or LoadConfig's existing defaults.
    overrides = {key: value for key, value in resolved.items() if value != config[key]}
    return LoadConfig(path=model_dir, **overrides)


def _infer_model_type_from_config(model_dir: str):
    config_file = os.path.join(model_dir, "config.yaml")
    if not os.path.isfile(config_file):
        return None

    top_level = {}
    with open(config_file, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith((" ", "\t", "#")):
                continue
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            top_level[key.strip()] = value.strip()

    if top_level.get("pretrained_model_type") == "videokontext":
        return "DVFlow"
    if "pretrained_model_type" in top_level:
        return "DFlow"
    if top_level.get("model_type") == "VideoKontextLDM":
        return "VFlow"
    if top_level.get("model_type") == "LatentDiffusionModel":
        return "Flow"
    if "ldm" in top_level:
        return "DFlow"
    return None


# Model type to class mapping
GEN_MODEL_MAP = {
    "Flow": ("flow", LatentDiffusionModel),
    "DFlow": ("dflow", FlowMapFromPretrained),
    "VFlow": ("vflow", VideoKontext),
    "DVFlow": ("dvflow", FlowMapFromPretrained),
}


def _verify_weights(model):
    try:
        if hasattr(model, "autoencoder"):
            ae = model.autoencoder
            if hasattr(ae, "z_mean") and hasattr(ae, "z_std"):
                if ae.z_std.norm().item() < 1e-6:
                    log.error(
                        "[Woosh] Autoencoder z_std is ZERO! AE weights failed to load."
                    )
    except Exception:
        pass


def _load_model(path: str, model_class):
    """Load with in-memory path resolution; never write or restore config.yaml."""
    model = model_class(_model_load_config(path))
    model = model.eval()
    _verify_weights(model)
    return model


class WooshLoadFlow:
    """Unified loader for all generative models: Flow, DFlow, VFlow, DVFlow."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "model_name": (
                    _get_model_names(),
                    {"tooltip": "Select model checkpoint folder"},
                ),
                "model_type": (
                    list(GEN_MODEL_MAP.keys()),
                    {
                        "tooltip": "Flow = full ODE sampler (best quality, 50 steps). DFlow = distilled (fast, 4 steps). VFlow = video-to-audio full. DVFlow = video-to-audio distilled. model_name must match — e.g. Woosh-Flow for Flow, Woosh-DFlow for DFlow"
                    },
                ),
            }
        }

    RETURN_TYPES = (GEN_MODEL,)
    RETURN_NAMES = ("gen_model",)
    FUNCTION = "load"
    CATEGORY = "Woosh/Loaders"
    DESCRIPTION = "Load Woosh generative model (Flow, DFlow, VFlow, or DVFlow)"

    def __init__(self):
        self._model = None
        self._key = None

    def load(self, model_name, model_type):
        key = (model_name, model_type)
        if self._model is not None and self._key == key:
            return (self._model,)

        if self._model is not None:
            self._model.force_unload()
            self._model = None
            self._key = None

        path = _woosh_path(model_name)
        detected_model_type = _infer_model_type_from_config(path)
        if detected_model_type is not None and detected_model_type != model_type:
            raise ValueError(
                f"Selected model_type '{model_type}' does not match checkpoint '{model_name}' "
                f"(config looks like '{detected_model_type}'). Select '{detected_model_type}' "
                "or choose a matching checkpoint folder."
            )

        _, model_class = GEN_MODEL_MAP[model_type]
        model = _load_model(path, model_class)

        def _reload():
            return _load_model(path, model_class)

        self._model = WooshModelPatcher(model, vram_size_gb=4.0, reload_fn=_reload)
        self._key = key
        return (self._model,)


NODE_CLASS_MAPPINGS_LOADERS = {
    "WooshLoadFlow": WooshLoadFlow,
}

NODE_DISPLAY_MAPPINGS_LOADERS = {
    "WooshLoadFlow": "Woosh Model Loader",
}
