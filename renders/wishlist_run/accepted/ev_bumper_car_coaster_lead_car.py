"""Stylized low-poly roller-coaster lead bumper car with shark-nose cowl and lap bars."""
import sand3d as s3d

GOLD = ("painted_metal", "#E8A818")
STEEL = ("steel", "#343A40")
RUBBER = ("rubber", "#1E2228")
LEATHER = ("leather", "#2B2D42")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Four chunky rubber tires seated at z=0
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", 340, 140), *RUBBER),
                        x=sx * 520,
                        y=sy * 620,
                        z=170,
                        ry=90,
                    )
                )

    # Main lower chassis tub (1040 x 2020 x 320 at z=180..500)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_tub", 1040, 2020, 320), *GOLD), z=180))

    # Aerodynamic shark-nose front cowl (z=500..820)
    parts.append(s3d.at(s3d.material(s3d.box("shark_nose_cowl", 860, 620, 320), *GOLD), y=-680, z=500))
    # Rear engine pod & seat backrest (z=500..1120)
    parts.append(s3d.at(s3d.material(s3d.box("rear_seat_back", 880, 260, 620), *GOLD), y=760, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion", 760, 620, 120), *LEATHER), y=220, z=500))

    # Dual padded lap-bars (z=620..720)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"lap_bar_{sx}", 60, 420, 100), *LEATHER), x=sx * 320, y=-120, z=620))

    # Central chrome steering column & wheel
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("steering_column", 48, 340), *CHROME), y=-260, z=500))
        parts.append(s3d.at(s3d.material(s3d.torus("steering_wheel", 220, 32), *CHROME), y=-260, z=840))

    return s3d.assembly("ev_bumper_car_coaster_lead_car", *parts)
