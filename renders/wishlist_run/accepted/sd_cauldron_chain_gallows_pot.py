"""Hanging gallows cauldron rig with A-frame oak trestle and violet brew."""
import sand3d as s3d

OAK = ("oak", "#5A3B24")
STEEL = ("steel", "#2E3238")
POT = ("painted_metal", "#202328")
BREW = ("light", "#B84BFF")


def build():
    parts = []
    # A-frame oak timber trestle (820 x 480 x 1280)
    for side, sx in [("left", -370), ("right", 370)]:
        foot = s3d.at(s3d.material(s3d.box(f"trestle_foot_{side}", 80, 480, 60), *OAK), x=sx, y=0, z=0)
        post = s3d.at(s3d.material(s3d.box(f"trestle_post_{side}", 70, 70, 1220), *OAK), x=sx, y=0, z=60)
        parts.extend([foot, post])

    crossbeam = s3d.at(s3d.material(s3d.box("gallows_crossbeam", 820, 70, 70), *OAK), x=0, y=0, z=1210)
    parts.append(crossbeam)

    # Steel link hook
    hook = s3d.at(s3d.material(s3d.box("steel_hook", 24, 24, 120), *STEEL), x=0, y=0, z=1090)
    parts.append(hook)

    # Suspended cauldron (d=480, h=340) at z=750..1090
    with s3d.facets(10):
        pot_outer = s3d.at(s3d.material(s3d.cylinder("cauldron_body", 480, 340), *POT), x=0, y=0, z=750)
        pot_cav = s3d.at(s3d.cylinder("cauldron_cavity", 420, 300), x=0, y=0, z=800)
        cauldron = s3d.cut(pot_outer, pot_cav)
        brew = s3d.at(s3d.material(s3d.cylinder("violet_brew", 410, 180), *BREW), x=0, y=0, z=810)
        parts.extend([cauldron, brew])

    return s3d.assembly("sd_cauldron_chain_gallows_pot", *parts)
