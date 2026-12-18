"""4-foot PVC reptile enclosure with sliding glass doors and climbing branch."""
import sand3d as s3d

PVC = ("plastic", "#1E2024")
GLASS = ("glass", "#E6F4FA")
BARK = ("bark", "#5A3820")
ROCK = ("rock", "#7A746C")
WATER = ("water", "#48A8D8")


def build():
    parts = []
    # Hollowed PVC box (1200 x 520 x 480)
    outer = s3d.at(s3d.material(s3d.box("pvc_enclosure", 1200, 520, 480), *PVC), z=0)
    inner = s3d.at(s3d.box("pvc_cavity", 1140, 460, 440), z=24)
    front_cut = s3d.at(s3d.box("front_door_cut", 1120, 40, 420), x=0, y=-250, z=30)
    parts.append(s3d.cut(outer, inner, front_cut))

    # Twin sliding glass door panes
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_l", 540, 12, 410), *GLASS), x=-280, y=-252, z=30))
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_r", 540, 12, 410), *GLASS), x=280, y=-240, z=30))

    # Grapevine climbing branch & rock hide
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("grapevine_branch", 36, 680), *BARK), x=-320, y=120, z=220, ry=65))
        parts.append(s3d.at(s3d.material(s3d.sphere("rock_hide", 220), *ROCK), x=340, y=80, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_dish", 180, 48), *WATER), x=-380, y=-100, z=24))

    return s3d.assembly("pet_snake_enclosure_pvc_4ft", *parts)
