"""Blacksmith Blade Cooling Rack 880x540x1240 mm seated at z=0: steel frame straddling an oak water trough, holding six freshly forged glowing sword blades."""
import sand3d as s3d

STEEL = ("steel", "#32363E")
OAK = ("oak", "#5E4028")
EMBER = ("light", "#FF6822")

W, D, H = 880, 540, 1240


def build():
    parts = []
    # Oak water trough (open box) at the front of the rack
    trough = s3d.at(s3d.material(s3d.box("water_trough", 820, 220, 180), *OAK), y=-160, z=0)
    trough = s3d.cut(trough, s3d.at(s3d.box("trough_cavity", 760, 160, 150), y=-160, z=30))
    parts.append(trough)
    # Steel uprights and crossbars
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 60, 60, H), *STEEL), x=sx * (W / 2 - 30), y=120, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_top", W, 50, 50), *STEEL), y=120, z=H - 50))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_mid", W, 50, 50), *STEEL), y=120, z=620))
    # Six freshly forged glowing blades resting in the trough
    for i in range(6):
        x = -300 + i * 120
        blade = s3d.at(s3d.material(s3d.box(f"blade_{i}", 40, 14, 760), *EMBER), x=x, y=-160, z=120)
        parts.append(blade)
        parts.append(s3d.at(s3d.material(s3d.box(f"guard_{i}", 90, 30, 20), *STEEL), x=x, y=-160, z=880))
    return s3d.assembly("weapon_rack_blacksmith_quench", *parts)
