"""Terracotta black-figure festival amphora on fluted marble plinth crowned with olive wreath."""
import sand3d as s3d

MARBLE = ("marble", "#E8E0D0")
CERAMIC = ("ceramic", "#B85A32")
LEAF = ("leaf", "#3C7A47")


def build():
    with s3d.facets(8):
        # Fluted marble plinth seated at z=0
        plinth_base = s3d.at(s3d.material(s3d.cylinder("marble_plinth_base", 440, 60), *MARBLE), z=0)
        plinth_col = s3d.at(s3d.material(s3d.cylinder("marble_plinth_column", 280, 220), *MARBLE), z=60)
        plinth_cap = s3d.at(s3d.material(s3d.cylinder("marble_plinth_cap", 400, 40), *MARBLE), z=280)

        # Twin-handled terracotta amphora vase (z=320..1020)
        vase_foot = s3d.at(s3d.material(s3d.cylinder("amphora_foot", 180, 60), *CERAMIC), z=320)
        vase_body = s3d.at(s3d.material(s3d.sphere("amphora_body", 420), *CERAMIC), z=380)
        vase_neck = s3d.at(s3d.material(s3d.cylinder("amphora_neck", 160, 220), *CERAMIC), z=780)
        vase_lip = s3d.at(s3d.material(s3d.cone("amphora_flared_lip", 160, 80, d2=260), *CERAMIC), z=1000)

        # Twin loop handles
        h_l = s3d.at(s3d.material(s3d.torus("amphora_handle_left", 140, 28), *CERAMIC), x=-210, z=820, ry=90)
        h_r = s3d.at(s3d.material(s3d.torus("amphora_handle_right", 140, 28), *CERAMIC), x=210, z=820, ry=90)

        # Olive wreath crown at z=1080..1180
        wreath_ring = s3d.at(s3d.material(s3d.torus("olive_wreath_crown", 240, 36), *LEAF), z=1100)
        leaves = []
        for i in range(6):
            import math
            ang = i * 60
            rad = 130
            lx = int(round(rad * math.cos(math.radians(ang))))
            ly = int(round(rad * math.sin(math.radians(ang))))
            leaves.append(s3d.at(s3d.material(s3d.box(f"olive_leaf_{i}", 44, 24, 24), *LEAF), x=lx, y=ly, z=1120, rz=ang))

    return s3d.assembly(
        "wf_greek_amphora_laurel_plinth",
        plinth_base, plinth_col, plinth_cap,
        vase_foot, vase_body, vase_neck, vase_lip,
        h_l, h_r,
        wreath_ring, *leaves,
    )
