"""Hand-carved walnut African djembe drum."""
import sand3d as s3d

DIA = 320
HEIGHT = 610
HEAD_H = 14
COLLAR_H = 38

WALNUT = ("walnut", "#664024")
LEATHER = ("leather", "#E8DEC6")
FABRIC = ("fabric", "#332E2A")


def build():
    with s3d.facets(16):
        s_foot = s3d.at(s3d.circle(214), z=0)
        s_lower = s3d.at(s3d.circle(144), z=115)
        s_waist = s3d.at(s3d.circle(104), z=235)
        s_flare = s3d.at(s3d.circle(160), z=335)
        s_bowl = s3d.at(s3d.circle(312), z=485)
        s_rim = s3d.at(s3d.circle(304), z=HEIGHT - HEAD_H)
        body = s3d.material(
            s3d.loft("djembe_body", s_foot, s_lower, s_waist, s_flare, s_bowl, s_rim),
            *WALNUT,
        )

        drumskin = s3d.at(
            s3d.material(s3d.cylinder("drumskin_head", DIA, HEAD_H), *LEATHER),
            z=HEIGHT - HEAD_H,
        )

    with s3d.facets(8):
        collar = s3d.at(
            s3d.material(
                s3d.tube("tuning_collar_band", DIA, 294, COLLAR_H), *FABRIC
            ),
            z=HEIGHT - HEAD_H - COLLAR_H + 4,
        )

    cords = []
    for idx, (cx, cy) in enumerate([(144, 0), (-144, 0), (0, 144), (0, -144)]):
        cord = s3d.at(
            s3d.material(s3d.box(f"tuning_cord_{idx}", 12, 12, 160), *FABRIC),
            x=cx,
            y=cy,
            z=410,
        )
        cords.append(cord)

    return s3d.assembly("inst_drum_djembe", body, drumskin, collar, *cords)
