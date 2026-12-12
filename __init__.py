"""Woosh ComfyUI Custom Nodes — Sound Effect Foundation Model by Sony AI."""

import logging
import os
import sys

# Add bundled Woosh package to Python path (no pip install needed)
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "Woosh"))

import folder_paths
from .nodes.model_paths import (
    DEFAULT_MMAUDIO_FOLDER,
    DEFAULT_WOOSH_FOLDER,
    list_woosh_model_names,
)

# Register model folder so ComfyUI finds Woosh checkpoints
WOOSH_FOLDER = DEFAULT_WOOSH_FOLDER
MMAUDIO_FOLDER = DEFAULT_MMAUDIO_FOLDER
folder_paths.add_model_folder_path("woosh", WOOSH_FOLDER)
folder_paths.add_model_folder_path("mmaudio", MMAUDIO_FOLDER)

logging.getLogger("woosh").setLevel(logging.WARNING)


def get_woosh_model_names():
    """List Woosh checkpoint folders from every registered ComfyUI model path."""
    return list_woosh_model_names()


# Import all node mappings
from .nodes.loaders import (
    NODE_CLASS_MAPPINGS_LOADERS,
    NODE_DISPLAY_MAPPINGS_LOADERS,
)
from .nodes.samplers import (
    NODE_CLASS_MAPPINGS_SAMPLERS,
    NODE_DISPLAY_MAPPINGS_SAMPLERS,
)
from .nodes.video import (
    NODE_CLASS_MAPPINGS_VIDEO,
    NODE_DISPLAY_MAPPINGS_VIDEO,
)
from .nodes.utils import (
    NODE_CLASS_MAPPINGS_UTILS,
    NODE_DISPLAY_MAPPINGS_UTILS,
)

NODE_CLASS_MAPPINGS = {
    **NODE_CLASS_MAPPINGS_LOADERS,
    **NODE_CLASS_MAPPINGS_SAMPLERS,
    **NODE_CLASS_MAPPINGS_VIDEO,
    **NODE_CLASS_MAPPINGS_UTILS,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    **NODE_DISPLAY_MAPPINGS_LOADERS,
    **NODE_DISPLAY_MAPPINGS_SAMPLERS,
    **NODE_DISPLAY_MAPPINGS_VIDEO,
    **NODE_DISPLAY_MAPPINGS_UTILS,
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "get_woosh_model_names"]
