"""Speckled stoneware gravy pitcher and cranberry condiment dish on oak tray."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
CREAM = ("ceramic", "#E2DACB")
CRANBERRY = ("ceramic", "#8C2228")


def build():
    parts = []
    # Oak serving tray (280 x 160 x 18 mm)
    tray = s3d.at(s3d.material(s3d.box("oak_serving_tray", 280, 160, 18), *OAK), z=0)
    parts.append(tray)

    with s3d.facets(10):
        # Tall cream stoneware spouted gravy pitcher (d=110, h=172 -> z=18..190)
        pitcher = s3d.at(s3d.material(s3d.cone("stoneware_gravy_pitcher", 96, 172, d2=110), *CREAM), x=-62, z=18)
        pitcher_handle = s3d.at(s3d.material(s3d.box("pitcher_handle", 16, 24, 96), *CREAM), x=-122, z=72)
        pitcher_spout = s3d.at(s3d.material(s3d.wedge("pitcher_spout", 34, 28, 24), *CREAM), x=-62, y=-58, z=166)
        parts.extend([pitcher, pitcher_handle, pitcher_spout])

        # Matching cranberry condiment bowl (d=116, h=56 -> z=18..74)
        bowl = s3d.at(s3d.material(s3d.cone("cranberry_condiment_bowl", 76, 56, d2=116), *CRANBERRY), x=62, z=18)
        parts.append(bowl)

    return s3d.assembly("sd_gravy_boat_stoneware_pitcher_set", *parts)
