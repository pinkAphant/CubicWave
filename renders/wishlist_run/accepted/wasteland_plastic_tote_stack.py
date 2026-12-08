"""Stacked pair of heavy-duty interlocking flip-lid storage totes."""
import sand3d as s3d

BLACK = ("plastic", "#26282c")
YELLOW = ("plastic", "#d4a624")


def build():
    parts = []
    with s3d.facets(8):
        for idx, z0 in enumerate((0, 360)):
            parts.append(s3d.at(s3d.material(s3d.box(f"tote_bin_{idx}", 620, 440, 320), *BLACK), z=z0))
            parts.append(s3d.at(s3d.material(s3d.box(f"tote_lid_{idx}", 620, 440, 40), *YELLOW), z=z0 + 320))
    return s3d.assembly("wasteland_plastic_tote_stack", *parts)
