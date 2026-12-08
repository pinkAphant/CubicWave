"""Insulated street tamale steamer cart with twin steamer pots and striped umbrella."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
ALU = ("aluminium", "#D6DCE0")
RED = ("painted_metal", "#C9342C")
WHITE = ("painted_metal", "#F2EFE8")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # Four rubber wheels at z=0
    with s3d.facets(8):
        for wx in (-520, 520):
            for wy in (-280, 280):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 140, 48), *RUBBER), x=wx, y=wy, z=70, rx=90))

    # Brushed steel insulated box cart body (1250 x 560 x 720 at z=140)
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 1250, 560, 720), *STEEL), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("cart_top_rim", 1270, 580, 36), *ALU), z=860))

    # Two tall aluminium steamer pots on top
    with s3d.facets(10):
        for px in (-320, 0):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"steamer_pot_{px}", 280, 260), *ALU), x=px, y=0, z=896))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"steamer_lid_{px}", 290, 24), *ALU), x=px, y=0, z=1156))

    # Striped red-and-white street vendor umbrella on pole
    parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_pole", 36, 560), *STEEL), x=420, y=0, z=896))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_canopy", 620, 180, d2=60), *RED), x=420, y=0, z=1300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_cap", 80, 40), *WHITE), x=420, y=0, z=1440))

    return s3d.assembly("wf_ddlm_tamale_steamer_cart", *parts)
