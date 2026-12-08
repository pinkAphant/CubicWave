"""Rear chrome pickup step bumper with rubber step pad and tow ball."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
RUBBER = ("rubber", "#222428")
STEEL = ("steel", "#9AA2AA")


def build():
    parts = []
    # Wrap-end chrome bumper beam (1880 x 260 x 120 at z=0)
    beam = s3d.at(s3d.material(s3d.box("bumper_beam", 1880, 260, 120), *CHROME), z=0)
    parts.append(beam)

    # Rubber center step pad (680 x 220 x 40 at z=120)
    step_pad = s3d.at(s3d.material(s3d.box("step_pad", 680, 220, 40), *RUBBER), z=120)
    parts.append(step_pad)

    # Steel tow ball (d=120 at z=120) + neck (d=48 at z=160)
    with s3d.facets(10):
        ball = s3d.at(s3d.material(s3d.sphere("tow_ball", 120), *STEEL), z=120)
        neck = s3d.at(s3d.material(s3d.cylinder("tow_neck", 48, 40), *STEEL), z=160)
    parts.extend([ball, neck])

    return s3d.assembly("mod_chrome_step_bumper", *parts)
