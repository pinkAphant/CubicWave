"""Japanese street taiyaki fish-shaped waffle booth with hinged clam-shell molds."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
STEEL = ("steel", "#383D42")
BRASS = ("brass", "#D8A84E")
PASTRY = ("oak", "#C88A42")
SIGN = ("painted_metal", "#B83228")


def build():
    parts = []
    # Oak counter base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("counter_base", 1300, 780, 880), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1300, 780, 40), *OAK), z=880))

    # Twin hinged steel clam-shell waffle molds on counter
    with s3d.facets(8):
        for idx, mx in enumerate((-340, 0, 340)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"mold_base_{idx}", 220, 48), *STEEL), x=mx, y=-120, z=920))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"mold_lid_{idx}", 220, 48), *BRASS), x=mx, y=-120, z=968))

    # Warm pastry display tray
    parts.append(s3d.at(s3d.material(s3d.box("pastry_tray", 420, 260, 36), *PASTRY), x=380, y=140, z=920))
    with s3d.facets(6):
        for idx, px in enumerate((260, 380, 500)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"taiyaki_{idx}", 90), *PASTRY), x=px, y=140, z=956))

    # Overhead booth canopy frame + signboard reaching z=2050
    for px in (-610, 610):
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_post_{px}", 60, 60, 1130), *OAK), x=px, y=320, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1300, 780, 60), *OAK), z=2050 - 60))
    parts.append(s3d.at(s3d.material(s3d.box("booth_signboard", 960, 40, 220), *SIGN), y=-370, z=1800))

    return s3d.assembly("wf_jp_taiyaki_waffle_stand", *parts)
