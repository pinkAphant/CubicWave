"""Silver-trimmed gothic vampire casket with cross-ribbed lid."""
import sand3d as s3d

DARK = ("painted_metal", "#1E2024")
SILVER = ("chrome", "#C2CCD4")


def build():
    parts = []
    for sx in (-340, 340):
        for sy in (-780, 0, 780):
            rail = s3d.at(s3d.box(f"carrying_rail_{sx}_{sy}", 80, 120, 24), x=sx, y=sy, z=0)
            parts.append(s3d.material(rail, *SILVER))

    # Matte coffin box (760 x 1980 x 360)
    box_outer = s3d.at(s3d.box("coffin_box", 760, 1980, 360), z=24)
    box_cav = s3d.at(s3d.box("coffin_cavity", 660, 1880, 300), z=84)
    box = s3d.cut(box_outer, box_cav)
    parts.append(s3d.material(box, *DARK))

    # Silver edge moldings at z=384..404
    trim_outer = s3d.at(s3d.box("trim_outer", 760, 1980, 20), z=384)
    trim_inner = s3d.at(s3d.box("trim_inner", 680, 1900, 40), z=374)
    trim = s3d.cut(trim_outer, trim_inner)
    parts.append(s3d.material(trim, *SILVER))

    # Raised lid (z=404..520) + cross ribs (z=520..560)
    lid = s3d.at(s3d.box("coffin_lid", 720, 1940, 116), z=404)
    parts.append(s3d.material(lid, *DARK))
    rib_v = s3d.at(s3d.box("cross_rib_v", 60, 340, 40), z=520)
    rib_h = s3d.at(s3d.box("cross_rib_h", 320, 60, 40), z=520)
    parts.extend([s3d.material(rib_v, *SILVER), s3d.material(rib_h, *SILVER)])

    return s3d.assembly("sd_vampire_coffin_ornate_silver_trim", *parts)
