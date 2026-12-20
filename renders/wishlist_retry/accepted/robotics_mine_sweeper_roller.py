"""Remote-controlled mine-sweeper flail-roller bot with front rotating drum."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
DRUM = ("steel", "#383C40")
FLAIL = ("brushed_steel", "#8C9298")
TRACK = ("rubber", "#222428")
LED = ("light", "#FFAA2B")


def build():
    parts = []
    # Low tracked chassis seated at z=0
    for side, tx in [("left", -340), ("right", 340)]:
        track = s3d.at(s3d.material(s3d.box(f"track_{side}", 140, 760, 240), *TRACK), x=tx, y=120, z=0)
        parts.append(track)

    chassis = s3d.at(s3d.material(s3d.box("sweeper_chassis", 540, 720, 260), *STEEL), y=120, z=220)
    sensor = s3d.at(s3d.material(s3d.box("sensor_head", 220, 180, 120), *DRUM), y=240, z=460)
    antenna = s3d.at(s3d.material(s3d.box("antenna_whip", 24, 24, 180), *FLAIL), x=180, y=380, z=400)
    beacon = s3d.at(s3d.material(s3d.box("amber_beacon", 80, 80, 40), *LED), x=-160, y=340, z=480)
    parts.extend([chassis, sensor, antenna, beacon])

    # Wide front rotating drum + blunt hammer flails
    with s3d.facets(16):
        drum = s3d.at(s3d.material(s3d.cylinder("front_flail_drum", 320, 920), *DRUM), x=-460, y=-340, z=160, ry=90)
        parts.append(drum)
        for i in range(6):
            flail = s3d.at(
                s3d.material(s3d.cylinder(f"drum_flail_{i}", 90, 120), *FLAIL),
                x=-380 + i * 152,
                y=-460,
                z=160,
                rx=90,
            )
            parts.append(flail)

    return s3d.assembly("robotics_mine_sweeper_roller", *parts)
