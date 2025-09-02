"""
ComfyUI Grover Nodes - Open Path Node
A custom node that allows opening file paths in the default system file explorer.
"""

import os
from .open_path_node import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

# Import our custom nodes
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]

# Web directory for frontend components
WEB_DIRECTORY = "./web"

print("🚀 Grover Nodes loaded: Open Path Node")
