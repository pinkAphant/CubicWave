"""Vintage 1950s soda-fountain dispenser shaped like a faceted watermelon barrel on a chrome pedestal with brass taps and glowing dome."""
import sand3d as s3d

CHROME = ("chrome", "#C8CFD6")
RIND_DARK = ("painted_metal", "#1F5E2E")
RIND_LIGHT = ("painted_metal", "#7BC45A")
FLESH_RED = ("painted_metal", "#E83B4E")
BRASS = ("brass", "#D8A84E")
LIGHT = ("light", "#FFF0C8")


def build():
    parts = []
    with s3d.facets(12):
        foot = s3d.at(s3d.material(s3d.cylinder("fountain_pedestal_foot", 320, 32), *CHROME), z=0)
        drip_outer = s3d.at(s3d.material(s3d.box("drip_tray_outer", 360, 220, 54), *CHROME), y=-100, z=26)
        drip_cut = s3d.at(s3d.box("drip_tray_cavity", 320, 180, 32), y=-100, z=48)
        parts.extend([foot, s3d.cut(drip_outer, drip_cut)])

        neck = s3d.at(s3d.material(s3d.cylinder("pedestal_column", 120, 140), *CHROME), y=30, z=32)
        barrel_bot = s3d.at(s3d.material(s3d.cone("melon_barrel_lower", 220, 140, d2=320), *RIND_DARK), y=30, z=172)
        barrel_mid = s3d.at(s3d.material(s3d.cylinder("melon_barrel_mid", 320, 160), *FLESH_RED), y=30, z=312)
        barrel_top = s3d.at(s3d.material(s3d.cone("melon_barrel_upper", 320, 110, d2=200), *RIND_LIGHT), y=30, z=472)
        cap_ring = s3d.at(s3d.material(s3d.cylinder("brass_cap_ring", 210, 26), *BRASS), y=30, z=582)
        dome = s3d.at(s3d.material(s3d.dome("glowing_melon_dome", 160, 84), *LIGHT), y=30, z=608)
        parts.extend([neck, barrel_bot, barrel_mid, barrel_top, cap_ring, dome])

    for i, tx in enumerate([-70, 70]):
        spout_arm = s3d.at(s3d.material(s3d.box(f"tap_arm_{i}", 26, 90, 26), *BRASS), x=tx, y=-150, z=360)
        spout_tip = s3d.at(s3d.material(s3d.box(f"tap_nozzle_{i}", 22, 22, 48), *BRASS), x=tx, y=-184, z=312)
        tap_lever = s3d.at(s3d.material(s3d.box(f"tap_lever_{i}", 18, 24, 68), *FLESH_RED), x=tx, y=-184, z=386)
        parts.extend([spout_arm, spout_tip, tap_lever])

    return s3d.assembly("wml_soda_fountain", *parts)
