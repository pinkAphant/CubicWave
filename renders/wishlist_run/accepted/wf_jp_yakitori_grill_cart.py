"""Japanese street yakitori charcoal grill cart with glowing coals and lantern (1350x740x1950 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
DARK = ("steel", "#2A2E34")
COAL = ("light", "#FF551A")
LANTERN = ("light", "#FFE296")
WOOD = ("oak", "#8A5A32")


def build():
    parts = []
    # Four casters at z=0..90
    for sx in (-580, 580):
        for sy in (-280, 280):
            with s3d.facets(8):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 90, 44), *DARK), x=sx, y=sy, z=0))

    # Cart body z=90..880
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 1350, 740, 790), *STEEL), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1370, 760, 40), *DARK), z=880))

    # Recessed glowing binchotan coal bed + grill grate bars
    parts.append(s3d.at(s3d.material(s3d.box("coal_bed", 620, 320, 60), *COAL), x=-220, y=-40, z=920))
    for gx in range(-500, 80, 80):
        parts.append(s3d.at(s3d.material(s3d.box(f"grate_{gx}", 16, 320, 16), *DARK), x=gx, y=-40, z=980))

    # Skewer rack + hanging paper lantern on side post
    parts.append(s3d.at(s3d.material(s3d.box("lantern_post", 44, 44, 1020), *WOOD), x=560, y=260, z=920))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("paper_lantern", 220, 280), *LANTERN), x=560, y=260, z=1670))

    return s3d.assembly("wf_jp_yakitori_grill_cart", *parts)
