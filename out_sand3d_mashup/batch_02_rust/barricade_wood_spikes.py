"""Classic Rust wooden spike barricade with crossed A-frame logs 1840x1080x1260 mm."""
import sand3d as s3d

LOG = ("bark", "#6E5238")
TIP = ("pine", "#B8905E")
ROPE = ("fabric", "#8C7858")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ground_skid_f", 1840, 120, 48), *LOG), y=-340, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ground_skid_b", 1840, 120, 48), *LOG), y=340, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("spine_beam", 1840, 160, 160), *LOG), z=420))
    with s3d.facets(8):
        for sx in range(-700, 780, 340):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spike_a_{sx}", 110, 1140), *LOG), x=sx, y=-340, z=36, rx=-34))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spike_b_{sx}", 110, 1140), *LOG), x=sx, y=340, z=36, rx=34))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tip_a_{sx}", 110, 260, d2=16), *TIP), x=sx, y=280, z=980, rx=-34))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tip_b_{sx}", 110, 260, d2=16), *TIP), x=sx, y=-280, z=980, rx=34))
    return s3d.assembly("barricade_wood_spikes", *parts)
