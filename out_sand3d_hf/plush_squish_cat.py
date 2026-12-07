"""Chunky faceted marshmallow-egg oval calico cat squishy plushie."""
import sand3d as s3d

CREAM = ("velvet", "#F4EFE6")
PEACH = ("velvet", "#E89A64")
ESPRESSO = ("velvet", "#4F3A2C")
NOSE_PINK = ("plastic", "#E57F8E")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Plump 12-gon marshmallow-egg oval body seated at z=0
    with s3d.facets(12):
        r0 = s3d.at(s3d.ellipse(174, 160), z=0)
        r1 = s3d.at(s3d.ellipse(234, 212), z=94)
        r2 = s3d.at(s3d.ellipse(190, 174), z=190)
        r3 = s3d.at(s3d.ellipse(104, 96), z=236)
        body = s3d.material(s3d.loft("calico_cat_body", r0, r1, r2, r3), *CREAM)
        parts.append(body)

    with s3d.facets(8):
        # Bold peach and espresso side cheek/ear patches
        patch_peach = s3d.at(
            s3d.material(s3d.sphere("calico_patch_peach", 74), *PEACH),
            x=-83,
            y=-12,
            z=120,
        )
        patch_espresso = s3d.at(
            s3d.material(s3d.sphere("calico_patch_espresso", 74), *ESPRESSO),
            x=83,
            y=-12,
            z=120,
        )
        parts.extend([patch_peach, patch_espresso])

        # Twin triangular top cat ears reaching z=260
        ear_left = s3d.at(
            s3d.material(s3d.cone("calico_ear_left", 52, 46, d2=8), *PEACH),
            x=-58,
            z=214,
        )
        ear_right = s3d.at(
            s3d.material(s3d.cone("calico_ear_right", 52, 46, d2=8), *ESPRESSO),
            x=58,
            z=214,
        )
        # Curled stubby rear tail at +Y
        tail = s3d.at(
            s3d.material(s3d.sphere("calico_tail", 46), *ESPRESSO),
            y=94,
            z=44,
        )
        parts.extend([ear_left, ear_right, tail])

    with s3d.facets(6):
        # Tiny pink nose and glossy black bead eyes
        nose = s3d.at(
            s3d.material(s3d.sphere("calico_nose", 16), *NOSE_PINK),
            y=-98,
            z=148,
        )
        parts.append(nose)
        for side, sx in [("left", -34), ("right", 34)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"calico_eye_{side}", 16), *BLACK),
                x=sx,
                y=-92,
                z=166,
            )
            parts.append(eye)

    return s3d.assembly("plush_squish_cat", *parts)
