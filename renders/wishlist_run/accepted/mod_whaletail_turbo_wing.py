"""1980s turbo whale-tail rear wing seated at z=0."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE6DC")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Wide intercooler tray seated at z=0
    tray = s3d.at(s3d.material(s3d.box("intercooler_tray", 1460, 480, 120), *CREAM), z=0)
    parts.append(tray)

    # Thick rubber wraparound lip around tray perimeter
    lip_f = s3d.at(s3d.material(s3d.box("rubber_lip_front", 1460, 24, 140), *RUBBER), y=-228, z=0)
    lip_b = s3d.at(s3d.material(s3d.box("rubber_lip_back", 1460, 24, 140), *RUBBER), y=228, z=0)
    lip_l = s3d.at(s3d.material(s3d.box("rubber_lip_left", 24, 480, 140), *RUBBER), x=-718, z=0)
    lip_r = s3d.at(s3d.material(s3d.box("rubber_lip_right", 24, 480, 140), *RUBBER), x=718, z=0)
    parts.extend([lip_f, lip_b, lip_l, lip_r])

    # Swept whale-tail rear wing blade rising to z=240
    with s3d.facets(10):
        wing = s3d.at(
            s3d.material(s3d.box("whale_tail_blade", 1420, 220, 120), *CREAM),
            y=40,
            z=120,
            rx=-12,
        )
        parts.append(wing)

    return s3d.assembly("mod_whaletail_turbo_wing", *parts)
