"""
SevenLabs 3D — Japanese & Kumiko Craft Textures Pack v1.0.0
36 seamless 2048x2048 (2K) FDM-tuned heightmap textures for OrcaSlicer 2.5+ Resource Textures.
100% offline, zero external dependencies, Low-risk.
"""
import os

try:
    import orca
except ImportError:
    orca = None

PLUGIN_NAME = "Japanese & Kumiko Craft Textures Pack"
PLUGIN_VERSION = "1.0.0"
PLUGIN_AUTHOR = "sevenlabs3d"

_ResTexBase = (
    orca.resource_texture.ResourceTexturePluginCapabilityBase
    if (orca and hasattr(orca, "resource_texture") and hasattr(orca.resource_texture, "ResourceTexturePluginCapabilityBase"))
    else object
)
_PluginBase = orca.base if (orca and hasattr(orca, "base")) else object


class JapaneseKumikoTexturesCapability(_ResTexBase):
    def get_name(self) -> str:
        return PLUGIN_NAME

    def get_texture_dir(self) -> str:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "textures")


if orca and hasattr(orca, "plugin") and hasattr(orca, "base"):
    @orca.plugin
    class SevenLabsJapaneseKumikoTexturesPlugin(_PluginBase):
        def register_capabilities(self) -> None:
            orca.register_capability(JapaneseKumikoTexturesCapability)
