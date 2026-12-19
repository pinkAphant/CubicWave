"""Lunar New Year zodiac monkey seated on a stone plinth holding an auspicious peach."""
import sand3d as s3d

STONE = ("rock", "#7A7D82")
BRASS = ("brass", "#C9953E")
PEACH = ("glossy_plastic", "#E87A8E")


def build():
    parts = []
    # 320 x 320 x 180 mm stone plinth at z=0
    plinth = s3d.at(s3d.material(s3d.box("zodiac_plinth", 320, 320, 180), *STONE), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        # Seated monkey body (z=180..520)
        body = s3d.at(s3d.material(s3d.cone("monkey_body", 220, 340, d2=130), *BRASS), z=180)
        head = s3d.at(s3d.material(s3d.sphere("monkey_head", 150), *BRASS), z=500)
        muzzle = s3d.at(s3d.material(s3d.sphere("monkey_muzzle", 76), *BRASS), y=-62, z=535)
        ear_l = s3d.at(s3d.material(s3d.sphere("monkey_ear_l", 56), *BRASS), x=-72, z=565)
        ear_r = s3d.at(s3d.material(s3d.sphere("monkey_ear_r", 56), *BRASS), x=72, z=565)
        peach = s3d.at(s3d.material(s3d.sphere("auspicious_peach", 110), *PEACH), y=-115, z=320)
        parts.extend([body, head, muzzle, ear_l, ear_r, peach])

        # Curled tail rising behind the plinth
        tail_pts = [(0, 100, 220), (0, 170, 260), (0, 200, 360), (0, 160, 460), (0, 100, 500)]
        tail = s3d.wire("monkey_tail", tail_pts, 34)
        parts.append(s3d.material(tail, *BRASS))

    return s3d.assembly("wf_lny_zodiac_monkey_plinth", *parts)
