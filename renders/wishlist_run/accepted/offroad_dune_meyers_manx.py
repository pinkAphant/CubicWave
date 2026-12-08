"""Classic fiberglass-tub dune buggy with twin-hoop rollbar and wide tires."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E49A24")
CHROME = ("chrome", "#CFD6DC")
ALUM = ("aluminium", "#C4CCD2")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#2A2E34")
LEATHER = ("leather", "#5A3822")

WHEEL_D = 620
AXLE_Z = 310


def _wheel(tag, x, y):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, 240), *RUBBER),
                      x=x - 120, y=y, z=AXLE_Z, ry=90)
        rim = s3d.at(s3d.material(s3d.cylinder(f"{tag}_rim", 340, 256), *CHROME),
                     x=x - 128, y=y, z=AXLE_Z, ry=90)
    return [tire, rim]


def build():
    parts = []
    # Classic open-wheel tub chassis seated at z=0
    chassis = s3d.at(s3d.material(s3d.box("buggy_chassis", 1180, 2200, 180), *ORANGE), z=220)
    nose = s3d.at(s3d.material(s3d.wedge("buggy_nose", 1120, 620, 260), *ORANGE), y=-1320, z=260)
    parts.extend([chassis, nose])

    # Side tubs, bucket seat, and steering column
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"tub_side_{i}", 140, 1100, 320), *ORANGE), x=sx * 520, y=120, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("bucket_seat", 460, 460, 420), *LEATHER), y=240, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("seat_back", 460, 120, 480), *LEATHER), y=460, z=620))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("steer_col", 48, 420), *STEEL), y=-260, z=420, rx=-28))
        parts.append(s3d.at(s3d.material(s3d.torus("steer_wheel", 280, 32), *RUBBER), y=-360, z=780, rx=-28))

    # Exposed rear aluminium exhaust stinger
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stinger", 96, 480), *ALUM), x=420, y=1040, z=480, rx=90))

    # Chrome twin-hoop rollbar (spans full 1640 mm width)
    with s3d.facets(8):
        for i, hy in enumerate((680, -180)):
            for j, hx in enumerate((-780, 780)):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hoop_{i}_leg_{j}", 44, 720), *CHROME), x=hx, y=hy, z=400))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hoop_{i}_top", 44, 1600), *CHROME), x=-800, y=hy, z=1100, ry=90))

    # Wide rubber tires (spans full 3260 mm length)
    for tag, wx, wy in (("fl", -720, -920), ("fr", 720, -920), ("rl", -720, 920), ("rr", 720, 920)):
        parts.extend(_wheel(tag, wx, wy))

    return s3d.assembly("offroad_dune_meyers_manx", *parts)
