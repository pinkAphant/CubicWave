"""Wind-up chattering bone skull with hinged lower jaw and brass wind key."""
import sand3d as s3d

BONE = ("ceramic", "#EAE4D4")
DARK = ("ceramic", "#1E2024")
BRASS = ("brass", "#D4AA46")


def build():
    parts = []
    # Cranium dome seated at z=0 (hollowed at bottom)
    with s3d.facets(8):
        cranium = s3d.at(
            s3d.material(s3d.shell(s3d.sphere("cranium_dome", 64), 10), *BONE),
            z=0,
        )
        parts.append(cranium)

    # Recessed dark eye sockets
    for side, sx in [("left", -14), ("right", 14)]:
        socket = s3d.at(
            s3d.material(s3d.box(f"eye_socket_{side}", 16, 16, 16), *DARK),
            x=sx,
            y=-22,
            z=28,
        )
        parts.append(socket)

    # Nasal cavity
    nose = s3d.at(
        s3d.material(s3d.wedge("nasal_cavity", 10, 12, 12), *DARK),
        y=-26,
        z=20,
    )
    parts.append(nose)

    # Hinged lower jaw on revolute joint
    jaw_bar = s3d.at(
        s3d.material(s3d.box("lower_jaw_bar", 44, 34, 10), *BONE),
        y=-14,
        z=0,
    )
    teeth = s3d.at(
        s3d.material(s3d.box("jaw_teeth", 32, 10, 8), *BONE),
        y=-28,
        z=8,
    )
    jaw_group = s3d.group("lower_jaw_group", jaw_bar, teeth)
    parts.append(s3d.joint("skull_jaw_hinge", jaw_group, on=s3d.bbox(cranium, "-Y-Z"), kind="revolute", axis="X", range=(0, 35)))

    # Rear brass wind key
    with s3d.facets(6):
        key_shaft = s3d.at(
            s3d.material(s3d.cylinder("wind_key_shaft", 8, 16), *BRASS),
            y=26,
            z=32,
            rx=90,
        )
        key_bow = s3d.at(
            s3d.material(s3d.torus("wind_key_bow", 20, 6), *BRASS),
            y=40,
            z=32,
            rx=90,
        )
        parts.extend([key_shaft, key_bow])

    return s3d.assembly("windup_chattering_skull", *parts)
