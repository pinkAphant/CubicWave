"""Twin-barrel rainwater harvesting rig with shared catch trough 1840x1080x1780 mm."""
import sand3d as s3d

TANK = ("plastic", "#36688C")
TROUGH = ("painted_metal", "#747E86")
FRAME = ("steel", "#3E4348")
PIPE = ("copper", "#B46E3E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_skid", 1840, 1080, 100), *FRAME), z=0))
    with s3d.facets(12):
        for sx in (-460, 460):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_{sx}", 680, 1020), *TANK), x=sx, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("trough_l", 1760, 520, 44), *TROUGH), y=-220, z=1380, rx=22))
    parts.append(s3d.at(s3d.material(s3d.box("trough_r", 1760, 520, 44), *TROUGH), y=220, z=1380, rx=-22))
    parts.append(s3d.at(s3d.material(s3d.box("bridge_pipe", 960, 60, 60), *PIPE), z=1140))
    return s3d.assembly("water_twin_tank", *parts)
