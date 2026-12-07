"""Heavy-duty 24V commercial diesel truck battery with twin handles and heavy terminals (510x220x245 mm)."""
import sand3d as s3d

CASE = ("plastic", "#2A2C30")
TOP = ("plastic", "#7A2822")
LEAD = ("steel", "#969CA2")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("truck_case", 510, 220, 205), *CASE), 8))
    parts.append(s3d.at(s3d.material(s3d.box("truck_lid", 516, 226, 22), *TOP), z=200))
    # Side molded grab handles
    for sx in (-258, 258):
        parts.append(s3d.at(s3d.material(s3d.box(f"grip_{sx}", 18, 120, 26), *CASE), x=sx, z=160))
    with s3d.facets(12):
        for i in range(6):
            cx = -190 + i * 76
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_{i}", 34, 16), *CASE), x=cx, y=35, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("term_pos", 24, 30), *BRASS), x=-210, y=-68, z=216))
        parts.append(s3d.at(s3d.material(s3d.cylinder("term_neg", 24, 30), *LEAD), x=210, y=-68, z=216))
    asm = s3d.assembly("car_battery_truck_24v", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
