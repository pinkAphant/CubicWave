"""Triple-bank color-coded coin-op newspaper dispenser cluster (1480x460x1180mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D62828")
ACCENT = ("painted_metal", "#0077B6")
TRIM = ("painted_metal", "#F4B400")
GLASS = ("glass", "#DFF0F5")
STEEL = ("steel", "#262A30")
PAPER = ("plastic", "#F2EFE9")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Three side-by-side color-coded newspaper honor boxes on steel rail
    parts.append(s3d.material(s3d.box("rail_base_1", 1460, 460, 60), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("ped_2", 180, 180, 320), *STEEL), x=-470, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("box_cab_3", 430, 380, 620), *BODY), x=-470, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("win_4", 340, 24, 340), *GLASS), x=-470, y=-192, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("papers_5", 300, 240, 220), *PAPER), x=-470, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("coin_top_6", 140, 130, 160), *STEEL), x=-370, y=-110, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("ped_7", 180, 180, 320), *STEEL), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("box_cab_8", 430, 380, 620), *ACCENT), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("win_9", 340, 24, 340), *GLASS), y=-192, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("papers_10", 300, 240, 220), *PAPER), z=430))
    parts.append(s3d.at(s3d.material(s3d.box("coin_top_11", 140, 130, 160), *STEEL), x=100, y=-110, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("ped_12", 180, 180, 320), *STEEL), x=470, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("box_cab_13", 430, 380, 620), *TRIM), x=470, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("win_14", 340, 24, 340), *GLASS), x=470, y=-192, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("papers_15", 300, 240, 220), *PAPER), x=470, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("coin_top_16", 140, 130, 160), *STEEL), x=570, y=-110, z=1000))
    return s3d.assembly("newsstand_triple_rack", *parts)
