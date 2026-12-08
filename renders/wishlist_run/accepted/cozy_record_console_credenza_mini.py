"""Mid-century walnut vinyl record credenza with hairpin legs and open LP cubbies."""
import sand3d as s3d

WALNUT = ("walnut", "#6E3820")
STEEL = ("steel", "#23262C")
BRASS = ("brass", "#D8A84E")
SPEAKER = ("fabric", "#2A2D34")


def build():
    parts = []
    # Four hairpin steel legs (z=0..220)
    for lx in (-500, 500):
        for ly in (-160, 160):
            parts.append(s3d.at(s3d.material(s3d.box(f"hairpin_{lx}_{ly}", 16, 16, 220), *STEEL), x=lx, y=ly, z=0))

    # Walnut credenza cabinet (z=220..620)
    parts.append(s3d.at(s3d.material(s3d.box("credenza_bottom", 1120, 420, 24), *WALNUT), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("credenza_top", 1120, 420, 28), *WALNUT), z=592))
    parts.append(s3d.at(s3d.material(s3d.box("credenza_back", 1072, 20, 348), *WALNUT), y=190, z=244))
    parts.append(s3d.at(s3d.material(s3d.box("credenza_side_l", 24, 396, 348), *WALNUT), x=-548, z=244))
    parts.append(s3d.at(s3d.material(s3d.box("credenza_side_r", 24, 396, 348), *WALNUT), x=548, z=244))

    # Vertical LP dividers inside open cubby
    for dx in (-270, 0, 270):
        parts.append(s3d.at(s3d.material(s3d.box(f"lp_divider_{dx}", 16, 360, 348), *WALNUT), x=dx, z=244))

    # Top turntable plinth + brass tonearm accent
    parts.append(s3d.at(s3d.material(s3d.box("turntable_plinth", 420, 340, 48), *STEEL), x=-280, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("tonearm_brass", 140, 18, 18), *BRASS), x=-140, y=100, z=668))

    # Compact bookshelf speaker on top right
    parts.append(s3d.at(s3d.material(s3d.box("top_speaker", 220, 220, 260), *SPEAKER), x=340, z=620))

    return s3d.assembly("cozy_record_console_credenza_mini", *parts)
