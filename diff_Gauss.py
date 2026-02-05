# Shim to satisfy LayerAvatar imports:
#   from diff_Gauss import GaussianRasterizationSettings, GaussianRasterizer
from diff_gaussian_rasterization import GaussianRasterizer, GaussianRasterizationSettings

__all__ = ["GaussianRasterizer", "GaussianRasterizationSettings"]
