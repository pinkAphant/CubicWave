"""Seated blush-pink velvet floppy-eared bunny plushie with cream foot pads and tail."""
import sand3d as s3d

PINK = ("velvet", "#E8B4BC")
CREAM = ("velvet", "#F4EDE0")
NOSE_PINK = ("plastic", "#D46A7E")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Plump oval seated body at z=0
    with s3d.facets(12):
        r0 = s3d.at(s3d.ellipse(150, 140), z=0)
        r1 = s3d.at(s3d.ellipse(174, 158), z=68)
        r2 = s3d.at(s3d.ellipse(140, 130), z=146)
        r3 = s3d.at(s3d.ellipse(90, 88), z=186)
        body = s3d.material(s3d.loft("bunny_seated_body", r0, r1, r2, r3), *PINK)
        parts.append(body)

        # Round head
        head = s3d.at(
            s3d.material(s3d.sphere("bunny_head", 136), *PINK),
            y=-6,
            z=176,
        )
        parts.append(head)

    with s3d.facets(8):
        # Forward-splayed bunny feet with cream pads (spheres avoid coplanar z=0)
        for side, sx in [("left", -54), ("right", 54)]:
            foot = s3d.at(
                s3d.material(s3d.sphere(f"bunny_foot_{side}", 54), *PINK),
                x=sx,
                y=-54,
                z=0,
            )
            pad = s3d.at(
                s3d.material(s3d.cylinder(f"bunny_foot_pad_{side}", 32, 12), *CREAM),
                x=sx,
                y=-76,
                z=12,
                rx=90,
            )
            parts.extend([foot, pad])

        # Two chunky curved droopy velvet ears draping down past cheeks (width 210 mm, top z=320)
        for side, sx, tilt in [("left", -82, 16), ("right", 82, -16)]:
            ear = s3d.at(
                s3d.material(s3d.cylinder(f"bunny_floppy_ear_{side}", 44, 142), *PINK),
                x=sx,
                y=0,
                z=166,
                ry=tilt,
            )
            parts.append(ear)

        # Fluffy cream pom-pom tail at rear (+Y)
        tail = s3d.at(
            s3d.material(s3d.sphere("bunny_pom_tail", 52), *CREAM),
            y=76,
            z=18,
        )
        parts.append(tail)

    with s3d.facets(6):
        # Tiny pink nose and black bead eyes
        nose = s3d.at(
            s3d.material(s3d.sphere("bunny_nose", 18), *NOSE_PINK),
            y=-74,
            z=232,
        )
        parts.append(nose)
        for side, sx in [("left", -26), ("right", 26)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"bunny_eye_{side}", 16), *BLACK),
                x=sx,
                y=-68,
                z=254,
            )
            parts.append(eye)

    return s3d.assembly("plush_bunny_floppy", *parts)
