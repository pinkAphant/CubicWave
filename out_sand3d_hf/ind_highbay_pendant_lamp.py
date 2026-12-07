"""Ceiling-suspended industrial warehouse high-bay bell pendant lamp."""
import sand3d as s3d

STEEL = ("steel", "#687078")
DARK_METAL = ("painted_metal", "#2A2E34")
ALU = ("aluminium", "#C2C8CE")
DIFFUSER = ("light", "#F0F8FF")


def build():
    parts = []

    with s3d.facets(8):
        hook_ring = s3d.at(
            s3d.material(s3d.torus("hanging_hook_ring", 46, 12), *STEEL),
            x=0,
            y=0,
            z=551,
            rx=90,
        )
        hook_stem = s3d.at(
            s3d.material(s3d.cylinder("hanging_stem", 28, 105), *STEEL),
            x=0,
            y=0,
            z=445,
        )
        ballast = s3d.at(
            s3d.material(s3d.cylinder("ballast_housing", 200, 180), *DARK_METAL),
            x=0,
            y=0,
            z=275,
        )
        for i, rz in enumerate((315, 385)):
            fin = s3d.at(
                s3d.material(s3d.cylinder(f"cooling_rib_{i}", 216, 14), *DARK_METAL),
                x=0,
                y=0,
                z=rz,
            )
            parts.append(fin)
        parts.extend([hook_ring, hook_stem, ballast])

    with s3d.facets(12):

        shade = s3d.at(
            s3d.material(s3d.cone("reflector_shade", 520, 280, d2=200), *ALU),
            x=0,
            y=0,
            z=6,
        )
        lens = s3d.at(
            s3d.material(s3d.cylinder("diffuser_lens", 460, 18), *DIFFUSER),
            x=0,
            y=0,
            z=0,
        )
        parts.extend([shade, lens])

    return s3d.assembly("ind_highbay_pendant_lamp", *parts)
