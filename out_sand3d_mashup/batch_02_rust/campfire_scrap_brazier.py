"""Tall welded steel basket brazier stand for base courtyard lighting 680x680x1280 mm."""
import sand3d as s3d

IRON = ("steel", "#3B4046")
RUST = ("painted_metal", "#7E442C")
EMBER = ("light", "#FF6C22")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 620, 620, 60), *IRON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stem", 120, 120, 680), *IRON), z=60))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("basket", 360, 460, d2=660), *RUST), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coal_glow", 540, 140), *EMBER), z=1100))
    return s3d.assembly("campfire_scrap_brazier", *parts)
