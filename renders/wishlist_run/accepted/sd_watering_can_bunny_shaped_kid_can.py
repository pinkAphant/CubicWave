"""Whimsical bunny-shaped plastic watering can seated at z=0 (360x220x320 mm)."""
import sand3d as s3d

PINK = ("glossy_plastic", "#F4A8C8")
ORANGE = ("plastic", "#F27A24")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_body", 200), *PINK), x=-40, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_ear_l", 44), *PINK), x=-90, y=-30, z=220))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_ear_r", 44), *PINK), x=-90, y=30, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("ear_loop_handle", 24, 24, 110), *PINK), x=-100, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("ear_loop_top", 24, 88, 24), *PINK), x=-100, z=290))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("carrot_spout", 60, 150, d2=24), *ORANGE),
                            x=40, z=110, ry=55))
    return s3d.assembly("sd_watering_can_bunny_shaped_kid_can", *parts)
