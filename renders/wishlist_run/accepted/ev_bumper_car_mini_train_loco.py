"""Stylized low-poly kiddie-ride mini train locomotive bumper car."""
import sand3d as s3d

GREEN = ("painted_metal", "#1E5838")
BRASS = ("brass", "#D8AE42")
STEEL = ("steel", "#343A40")
RUBBER = ("rubber", "#1B1E22")
LIGHT = ("light", "#FFE27A")


def build():
    parts = []
    # Four steel track wheels seated at z=0
    with s3d.facets(12):
        for wx in (-420, 420):
            for wy in (-620, 620):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"track_wheel_{wx}_{wy}", 220, 90), *STEEL), x=wx, y=wy, z=110, ry=90))

    # Main chassis floorplate (z=180..240)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_floor", 920, 1960, 60), *GREEN), z=180))

    # Front cowcatcher wedge (y=-1050..-820)
    parts.append(s3d.at(s3d.material(s3d.wedge("cowcatcher", 760, 230, 420, top=40), *BRASS), y=-960, z=240))

    # Rear driver seat box (y=240..760)
    parts.append(s3d.at(s3d.material(s3d.box("driver_seat", 680, 520, 420), *GREEN), y=500, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion", 620, 460, 80), *RUBBER), y=500, z=660))

    # Front boiler hood (y=-820..+240)
    parts.append(s3d.at(s3d.material(s3d.box("boiler_hood", 740, 1060, 560), *GREEN), y=-290, z=240))
    # Brass boiler bands
    for by in (-620, -290, 40):
        parts.append(s3d.at(s3d.material(s3d.box(f"boiler_band_{by}", 760, 40, 580), *BRASS), y=by, z=240))

    # Smokestack on front hood
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("smokestack", 220, 480), *BRASS), y=-620, z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("smokestack_cap", 280, 40), *BRASS), y=-620, z=1280))

    # Side handlebars & front headlamp
    parts.append(s3d.at(s3d.material(s3d.box("handlebar_l", 40, 240, 40), *BRASS), x=-390, y=-290, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("handlebar_r", 40, 240, 40), *BRASS), x=390, y=-290, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("headlamp", 160, 80, 160), *LIGHT), y=-830, z=620))

    return s3d.assembly("ev_bumper_car_mini_train_loco", *parts)
