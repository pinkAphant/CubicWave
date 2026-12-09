"""Glowing Mana Vial Trough 640x320x440 mm seated at z=0: steel cooling tray cradling eight angled glass mana ampoules glowing blue."""
import sand3d as s3d

STEEL = ("steel", "#2e3440")
GLASS = ("glass", "#cceeff")
GLOW = ("light", "#38c8ff")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("trough_tray", 640, 320, 120), *STEEL), z=0)
    parts.append(tray)
    for i, (x, y) in enumerate(((-220, -80), (-220, 80), (-73, -80), (-73, 80),
                                (73, -80), (73, 80), (220, -80), (220, 80))):
        with s3d.facets(8):
            vial = s3d.at(s3d.material(s3d.cylinder(f"mana_vial_{i}", 56, 220), *GLASS),
                          x=x, y=y, z=120)
            parts.append(vial)
            core = s3d.at(s3d.material(s3d.cylinder(f"mana_core_{i}", 34, 120), *GLOW),
                          x=x, y=y, z=140)
            parts.append(core)
    return s3d.assembly("alchemy_rack_mana_trough", *parts)
