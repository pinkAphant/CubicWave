"""Classic desert wooden-stave cylindrical water tower with iron hoops and conical roof (2200x2200x4850 mm)."""
import sand3d as s3d

PINE = ("pine", "#8C6D4A")
IRON = ("steel", "#4A4440")
ROOF = ("painted_metal", "#5E4636")


def build():
    parts = []
    # 4 heavy timber legs + cross beams
    for sx in (-680, 680):
        for sy in (-680, 680):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 155, 155, 2450), *PINE), x=sx, y=sy, z=0))
    for hz in (850, 1700):
        parts.append(s3d.at(s3d.material(s3d.box(f"bx_{hz}", 1520, 90, 110), *PINE), y=-680, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"bx2_{hz}", 1520, 90, 110), *PINE), y=680, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"by_{hz}", 90, 1520, 110), *PINE), x=-680, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"by2_{hz}", 90, 1520, 110), *PINE), x=680, z=hz))
    parts.append(s3d.at(s3d.material(s3d.box("tank_deck", 2050, 2050, 110), *PINE), z=2420))
    # Wooden stave cylinder + 4 iron tension hoops + conical roof
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stave_tank", 1780, 1620), *PINE), z=2530))
        for hz in (2680, 3050, 3450, 3920):
            parts.append(s3d.at(s3d.material(s3d.torus(f"hoop_{hz}", 1800, 28), *IRON), z=hz))
        parts.append(s3d.at(s3d.material(s3d.cone("roof", 2150, 680, d2=90), *ROOF), z=4140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("riser_pipe", 220, 2530), *IRON), z=0))
    asm = s3d.assembly("water_tower_wooden_stave", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
