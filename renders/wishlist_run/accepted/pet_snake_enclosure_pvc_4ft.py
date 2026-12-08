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
    outer_box = s3d.at(s3d.material(s3d.box("pvc_enclosure_box", 1200, 520, 480), *PVC), z=0)
    inner_cut = s3d.at(s3d.box("pvc_cavity_cut", 1140, 480, 440), z=20)
    front_cut = s3d.at(s3d.box("pvc_front_cut", 1120, 40, 400), y=-260, z=40)
    parts.append(s3d.cut(outer_box, inner_cut, front_cut))

    # Sliding glass front panes
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_left", 540, 12, 380), *GLASS), x=-280, y=-254, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_right", 540, 12, 380), *GLASS), x=280, y=-240, z=50))

    # Grapevine branch & rock hide
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("grapevine_branch", 36, 960), *BARK), x=-480, y=80, z=260, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("rock_hide", 220), *ROCK), x=-340, y=60, z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_dish", 180, 40), *WATER), x=360, y=60, z=20))

    return s3d.assembly("pet_snake_enclosure_pvc_4ft", *parts)
