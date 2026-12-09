"""Pierced sandstone Mughal jali lattice screen seated at z=0."""
import sand3d as s3d

MARBLE = ("marble", "#D6C3A5")


def build():
    parts = []
    # Carved marble frame (1200 x 160 x 1850)
    parts.append(s3d.at(s3d.material(s3d.box("frame_l", 120, 160, 1850), *MARBLE), x=-540, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_r", 120, 160, 1850), *MARBLE), x=540, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_b", 960, 160, 120), *MARBLE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_t", 960, 160, 120), *MARBLE), z=1730))

    # Geometric star-lattice cutouts (vertical and horizontal bars)
    for lx in (-320, -160, 0, 160, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"lat_v_{lx}", 36, 48, 1610), *MARBLE), x=lx, z=120))
    for lz in (320, 640, 960, 1280, 1560):
        parts.append(s3d.at(s3d.material(s3d.box(f"lat_h_{lz}", 960, 36, 36), *MARBLE), z=lz))

    return s3d.assembly("wf_holi_sandstone_jali_screen", *parts)
