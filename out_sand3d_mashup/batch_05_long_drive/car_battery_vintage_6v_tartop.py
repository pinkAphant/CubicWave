"""Vintage 6V tar-top Bakelite automotive battery with exposed lead inter-cell bars (245x180x220 mm)."""
import sand3d as s3d

BAKELITE = ("plastic", "#1B1918")
TAR = ("rubber", "#121212")
LEAD = ("steel", "#7D8288")
BRASS = ("brass", "#B58D3D")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("bakelite_box", 245, 180, 190), *BAKELITE))
    parts.append(s3d.at(s3d.material(s3d.box("tar_seal", 232, 168, 12), *TAR), z=185))
    # Three raised cell covers & exposed lead jumper bars between cells
    for cx in (-76, 0, 76):
        parts.append(s3d.at(s3d.material(s3d.box(f"cell_top_{cx}", 68, 155, 8), *BAKELITE), x=cx, z=194))
    parts.append(s3d.at(s3d.material(s3d.box("link_1", 76, 18, 12), *LEAD), x=-38, y=42, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("link_2", 76, 18, 12), *LEAD), x=38, y=-42, z=200))
    with s3d.facets(12):
        for cx in (-76, 0, 76):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vent_{cx}", 26, 16), *BAKELITE), x=cx, y=0, z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_l", 20, 26), *BRASS), x=-88, y=-54, z=196))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_r", 20, 26), *LEAD), x=88, y=54, z=196))
    asm = s3d.assembly("car_battery_vintage_6v_tartop", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
