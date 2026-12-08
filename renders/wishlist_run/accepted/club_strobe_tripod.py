"""Collapsible steel tripod lighting stand topped with a vented strobe unit and xenon tube."""
import sand3d as s3d

STEEL = ("steel", "#363B40")
HOUSING = ("painted_metal", "#24282E")
XENON = ("light", "#E8F4FF")


def build():
    parts = []
    with s3d.facets(8):
        # Three splayed steel tripod legs seated at z=0
        for i, (lx, ly) in enumerate(((-290, -170), (290, -170), (0, 320))):
            leg = s3d.material(s3d.box(f"tripod_leg_{i}", 36, 36, 620), *STEEL)
            parts.append(s3d.at(leg, x=lx, y=ly, z=0))
        # Central riser column
        riser = s3d.material(s3d.cylinder("center_riser", 44, 720), *STEEL)
        parts.append(s3d.at(riser, z=580))
        # Top yoke bracket
        yoke = s3d.material(s3d.box("strobe_yoke", 220, 44, 180), *STEEL)
        parts.append(s3d.at(yoke, z=1220))

    # Vented strobe housing (hollowed cavity)
    housing_outer = s3d.material(s3d.box("strobe_housing", 680, 140, 260), *HOUSING)
    housing_cut = s3d.at(s3d.box("strobe_cavity", 620, 120, 200), y=-20, z=30)
    housing = s3d.cut(housing_outer, housing_cut)
    parts.append(s3d.at(housing, z=1220))

    # Glowing xenon tube inside the cavity
    with s3d.facets(8):
        xenon = s3d.material(s3d.cylinder("xenon_tube", 48, 580), *XENON)
        parts.append(s3d.at(xenon, ry=90, y=-10, z=1350))

    return s3d.assembly("club_strobe_tripod", *parts)
