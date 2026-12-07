"""Nested stack of 4 stainless rally-wheel trim beauty rings with center cap (410x410x210 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
BLACK = ("painted_metal", "#282A2E")


def build():
    parts = []
    with s3d.facets(24):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.tube(f"ring_{i}", 405, 325, 48), *CHROME), z=i * 44))
        parts.append(s3d.at(s3d.material(s3d.cone("center_cap", 165, 65, d2=110), *BLACK), z=145))
    asm = s3d.assembly("hubcap_stack_trim_rings", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
