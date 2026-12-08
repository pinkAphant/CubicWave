"""Emerald-green neon shamrock wall sign with painted metal backing plate."""
import sand3d as s3d

METAL = ("painted_metal", "#1B1D22")
NEON = ("light", "#22E05A")


def build():
    parts = []
    # Painted metal backing plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("backing_plate", 680, 24, 680), *METAL), y=28, z=0))

    # Glowing three-leaf neon shamrock tube (3 lobes + 1 stem)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_lobe_l", 260), *NEON), x=-140, y=-12, z=260))
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_lobe_r", 260), *NEON), x=140, y=-12, z=260))
        parts.append(s3d.at(s3d.material(s3d.sphere("neon_lobe_t", 260), *NEON), x=0, y=-12, z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_stem", 48, 220), *NEON), x=0, y=-12, z=0))

    return s3d.assembly("wf_euro_stpat_shamrock_neon", *parts)
