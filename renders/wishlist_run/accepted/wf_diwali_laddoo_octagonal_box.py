"""Gilded octagonal Diwali sweet gift box with filigree lid and 12 laddoo spheres."""
import sand3d as s3d

MAGENTA = ("painted_metal", "#A61C4C")
BRASS = ("brass", "#E2B644")
GOLD = ("glossy_plastic", "#F2C438")

WIDTH = 320
DEPTH = 320
HEIGHT = 110


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal magenta box base (z=0..76)
        box_base = s3d.at(
            s3d.material(s3d.cylinder("octagonal_magenta_box", 320, 76), *MAGENTA),
            z=0,
        )
        # Octagonal brass filigree lid (z=76..96)
        lid = s3d.at(
            s3d.material(s3d.cylinder("brass_filigree_lid", 320, 20), *BRASS),
            z=76,
        )
        parts.extend([box_base, lid])

    # 12 golden laddoo spheres arranged in two concentric rings on lid (z=96..110)
    with s3d.facets(6):
        for i in range(8):
            import math
            ang = math.radians(i * 45)
            lx = int(round(110 * math.cos(ang)))
            ly = int(round(110 * math.sin(ang)))
            laddoo = s3d.at(
                s3d.material(s3d.sphere(f"laddoo_sphere_{i}", 24), *GOLD),
                x=lx,
                y=ly,
                z=96,
            )
            parts.append(laddoo)
        for i in range(4):
            import math
            ang = math.radians(i * 90 + 45)
            lx = int(round(52 * math.cos(ang)))
            ly = int(round(52 * math.sin(ang)))
            laddoo = s3d.at(
                s3d.material(s3d.sphere(f"laddoo_inner_{i}", 24), *GOLD),
                x=lx,
                y=ly,
                z=96,
            )
            parts.append(laddoo)

    return s3d.assembly("wf_diwali_laddoo_octagonal_box", *parts)
