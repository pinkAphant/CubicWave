"""Pierced-brass Moroccan 12-point star lantern with glowing warm light core."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
LIGHT = ("light", "#FFAA33")


def build():
    parts = []
    with s3d.facets(8):
        # Stepped brass base plinth seated at z=0
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base", 180, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base_crown", 140, 18), *BRASS), z=24))

        # Glowing warm light core inside
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_light_core", 110, 220), *LIGHT), z=42))

        # 12-point star cage: outer octagonal brass ribs + inner star spikes
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.box(f"cage_rib_{i}", 14, 14, 240), *BRASS), x=0, y=76, z=42, rz=i * 45))
        for i in range(12):
            parts.append(s3d.at(s3d.material(s3d.box(f"star_spike_{i}", 16, 16, 160), *BRASS), x=0, y=104, z=82, rz=i * 30))

        # Top brass cap and finial
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_cap", 180, 24), *BRASS), z=282))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_finial", 120, 120, d2=16), *BRASS), z=306))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_bead", 36), *BRASS), z=426))

    return s3d.assembly("wf_carnival_moroccan_star_lantern", *parts)
