"""5-gallon red plastic gasoline can with top carry handle and flexible pour nozzle."""
import sand3d as s3d

RED = ("plastic", "#C82824")
YELLOW = ("plastic", "#E4B424")
BLACK = ("plastic", "#222428")


def build():
    parts = []
    # Stepped tank body (240 x 180 x 280)
    tank = s3d.at(s3d.material(s3d.box("gas_can_tank", 240, 180, 280), *RED), z=0)
    parts.append(tank)

    # Top carry handle (z = 280..340)
    for side, hx in [("left", -85), ("right", 85)]:
        post = s3d.at(s3d.material(s3d.box(f"handle_post_{side}", 24, 36, 60), *RED), x=hx, z=280)
        parts.append(post)
    grip = s3d.at(s3d.material(s3d.box("handle_grip", 200, 36, 24), *RED), z=336)
    parts.append(grip)

    # Rear vent cap
    with s3d.facets(8):
        vent = s3d.at(s3d.material(s3d.cylinder("rear_vent_cap", 36, 24), *BLACK), x=75, y=90, z=220, rx=90)
        parts.append(vent)

        # Yellow flexible pour nozzle on front-right (-Y)
        nozzle_base = s3d.at(s3d.material(s3d.cylinder("nozzle_base", 44, 48), *YELLOW), x=75, y=-90, z=220, rx=90)
        nozzle_tip = s3d.at(s3d.material(s3d.cone("nozzle_spout", 36, 140, d2=18), *YELLOW), x=75, y=-138, z=220, rx=90)
        parts.extend([nozzle_base, nozzle_tip])

    return s3d.assembly("longdrive_plastic_gas_can_spout", *parts)
