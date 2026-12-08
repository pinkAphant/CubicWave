"""Towable rotary-screw roadwork air compressor trailer seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
RUBBER = ("rubber", "#222426")
ORANGE = ("painted_metal", "#C65A24")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    # Trailer chassis frame (1380 x 2150 x 120 at z=220)
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", 1380, 2150, 120), *STEEL), z=220)
    parts.append(chassis)

    # Pneumatic tires at z=0 (d=440, rx=90 -> spans z=0..440, overlapping chassis)
    with s3d.facets(16):
        for side, sx in [("left", -620), ("right", 620)]:
            tire = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_tire_{side}", 440, 140), *RUBBER),
                x=sx,
                y=-180,
                z=220,
                ry=90,
            )
            parts.append(tire)

    # Tow A-frame drawbar + tongue jack at -Y
    drawbar = s3d.at(s3d.material(s3d.box("tow_drawbar", 80, 620, 80), *STEEL), y=-1320, z=260)
    jack = s3d.at(s3d.material(s3d.box("tongue_jack", 90, 90, 260), *STEEL), y=-1520, z=0)
    parts.extend([drawbar, jack])

    # Rounded orange clamshell hood (1240 x 1280 x 980 at z=340..1320)
    hood = s3d.at(s3d.material(s3d.box("compressor_hood", 1240, 1280, 980), *ORANGE), y=180, z=340)
    parts.append(hood)

    # Rear hose-reel drum + manifold valves on +Y
    with s3d.facets(16):
        reel = s3d.at(
            s3d.material(s3d.cylinder("hose_reel_drum", 420, 320), *RUBBER),
            x=-280,
            y=820,
            z=760,
            ry=90,
        )
        parts.append(reel)

    for i, vx in enumerate((120, 280, 440)):
        valve = s3d.at(
            s3d.material(s3d.cylinder(f"manifold_valve_{i}", 64, 140), *BRASS),
            x=vx,
            y=820,
            z=680,
        )
        parts.append(valve)

    return s3d.assembly("generator_air_compressor_tow", *parts)
