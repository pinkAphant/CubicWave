"""Electric industrial arc smelter with power junction box and cooling fins 1040x920x1620 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#4C5C68")
IRON = ("steel", "#343940")
COPPER = ("copper", "#B87344")
ARC = ("light", "#66D9FF")
PANEL = ("plastic", "#22252A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1040, 920, 100), *IRON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("smelter_cab", 880, 780, 1180), *STEEL), z=100))
    for fy in (-260, -80, 100, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_l_{fy}", 60, 40, 880), *IRON), x=-470, y=fy, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_r_{fy}", 60, 40, 880), *IRON), x=470, y=fy, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("arc_window", 420, 40, 260), *ARC), y=-395, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 360, 90, 240), *PANEL), x=220, y=-420, z=280))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("electrode_1", 110, 340), *COPPER), x=-180, z=1280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("electrode_2", 110, 340), *COPPER), x=180, z=1280))
    return s3d.assembly("furnace_electric_arc", *parts)
