"""Floor-standing party fog machine with rear tank, handle, and brass nozzle."""
import sand3d as s3d

METAL = ("painted_metal", "#2C3238")
TANK = ("plastic", "#D4EEF4")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    # Main metal chassis (240 x 280 x 160 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("fog_chassis", 240, 280, 160), *METAL), z=0)
    parts.append(chassis)

    # Rear translucent fluid tank (200 x 120 x 140 at y=+150, z=10)
    tank = s3d.at(s3d.material(s3d.box("rear_fluid_tank", 200, 120, 140), *TANK), y=150, z=10)
    parts.append(tank)

    # Top carry handle (160 x 24 x 60 at z=160)
    handle = s3d.at(s3d.material(s3d.box("carry_handle", 160, 24, 60), *METAL), y=-40, z=160)
    parts.append(handle)

    # Brass nozzle protruding from front (-Y)
    with s3d.facets(8):
        nozzle = s3d.at(s3d.material(s3d.cylinder("brass_nozzle", 48, 60), *BRASS), y=-140, z=80, rx=90)
        parts.append(nozzle)

    return s3d.assembly("club_fog_machine", *parts)
