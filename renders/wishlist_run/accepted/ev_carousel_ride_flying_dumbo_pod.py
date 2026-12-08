"""Stylized low-poly flying elephant carousel ride pod."""
import sand3d as s3d

BODY = ("painted_metal", "#8898B0")
SADDLE = ("painted_metal", "#E03828")
STEEL = ("steel", "#343A40")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        # Steel boom mount seated at z=0
        boom_base = s3d.at(s3d.cylinder("boom_mount_base", 240, 40), x=0, y=0, z=0)
        boom_post = s3d.at(s3d.cylinder("boom_mount_post", 64, 420), x=0, y=0, z=40)
        parts.extend([s3d.material(boom_base, *STEEL), s3d.material(boom_post, *STEEL)])

        # Cartoon elephant body (1150 x 1450 x 1320)
        body = s3d.at(s3d.cylinder("elephant_body", 560, 680), x=0, y=0, z=460)
        head = s3d.at(s3d.sphere("elephant_head", 480), x=0, y=-340, z=620)
        ear_l = s3d.at(s3d.box("flared_ear_l", 260, 40, 340), x=-280, y=-280, z=640)
        ear_r = s3d.at(s3d.box("flared_ear_r", 260, 40, 340), x=280, y=-280, z=640)
        trunk = s3d.at(s3d.cone("upturned_trunk", 140, 360, d2=60), x=0, y=-540, z=620, rx=110)
        saddle = s3d.at(s3d.box("red_saddle", 420, 380, 120), x=0, y=60, z=720)
        saddle_pommel = s3d.at(s3d.box("saddle_pommel", 360, 60, 140), x=0, y=220, z=820)
        parts.extend([
            s3d.material(body, *BODY),
            s3d.material(head, *BODY),
            s3d.material(ear_l, *BODY),
            s3d.material(ear_r, *BODY),
            s3d.material(trunk, *BODY),
            s3d.material(saddle, *SADDLE),
            s3d.material(saddle_pommel, *BRASS),
        ])

        # Four stubby legs connecting body to boom_post
        for lx in (-160, 160):
            for ly in (-140, 140):
                leg = s3d.at(s3d.cylinder(f"elephant_leg_{lx}_{ly}", 120, 320), x=lx, y=ly, z=160)
                parts.append(s3d.material(leg, *BODY))

    return s3d.assembly("ev_carousel_ride_flying_dumbo_pod", *parts)
