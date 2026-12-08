"""Stylized low-poly red teardrop dodgem bumper car with rubber ring and 2150 mm trolley pole."""
import sand3d as s3d

RED = ("painted_metal", "#E03228")
RUBBER = ("rubber", "#1C1E22")
STEEL = ("steel", "#C8D0D8")
DARK = ("painted_metal", "#22252A")
SEAT = ("leather", "#2A2D32")

W, D, H = 1180, 1920, 2150


def build():
    parts = []
    # Thick rubber bumper ring at z=0..180
    with s3d.facets(12):
        bumper_outer = s3d.at(s3d.cylinder("bumper_ring", 1180, 180), z=0)
        bumper_inner = s3d.at(s3d.cylinder("bumper_void", 980, 180), z=0)
        bumper = s3d.material(s3d.cut(bumper_outer, bumper_inner), *RUBBER)
        parts.append(bumper)

    # Teardrop red dodgem lower hull (z=160..620)
    hull = s3d.at(s3d.material(s3d.box("dodgem_hull", 960, 1680, 460), *RED), z=160)
    nose = s3d.at(s3d.material(s3d.wedge("dodgem_nose", 960, 240, 460, top=220), *RED), y=-840, z=160)
    parts.extend([hull, nose])

    # Rear motor cowling + driver seat + steering column & wheel
    cowling = s3d.at(s3d.material(s3d.box("rear_cowling", 760, 420, 320), *DARK), y=560, z=620)
    seat_back = s3d.at(s3d.material(s3d.box("driver_seat", 480, 420, 360), *SEAT), y=180, z=620)
    parts.extend([cowling, seat_back])

    with s3d.facets(8):
        col = s3d.at(s3d.material(s3d.cylinder("steering_column", 48, 340), *STEEL), y=-220, z=620)
        wheel = s3d.at(s3d.material(s3d.torus("steering_wheel", 220, 32), *RUBBER), y=-220, z=960)
        parts.extend([col, wheel])

    # 2150 mm steel ceiling trolley pole + top contact shoe
    with s3d.facets(8):
        pole_base = s3d.at(s3d.material(s3d.cylinder("trolley_pole_base", 120, 80), *DARK), y=420, z=940)
        pole = s3d.at(s3d.material(s3d.cylinder("trolley_pole", 36, H - 940 - 40), *STEEL), y=420, z=940)
        shoe = s3d.at(s3d.material(s3d.box("trolley_contact_shoe", 180, 120, 40), *DARK), y=420, z=H - 40)
        parts.extend([pole_base, pole, shoe])

    return s3d.assembly("ev_bumper_car_trolley_pole_classic", *parts)
