"""Toothed Mimic Monster Chest 860x580x740 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E4428")
IRON = ("steel", "#3A3F45")
TEETH = ("plastic", "#E8E2D0")
TONGUE = ("painted_metal", "#C83858")


def build():
    parts = []
    # Iron-strapped oak chest body (860 x 580 x 420)
    body = s3d.at(s3d.material(s3d.box("chest_body", 860, 580, 420), *OAK), z=0)
    parts.append(body)

    # Iron corner straps & bands
    for sx in (-410, 410):
        for sy in (-270, 270):
            strap = s3d.at(s3d.material(s3d.box(f"strap_{sx}_{sy}", 40, 40, 420), *IRON), x=sx, y=sy, z=0)
            parts.append(strap)
    band = s3d.at(s3d.material(s3d.box("front_band", 860, 24, 60), *IRON), y=-290, z=340)
    parts.append(band)

    # Half-open hinged lid tilted back
    lid = s3d.at(s3d.material(s3d.box("mimic_lid", 860, 580, 120), *OAK), y=120, z=520, rx=-28)
    parts.append(lid)

    # Jagged plastic teeth along front rim of open lid & chest top
    with s3d.facets(8):
        for i in range(6):
            tx = -320 + i * 128
            tooth = s3d.at(s3d.material(s3d.cone(f"tooth_{i}", 48, 90, d2=10), *TEETH), x=tx, y=-260, z=420)
            parts.append(tooth)
            fang = s3d.at(s3d.material(s3d.cone(f"fang_{i}", 44, 80, d2=8), *TEETH), x=tx, y=-220, z=540, rx=180)
            parts.append(fang)

        # Lolling painted_metal tongue
        tongue = s3d.at(s3d.material(s3d.cylinder("mimic_tongue", 64, 180), *TONGUE), x=0, y=-240, z=440, rx=75)
        parts.append(tongue)

    return s3d.assembly("treasure_mimic_toothed_chest", *parts)
