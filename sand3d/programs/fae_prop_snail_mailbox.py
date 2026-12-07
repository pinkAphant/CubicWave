"""Fae glade prop: snail mailbox (WO-FAE-004, Morgan's spec).

"Snail mailbox — spiral triangle-fan shell on a stick, mouth = mail slot."

A dark twig post carries a cream snail: horizontal log body, red cone shell
dressed with a six-plate triangle-fan spiral that climbs the cone surface
(60 deg per plate, one rise step each — the spiral reads at PS2 distance),
a proud head sphere with two brass eye stalks, and a real dark mail slot
where the mouth would be. Round parts are 8-facet; all integer millimetres,
footprint on the C12 lattice.
"""
import math

import sand3d as s3d

POST_R, POST_H = 55, 1100
BODY_R, BODY_L = 130, 520
SHELL_D, SHELL_H = 380, 260
SHELL_X = -80                        # shell centre x (rear of body)
SHELL_Z = 1280                       # shell base z (sunk 10 into body top)

DARK = ("walnut", "#5E3A20")
CREAM = ("pine", "#E8DCC0")
RED = ("painted_metal", "#C8323C")
BRASS = ("brass", "#D8A84E")


def post():
    with s3d.facets(8):
        p = s3d.cylinder("post", POST_R * 2, POST_H)
    s3d.material(p, *DARK)
    return s3d.at(p, z=0)


def body():
    """Horizontal snail body along X at the post top, head toward +X."""
    with s3d.facets(8):
        b = s3d.cylinder("body", BODY_R * 2, BODY_L)
    s3d.material(b, *CREAM)
    return s3d.at(b, rx=90, rz=90, x=0, z=POST_H + BODY_R)


def shell():
    """Red cone on the body's rear + six-plate triangle-fan surface spiral."""
    with s3d.facets(8):
        c = s3d.cone("shell", SHELL_D, SHELL_H)
    s3d.material(c, *RED)
    parts = [s3d.at(c, x=SHELL_X, z=SHELL_Z)]
    r_base = SHELL_D / 2
    for k in range(6):
        theta = math.radians(30 + 60 * k)      # clear of the cone seams
        t = 0.14 + 0.11 * k                    # height fraction up the cone
        z_k = SHELL_Z + SHELL_H * t
        r_k = r_base * (1 - t) * 0.90          # hugging the surface
        tri = s3d.poly([(0, 0), (150, 40), (35, 120)])
        plate = s3d.extrude(f"fan_{k}", tri, 36)
        s3d.material(plate, *CREAM)
        parts.append(s3d.at(plate, ry=66, rz=30 + 60 * k,
                            x=SHELL_X + r_k * math.cos(theta),
                            y=r_k * math.sin(theta), z=z_k + 10))
    return parts


def head():
    """Head sphere nestled on the body's front end, eye stalks, mail slot."""
    parts = []
    hx, hz = BODY_L - 50, POST_H + 200          # front-end nest, just above centreline
    with s3d.facets(8):
        h = s3d.sphere("head", 220)
    s3d.material(h, *CREAM)
    parts.append(s3d.at(h, x=hx, z=hz))
    for sy in (-1, 1):
        with s3d.facets(8):
            st = s3d.cylinder(f"eye_stalk_{sy}", 32, 130)
        s3d.material(st, *CREAM)
        parts.append(s3d.at(st, rx=18, x=hx + 45, y=sy * 52, z=hz + 120))
        with s3d.facets(8):
            e = s3d.sphere(f"eye_{sy}", 70)
        s3d.material(e, *BRASS)
        parts.append(s3d.at(e, x=hx + 85, y=sy * 72, z=hz + 215))
    slot = s3d.box("mail_slot", 34, 150, 55)
    s3d.material(slot, *DARK)
    parts.append(s3d.at(slot, x=hx + 96, z=hz - 95))
    return parts


def build():
    return s3d.assembly("fae_prop_snail_mailbox", post(), body(),
                        *shell(), *head())


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/fae_prop_snail_mailbox.glb")
