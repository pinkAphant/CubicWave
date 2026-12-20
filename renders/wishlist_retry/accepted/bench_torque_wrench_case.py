"""Open blow-molded torque wrench case cradling a click-type micrometer wrench."""
import sand3d as s3d

CASE_RED = ("plastic", "#C82824")
CHROME = ("chrome", "#CFD6DC")
BLACK = ("plastic", "#202328")


def build():
    parts = []
    # Open case bottom shell (540 x 140 x 42 at z=0)
    base_outer = s3d.at(s3d.material(s3d.box("case_base_outer", 540, 140, 42), *CASE_RED), z=0)
    base_cav = s3d.at(s3d.box("case_base_cav", 516, 116, 32), z=12)
    parts.append(s3d.cut(base_outer, base_cav))

    # Hinged top lid (z=42..80)
    lid_outer = s3d.at(s3d.material(s3d.box("case_lid_outer", 540, 140, 38), *CASE_RED), z=42)
    lid_cav = s3d.at(s3d.box("case_lid_cav", 516, 116, 28), z=40)
    lid_shell = s3d.cut(lid_outer, lid_cav)
    for rx in (-180, -90, 0, 90, 180):
        rib = s3d.at(s3d.material(s3d.box(f"lid_rib_{rx}", 14, 110, 10), *CASE_RED), x=rx, z=70)
        lid_shell = s3d.join(lid_shell, rib)
    s3d.joint("lid_hinge", lid_shell, on=s3d.bbox(parts[0], "+Y+Z"), kind="revolute", axis="X", range=(0, 105))
    parts.append(lid_shell)

    # Chrome click-type micrometer torque wrench cradled inside (z=12..46)
    with s3d.facets(10):
        grip = s3d.at(s3d.material(s3d.cylinder("wrench_grip", 28, 210), *BLACK), x=-230, y=-10, z=26, ry=90)
        shaft = s3d.at(s3d.material(s3d.cylinder("wrench_shaft", 16, 240), *CHROME), x=-20, y=-10, z=26, ry=90)
        head = s3d.at(s3d.material(s3d.cylinder("wrench_head", 42, 22), *CHROME), x=230, y=-10, z=26, ry=90)
        dial = s3d.at(s3d.material(s3d.cylinder("torque_wrench_dial", 34, 24), *CHROME), x=-254, y=-10, z=26, ry=90)
        parts.extend([grip, shaft, head, dial])

    return s3d.assembly("bench_torque_wrench_case", *parts)
