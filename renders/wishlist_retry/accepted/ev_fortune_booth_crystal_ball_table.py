"""Stylized low-poly crystal ball fortune booth table (820x820x920 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
VELVET = ("velvet", "#481858")
GLASS = ("glass", "#B8E8FF")
BRASS = ("brass", "#D4A83A")


def build():
    parts = []
    with s3d.facets(12):
        # Turned walnut tripod table (820x820x780)
        for i, (lx, ly) in enumerate(((0, -280), (-242, 140), (242, 140))):
            leg = s3d.at(s3d.material(s3d.cylinder(f"table_leg_{i}", 48, 740), *WALNUT), x=lx, y=ly, z=0)
            parts.append(leg)
        skirt = s3d.at(s3d.material(s3d.cylinder("table_skirt", 680, 40), *WALNUT), z=740)
        top = s3d.at(s3d.material(s3d.cylinder("table_top", 820, 36), *WALNUT), z=780)
        parts.extend([skirt, top])

        # Velvet fringed cloth draped over the top
        cloth = s3d.at(s3d.material(s3d.cylinder("velvet_cloth", 760, 16), *VELVET), z=816)
        parts.append(cloth)

        # Brass claw stand + glowing crystal sphere (top at z=920)
        with s3d.facets(8):
            claw = s3d.at(s3d.material(s3d.cone("claw_stand", 120, 40, d2=60), *BRASS), z=832)
            sphere = s3d.at(s3d.material(s3d.sphere("crystal_sphere", 120), *GLASS), z=800)
            parts.extend([claw, sphere])

    return s3d.assembly("ev_fortune_booth_crystal_ball_table", *parts)
