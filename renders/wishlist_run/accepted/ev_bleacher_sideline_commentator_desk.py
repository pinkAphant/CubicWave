"""Stylized low-poly press-box broadcast desk with acoustic wings and monitor riser."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3A22")
STEEL = ("steel", "#2A2E34")
SCREEN = ("light", "#48E89E")
FABRIC = ("fabric", "#1E2228")


def build():
    parts = []
    # Press-box desk body seated at z=0
    desk_base = s3d.at(s3d.material(s3d.box("press_desk_base", 1800, 720, 920), *WALNUT), x=0, y=0, z=0)
    desk_top = s3d.at(s3d.material(s3d.box("press_desk_top", 1950, 880, 60), *WALNUT), x=0, y=0, z=920)
    parts.extend([desk_base, desk_top])

    # Acoustic side wings
    for side, wx in [("left", -940), ("right", 940)]:
        wing = s3d.at(s3d.material(s3d.box(f"acoustic_wing_{side}", 70, 680, 620), *FABRIC), x=wx, y=0, z=460)
        parts.append(wing)

    # Monitor riser + 2 broadcast screens
    riser = s3d.at(s3d.material(s3d.box("monitor_riser", 1100, 220, 140), *STEEL), x=0, y=220, z=980)
    parts.append(riser)
    for idx, mx in enumerate((-320, 320)):
        mon = s3d.at(s3d.material(s3d.box(f"broadcast_screen_{idx}", 480, 40, 320), *SCREEN), x=mx, y=220, z=1120)
        parts.append(mon)

    # 2 headset stands on desk top
    with s3d.facets(8):
        for idx, hx in enumerate((-680, 680)):
            stand = s3d.at(s3d.material(s3d.cylinder(f"headset_stand_{idx}", 36, 220), *STEEL), x=hx, y=-180, z=980)
            cap = s3d.at(s3d.material(s3d.sphere(f"headset_cap_{idx}", 110), *FABRIC), x=hx, y=-180, z=1160)
            parts.extend([stand, cap])

    return s3d.assembly("ev_bleacher_sideline_commentator_desk", *parts)
