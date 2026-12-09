"""Vertical 80-gallon shop air compressor with twin-cylinder pump."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
IRON = ("steel", "#34383E")
BLACK = ("rubber", "#1E2024")
BRASS = ("brass", "#C89B42")
GAUGE = ("ceramic", "#F2F2EC")


def build():
    parts = []
    with s3d.facets(12):
        # Four rubber feet at z=0..30
        for i, (fx, fy) in enumerate(((-220, -220), (220, -220), (-220, 220), (220, 220))):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{i}", 60, 60, 30), *BLACK), x=fx, y=fy, z=0))

        # Horizontal 80-gallon pressure tank (d=420, len=640) at z=30..450
        tank = s3d.at(s3d.material(s3d.cylinder("pressure_tank", 420, 640), *BLUE), x=-320, z=240, ry=90)
        parts.append(tank)

        # Cast-iron motor housing & twin-cylinder pump head on top
        motor = s3d.at(s3d.material(s3d.box("electric_motor", 220, 260, 220), *IRON), x=120, y=0, z=450)
        pump_base = s3d.at(s3d.material(s3d.box("pump_crankcase", 200, 220, 180), *IRON), x=-120, y=0, z=450)
        cyl_1 = s3d.at(s3d.material(s3d.cylinder("pump_cylinder_1", 110, 240), *IRON), x=-160, y=-60, z=630)
        cyl_2 = s3d.at(s3d.material(s3d.cylinder("pump_cylinder_2", 110, 240), *IRON), x=-160, y=60, z=630)
        parts.extend([motor, pump_base, cyl_1, cyl_2])

        # Belt guard on +X end
        guard = s3d.at(s3d.material(s3d.box("belt_guard", 24, 240, 240), *BLUE), x=240, y=0, z=450)
        parts.append(guard)

        # Brass pressure gauge & regulator knob on pump head
        gauge = s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 90, 36), *GAUGE), x=-120, y=-110, z=680, rx=90)
        knob = s3d.at(s3d.material(s3d.cylinder("regulator_knob", 48, 40), *BRASS), x=-120, y=-110, z=560, rx=90)
        parts.extend([gauge, knob])

    asm = s3d.assembly("shop_80gal_air_compressor", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
