"""Stylized low-poly 6-foot folding tailgate banquet table with cooler (1850x780x760 mm)."""
import sand3d as s3d

PLASTIC = ("plastic", "#E4E8EC")
STEEL = ("steel", "#454B52")
CLOTH = ("fabric", "#1F4E79")
COOLER = ("plastic", "#2A9D8F")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # 6-foot folding banquet tabletop at z=720..760
    parts.append(s3d.at(s3d.material(s3d.box("banquet_tabletop", 1850, 780, 40), *PLASTIC), z=720))
    # Draped team cloth skirt along front edge
    parts.append(s3d.at(s3d.material(s3d.box("team_cloth_skirt", 1830, 18, 220), *CLOTH), y=-396, z=500))
    # Steel wishbone folding legs
    with s3d.facets(8):
        for sx in (-780, 780):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_post_{sx}", 36, 720), *STEEL), x=sx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_foot_{sx}", 44, 24), *RUBBER), x=sx, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_brace_{sx}", 24, 620, 24), *STEEL), x=sx, z=320))
    # Cooler box tucked underneath
    parts.append(s3d.at(s3d.material(s3d.box("tailgate_cooler", 560, 360, 320), *COOLER), x=320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cooler_lid", 570, 370, 36), *PLASTIC), x=320, z=320))
    return s3d.assembly("ev_concession_cart_tailgate_canopy_table", *parts)
