"""Three-tier rustic semi-naked wedding cake on oak bark stand."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
SPONGE = ("ceramic", "#D8B07C")
BUTTERCREAM = ("ceramic", "#F4F0E8")
BERRY = ("plastic", "#8C1C32")


def build():
    with s3d.facets(12):
        stand = s3d.at(s3d.material(s3d.cylinder("oak_bark_stand", 420, 24), *OAK), z=0)
        t1 = s3d.at(s3d.material(s3d.cylinder("tier_1_sponge", 320, 120), *SPONGE), z=24)
        t1_frost = s3d.at(s3d.material(s3d.cylinder("tier_1_buttercream", 328, 120), *BUTTERCREAM), z=24)
        t2 = s3d.at(s3d.material(s3d.cylinder("tier_2_sponge", 220, 110), *SPONGE), z=144)
        t2_frost = s3d.at(s3d.material(s3d.cylinder("tier_2_buttercream", 228, 110), *BUTTERCREAM), z=144)
        t3 = s3d.at(s3d.material(s3d.cylinder("tier_3_sponge", 140, 100), *SPONGE), z=254)
        t3_frost = s3d.at(s3d.material(s3d.cylinder("tier_3_buttercream", 148, 100), *BUTTERCREAM), z=254)

    berries = []
    with s3d.facets(6):
        for i in range(6):
            import math
            ang = i * (2 * math.pi / 6)
            bx = int(round(52 * math.cos(ang)))
            by = int(round(52 * math.sin(ang)))
            berries.append(s3d.at(s3d.material(s3d.sphere(f"berry_{i}", 24), *BERRY), x=bx, y=by, z=354))

    return s3d.assembly(
        "sd_wedding_cake_naked_berry_rustic",
        stand, t1, t1_frost, t2, t2_frost, t3, t3_frost, *berries,
    )
