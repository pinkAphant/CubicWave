"""Half-cut 55-gallon oil drum roadside BBQ grill on 4 steel legs with grate bars (940x620x920 mm)."""
import sand3d as s3d

DRUM_BLK = ("steel", "#2D3034")
RUST = ("steel", "#6E4026")
GRATE = ("brushed_steel", "#8C9298")


def build():
    parts = []
    # 4 splayed angle-iron legs
    for sx in (-360, 360):
        for sy in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 38, 38, 760), *RUST), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 740, 480, 22), *RUST), z=240))
    # Cut-in-half horizontal oil drum firebox
    with s3d.facets(22):
        full_drum = s3d.at(s3d.material(s3d.cylinder("firebox", 572, 875), *DRUM_BLK), x=-438, z=820, ry=90)
    top_cut = s3d.at(s3d.box("half_cut", 920, 640, 340), z=820)
    parts.append(s3d.cut(full_drum, top_cut))
    # Cooking grate bars across top
    for gy in range(-220, 221, 55):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_{gy}", 840, 14, 14), *GRATE), y=gy, z=820))
    # Side wooden/steel handle
    parts.append(s3d.at(s3d.material(s3d.box("handle", 70, 260, 26), *RUST), x=465, z=800))
    asm = s3d.assembly("oil_drum_bbq_grill", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
