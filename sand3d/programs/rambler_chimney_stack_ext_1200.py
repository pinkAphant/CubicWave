"""Full-height exterior rambler chimney breast with shoulder taper and crown."""
import sand3d as s3d

TERRA = ("ceramic", "#9b4938")
CLAY = ("ceramic", "#a66248")
CONCRETE = ("concrete", "#b2aea4")
DARK = ("steel", "#383d42")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = [s3d.material(
        s3d.at(s3d.box("hearth_chase_core", 1184, 884, 2400), z=0), *TERRA)]
    for i in range(6):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"mortar_course_band_{i}", 1200, 900, 370), z=i * 400),
            *TERRA))
    low = s3d.at(s3d.poly([(-600, -450), (600, -450), (600, 450), (-600, 450)]), z=2400)
    high = s3d.at(s3d.poly([(-420, -370), (420, -370), (420, 370), (-420, 370)]), z=2800)
    parts.append(s3d.material(s3d.loft("shoulder_taper", low, high), *CONCRETE))
    parts.append(s3d.material(
        s3d.at(s3d.box("upper_flue_stack", 840, 740, 1350), z=2800), *TERRA))
    parts.append(s3d.material(
        s3d.at(s3d.box("weather_crown", 940, 840, 100), z=4150), *CONCRETE))
    for i, cx in enumerate((-210, 210)):
        with s3d.facets(16):
            pot = s3d.at(s3d.cylinder(f"flue_pot_{i}", 260, 180), x=cx, z=4250)
        parts.append(s3d.material(pot, *CLAY))
    parts.append(s3d.material(
        s3d.at(s3d.box("spark_arrestor_hood", 760, 420, 70), z=4430), *DARK))
    return s3d.assembly("rambler_chimney_stack_ext_1200", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/rambler_chimney_stack_ext_1200.glb")
