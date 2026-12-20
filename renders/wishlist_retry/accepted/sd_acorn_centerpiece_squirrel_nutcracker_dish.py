"""Cast-brass squirrel nutcracker dish with turned walnut bowl and oak nuts."""
import sand3d as s3d

WALNUT = ("walnut", "#52331E")
BRASS = ("brass", "#B88A38")
OAK = ("oak", "#9C7042")


def build():
    parts = []
    with s3d.facets(8):
        # Turned wooden nut dish (320 x 240 x 48 at z=0)
        foot = s3d.at(s3d.material(s3d.cylinder("bowl_foot", 160, 16), *WALNUT), z=0)
        bowl_outer = s3d.at(s3d.material(s3d.cylinder("bowl_outer", 320, 48), *WALNUT), z=16)
        bowl_cut = s3d.at(s3d.cylinder("bowl_cut", 280, 40), z=24)
        bowl = s3d.cut(bowl_outer, bowl_cut)
        parts.extend([foot, bowl])

        # Oak walnuts inside the bowl (top at z=64)
        for idx, (wx, wy) in enumerate([(-40, -20), (35, -25), (0, 35), (-25, 25)]):
            nut = s3d.at(s3d.material(s3d.sphere(f"oak_walnut_{idx}", 44), *OAK), x=wx, y=wy, z=20)
            parts.append(nut)

        # Sculpted brass squirrel figurine perched on the rim (top at z=240)
        sq_body = s3d.at(s3d.material(s3d.cylinder("squirrel_body", 64, 110), *BRASS), x=110, y=0, z=48)
        sq_head = s3d.at(s3d.material(s3d.sphere("squirrel_head", 56), *BRASS), x=110, y=0, z=150)
        sq_tail = s3d.at(s3d.material(s3d.cylinder("squirrel_tail", 72, 140), *BRASS), x=140, y=0, z=56)
        parts.extend([sq_body, sq_head, sq_tail])

    return s3d.assembly("sd_acorn_centerpiece_squirrel_nutcracker_dish", *parts)
