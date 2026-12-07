"""Retro glossy crimson countertop microwave with chrome dial 480x380x290mm."""
import sand3d as s3d

W, D, H = 480, 380, 290
RED = ("glossy_plastic", "#B8352E")
GLASS = ("glass", "#1E242A")
TURNTABLE = ("glass", "#D6E7EC")
CHROME = ("chrome", "#CFD6DD")
DARK = ("plastic", "#3A4046")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx)


def build():
    p = []
    body = s3d.at(s3d.material(s3d.box("crimson_body", W, D, H), *RED), z=0)
    s3d.chamfer(body, 26, edges="all")
    body = s3d.cut(body, _b("cavity_cut", 310, 240, 210, DARK, x=-60, y=-90, z=50))
    p.append(body)
    with s3d.facets(14):
        plate = s3d.cylinder("turntable_disc", 240, 8)
        p.append(s3d.at(s3d.material(plate, *TURNTABLE), x=-60, z=54))
    # right-side chrome rotary timer dial + chunky start button (proud by <=2mm)
    with s3d.facets(12):
        dial = s3d.cylinder("rotary_timer_dial", 64, 30)
        p.append(s3d.at(s3d.material(dial, *CHROME), x=160, y=-162, z=180, rx=90))
    p.append(_b("start_button", 70, 30, 40, CHROME, x=160, y=-176, z=80))
    # left-hinged rounded-bezel dark glass door with vertical chrome pull
    door = []
    bezel = _b("door_bezel", 300, 30, 250, RED, x=-70, y=-160, z=20)
    s3d.chamfer(bezel, 24, edges="all")
    door.append(bezel)
    door.append(_b("door_glass", 236, 10, 190, GLASS, x=-70, y=-171, z=45))
    with s3d.facets(12):
        handle = s3d.cylinder("door_pull_handle", 20, 170)
        door.append(s3d.at(s3d.material(handle, *CHROME),
                           x=-190, y=-171, z=85))
    door = s3d.group("microwave_door_leaf", *door)
    s3d.joint("microwave_door", door, on=s3d.bbox(body, "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    return s3d.assembly("microwave_home_retro_red", *p, door)
