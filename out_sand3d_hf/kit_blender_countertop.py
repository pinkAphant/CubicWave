"""Chunky retro countertop blender 200x200x410mm.

Sloped glossy red (#C9392F) motorized base with 5 protruding white speed
buttons and rubber feet, seated 6-gon tapered glass carafe (#D4EBEF) with
thick side handle and internal steel blade hub, plus stepped black rubber
top cap with center plug on prismatic joint lid_lift (axis Z, 0..100).
"""
import sand3d as s3d

RED = ("glossy_plastic", "#C9392F")
WHITE = ("plastic", "#F2F2ED")
RUBBER = ("rubber", "#26292D")
GLASS = ("glass", "#D4EBEF")
STEEL = ("steel", "#23282D")


def build():
    parts = []
    # four rubber feet z=0..12
    with s3d.facets(6):
        for i, (fx, fy) in enumerate(((-70, -70), (70, -70), (-70, 70),
                                      (70, 70))):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder("rubber_foot_%d" % i, 30, 12),
                       x=fx, y=fy, z=0), *RUBBER))
    # motor base 12..162
    parts.append(s3d.material(
        s3d.at(s3d.box("motor_base", 200, 200, 150), z=12), *RED))
    # sloped control panel wedge on the top-front (inset from base front)
    panel = s3d.wedge("control_panel", 160, 70, 44, top=44)
    panel = s3d.at(panel, y=-58, z=140)
    parts.append(s3d.material(panel, *RED))
    # 5 protruding white speed buttons on the panel
    with s3d.facets(6):
        for i, (bx, by) in enumerate(((-55, -75), (0, -75), (55, -75),
                                      (-28, -35), (28, -35))):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder("speed_button_%d" % i, 16, 18),
                       x=bx, y=by, z=150), *WHITE))
    # 6-gon tapered glass carafe 162..392 (d 140 -> 168)
    with s3d.facets(6):
        parts.append(s3d.material(
            s3d.at(s3d.cone("glass_carafe", 140, 230, d2=168), z=162),
            *GLASS))
    # thick glass side handle
    parts.append(s3d.material(
        s3d.at(s3d.box("carafe_handle", 24, 40, 170), x=82, y=0, z=225),
        *GLASS))
    # internal steel blade hub
    with s3d.facets(6):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("blade_hub", 96, 44), z=170), *STEEL))
    # stepped rubber top cap + plug on lid_lift joint
    with s3d.facets(6):
        cap = s3d.material(
            s3d.at(s3d.cylinder("lid_cap", 150, 10), z=392), *RUBBER)
        plug = s3d.material(
            s3d.at(s3d.cylinder("lid_plug", 60, 8), z=402), *RUBBER)
    lid = s3d.group("lid_lift_group", cap, plug)
    s3d.joint("lid_lift", lid, on=s3d.bbox(parts[5], "+Z"),
              kind="prismatic", axis="Z", range=(0, 100))
    parts.append(lid)
    return s3d.assembly("kit_blender_countertop", *parts)
