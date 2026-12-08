"""moto_electric_cyber_scrambler — 780x2020x1080 mm boxy retro-futuristic electric scrambler.

Aluminium slab battery frame, round cyan halo headlamp, flat leather bench seat,
dual-sport rubber tires (s3d.facets(12)), and a real steering fork joint.
"""
import sand3d as s3d

ALU = ("aluminium", "#8a9298")
CYBER = ("painted_metal", "#23282d")
CYAN = ("light", "#48e8ff")
LEATHER = ("leather", "#3a2c24")
RUBBER = ("rubber", "#1e2024")
STEEL = ("steel", "#2e3238")

WHEEL_D = 520
AXLE_Z = WHEEL_D // 2


def wheel(name, x, y):
    with s3d.facets(12):
        tire = s3d.at(s3d.material(s3d.torus(f"{name}_tire", WHEEL_D - 60, 60), *RUBBER),
                      x=x - 45, y=y, z=AXLE_Z, ry=90)
        rim = s3d.at(s3d.material(s3d.cylinder(f"{name}_rim", 300, 90), *STEEL),
                     x=x - 45, y=y, z=AXLE_Z, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 120, 130), *ALU),
                     x=x - 65, y=y, z=AXLE_Z, ry=90)
    return s3d.group(name, tire, rim, hub)


def build():
    parts = []
    parts.append(wheel("wheel_front", 0, 640))
    parts.append(wheel("wheel_rear", 0, -640))

    # aluminium slab battery frame
    slab = s3d.at(s3d.material(s3d.box("battery_slab_frame", 220, 900, 260), *ALU),
                  x=0, y=40, z=240)
    parts.append(slab)

    # rear swingarm + seat post connecting slab to rear wheel
    parts.append(s3d.at(s3d.material(s3d.box("swingarm", 160, 560, 60), *STEEL),
                        x=0, y=-420, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("seat_post", 120, 120, 220), *STEEL),
                        x=0, y=-260, z=480))

    # flat leather bench seat
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 300, 620, 90), *LEATHER),
                        x=0, y=-180, z=690))

    # front fork legs + handlebar stem on the steering joint
    fork_l = s3d.at(s3d.material(s3d.box("fork_leg_l", 40, 60, 560), *STEEL),
                    x=-90, y=640, z=240)
    fork_r = s3d.at(s3d.material(s3d.box("fork_leg_r", 40, 60, 560), *STEEL),
                    x=90, y=640, z=240)
    stem = s3d.at(s3d.material(s3d.box("handlebar_stem", 60, 60, 260), *STEEL),
                  x=0, y=640, z=780)
    bar = s3d.at(s3d.material(s3d.box("handlebar", 620, 50, 50), *STEEL),
                 x=0, y=640, z=1030)
    grip_l = s3d.at(s3d.material(s3d.box("grip_l", 120, 60, 60), *RUBBER),
                    x=-330, y=640, z=1025)
    grip_r = s3d.at(s3d.material(s3d.box("grip_r", 120, 60, 60), *RUBBER),
                    x=330, y=640, z=1025)
    fork = s3d.group("steer_fork_group", fork_l, fork_r, stem, bar, grip_l, grip_r)
    s3d.joint("steer_fork", fork, on=s3d.bbox(slab, "+Z"),
              kind="revolute", axis="Z", range=(-40, 40))
    parts.append(fork)

    # round cyan halo headlamp
    with s3d.facets(12):
        lamp = s3d.at(s3d.material(s3d.cylinder("halo_lamp", 200, 120), *CYAN),
                      x=0, y=700, z=880, rx=90)
    parts.append(lamp)

    # rear fender blade
    parts.append(s3d.at(s3d.material(s3d.box("rear_fender", 200, 420, 40), *CYBER),
                        x=0, y=-640, z=560))
    return s3d.assembly("moto_electric_cyber_scrambler", *parts)
