"""Outdoor propane crawfish-boil aluminum pot & burner stand seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
ALUM = ("aluminium", "#C4CCD2")
BASKET = ("brushed_steel", "#8C969E")


def build():
    parts = []
    with s3d.facets(8):
        # 3-legged steel tripod burner stand (z=0..420)
        for i, (lx, ly) in enumerate([(-240, -240), (240, -240), (0, 280)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 420), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_ring", 360, 48), *STEEL), z=400))
        # 600 mm aluminium stockpot (z=448..860)
        parts.append(s3d.at(s3d.material(s3d.cylinder("stockpot_body", 600, 412), *ALUM), z=448))
        parts.append(s3d.at(s3d.material(s3d.tube("stockpot_rim", 620, 580, 24), *ALUM), z=836))
        # Strainer basket rim peeking over top
        parts.append(s3d.at(s3d.material(s3d.tube("strainer_basket", 540, 500, 120), *BASKET), z=740))
    asm = s3d.assembly("wf_carnival_mg_crawfish_cauldron", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
