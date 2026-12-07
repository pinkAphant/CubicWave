"""Sculpted amber-walnut violin and companion bow on display cradle (260x620x114mm)."""
import sand3d as s3d

WALNUT_BODY = ("walnut", "#9C5422")
WALNUT_DARK = ("walnut", "#231B16")
CRADLE_VELVET = ("velvet", "#7A222A")
BIRCH = ("birch", "#E2C99E")


def build():
    # Low walnut-and-burgundy velvet display cradle at z=0
    cradle_base = s3d.at(s3d.material(s3d.box("cradle_base", 260, 480, 26), *CRADLE_VELVET), x=0, y=-10, z=0)
    cradle_pad_b = s3d.at(s3d.material(s3d.box("cradle_pad_bot", 220, 60, 22), *CRADLE_VELVET), x=0, y=-210, z=26)
    cradle_pad_t = s3d.at(s3d.material(s3d.box("cradle_pad_top", 120, 60, 22), *CRADLE_VELVET), x=-20, y=190, z=26)

    # Hourglass violin body (x=-20)
    lower_bout = s3d.at(s3d.material(s3d.chamfer(s3d.box("violin_lower_bout", 210, 170, 44), 16), *WALNUT_BODY), x=-20, y=-135, z=42)
    waist = s3d.at(s3d.material(s3d.box("violin_waist", 120, 110, 42), *WALNUT_BODY), x=-20, y=-20, z=43)
    upper_bout = s3d.at(s3d.material(s3d.chamfer(s3d.box("violin_upper_bout", 170, 150, 44), 16), *WALNUT_BODY), x=-20, y=95, z=42)

    # Fingerboard, bridge, chinrest, tailpiece, neck, scroll + 4 pegs (top z=114)
    fingerboard = s3d.at(s3d.material(s3d.box("violin_fingerboard", 36, 260, 16), *WALNUT_DARK), x=-20, y=130, z=84)
    bridge = s3d.at(s3d.material(s3d.box("violin_bridge", 44, 12, 26), *BIRCH), x=-20, y=-40, z=84)
    chinrest = s3d.at(s3d.material(s3d.box("violin_chinrest", 76, 66, 22), *WALNUT_DARK), x=-62, y=-175, z=82)
    tailpiece = s3d.at(s3d.material(s3d.box("violin_tailpiece", 28, 110, 14), *WALNUT_DARK), x=-20, y=-140, z=84)
    neck = s3d.at(s3d.material(s3d.box("violin_neck", 28, 140, 28), *WALNUT_BODY), x=-20, y=220, z=56)
    scroll = s3d.at(s3d.material(s3d.box("violin_scroll", 44, 60, 56), *WALNUT_BODY), x=-20, y=280, z=58)

    # Parallel chunky 10mm birch bow resting in cradle side notch (620mm total Y)
    bow_stick = s3d.at(s3d.material(s3d.box("birch_bow_stick", 12, 620, 12), *BIRCH), x=112, y=0, z=26)
    bow_frog = s3d.at(s3d.material(s3d.box("bow_frog", 16, 44, 24), *WALNUT_DARK), x=112, y=-270, z=22)

    return s3d.assembly(
        "inst_violin_with_bow",
        cradle_base,
        cradle_pad_b,
        cradle_pad_t,
        lower_bout,
        waist,
        upper_bout,
        fingerboard,
        bridge,
        chinrest,
        tailpiece,
        neck,
        scroll,
        bow_stick,
        bow_frog,
    )
