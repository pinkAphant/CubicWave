"""Cedar-slatted tailgate patio bench hiding an insulated ice-chest liner."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
STEEL = ("steel", "#C4CCD4")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # Four corner legs at z=0..420
    for lx in (-620, 620):
        for ly in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{lx}_{ly}", 56, 56, 420), *DARK), x=lx, y=ly, z=0))

    # Insulated steel ice-chest liner box (1280 x 480 x 320) at z=420..740
    liner = s3d.at(s3d.material(s3d.box("ice_chest_liner", 1280, 480, 320), *STEEL), x=0, y=0, z=420)
    parts.append(liner)

    # Cedar-slatted bench seat (1350 x 580 x 40) at z=740..780
    seat = s3d.at(s3d.material(s3d.box("cedar_bench_seat", 1350, 580, 40), *OAK), x=0, y=0, z=740)
    parts.append(seat)

    # Rear backrest slats at z=780..880
    for sy in (-180, 0, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"backrest_slat_{sy}", 1350, 40, 100), *OAK), x=0, y=250, z=780))

    return s3d.assembly("ev_concession_cart_ice_chest_bench", *parts)
