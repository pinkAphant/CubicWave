"""Freestanding ceremonial flagpole with concrete base, chrome mast, eagle finial, and draped flag."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8C8E")
CHROME = ("chrome", "#CFD8E0")
BRASS = ("brass", "#D6A83A")
FABRIC_BLUE = ("fabric", "#2452B8")
FABRIC_RED = ("fabric", "#D82228")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("octagonal_concrete_base", 560, 120), *CONCRETE), z=0)
        parts.append(base)

    with s3d.facets(10):
        mast = s3d.at(s3d.material(s3d.cone("tapered_chrome_mast", 72, 2180, d2=36), *CHROME), z=120)
        parts.append(mast)

    with s3d.facets(6):
        finial = s3d.at(s3d.material(s3d.sphere("brass_eagle_finial", 110), *BRASS), z=2300)
        parts.append(finial)

    # Draped flag: blue canton + red stripes, stepped in Y so no faces are coplanar
    canton = s3d.at(s3d.material(s3d.box("flag_blue_canton", 420, 16, 220), *FABRIC_BLUE), x=226, y=-14, z=2020)
    parts.append(canton)
    for i in range(4):
        stripe = s3d.at(s3d.material(s3d.box(f"flag_red_stripe_{i}", 420, 16, 55), *FABRIC_RED), x=226, y=14, z=2020 + i * 55)
        parts.append(stripe)

    return s3d.assembly("sd_bunting_arch_flagpole_eagle_base", *parts)
