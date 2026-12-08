"""utility_manual_pallet_jack — 680x1540x1220 mm hydraulic hand pallet jack seated at z=0.

Twin low-profile painted_metal (#d89a24) steel forks with load rollers, central
hydraulic pump cylinder, and an upright steel (#26282c) loop handle on a
revolute tiller_steer joint (axis Z, range (0, 90)).
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#d89a24")
STEEL = ("steel", "#26282c")
RUBBER = ("rubber", "#1d1f22")

FORK_L, FORK_W, FORK_H = 1150, 170, 90
FORK_X = 225


def build():
    parts = []
    # twin forks with load rollers
    for sx, tag in ((-1, "l"), (1, "r")):
        fork = s3d.at(s3d.material(s3d.box(f"fork_{tag}", FORK_W, FORK_L, FORK_H), *ORANGE),
                      x=sx * FORK_X, y=-195, z=0)
        parts.append(fork)
        for i, ry in enumerate((-620, -100, 300)):
            with s3d.facets(8):
                roller = s3d.at(s3d.material(s3d.cylinder(f"load_roller_{tag}_{i}", 60, 120), *RUBBER),
                               x=sx * FORK_X - 60, y=ry, z=30, ry=90)
                parts.append(roller)

    # central hydraulic pump cylinder + ram
    with s3d.facets(10):
        pump = s3d.at(s3d.material(s3d.cylinder("pump_cylinder", 150, 320), *ORANGE),
                      y=430, z=90)
        ram = s3d.at(s3d.material(s3d.cylinder("pump_ram", 90, 120), *STEEL),
                     y=430, z=410)
        parts += [pump, ram]

    # upright loop handle on revolute tiller_steer
    with s3d.facets(10):
        post = s3d.at(s3d.material(s3d.cylinder("tiller_post", 44, 1000), *STEEL),
                      y=430, z=120)
        grip = s3d.at(s3d.material(s3d.cylinder("tiller_grip", 40, 560), *STEEL),
                      y=150, z=1120, rx=90)
        cross = s3d.at(s3d.material(s3d.cylinder("tiller_crossbar", 36, 300), *STEEL),
                       x=-150, y=430, z=1120, ry=90)
    tiller = s3d.group("tiller_leaf", post, grip, cross)
    s3d.joint("tiller_steer", tiller, on=s3d.bbox(pump, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))
    parts.append(tiller)

    return s3d.assembly("utility_manual_pallet_jack", *parts)
