"""Japanese festival wataame cotton-candy spinning stall with chrome basin and character-bag rack."""
import sand3d as s3d

PINK = ("painted_metal", "#E878A8")
WHITE = ("painted_metal", "#F4F2EC")
CHROME = ("chrome", "#CFD6DC")
BLUE = ("painted_metal", "#4A78B8")
WOOD = ("oak", "#8C5A32")


def build():
    parts = []
    # Cart body seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 1020, 620, 780), *PINK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1100, 680, 44), *WHITE), z=780))

    # Twin chrome spun-sugar basins + pink cotton-candy domes
    with s3d.facets(8):
        for sx in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"basin_{sx}", 220, 110), *CHROME), x=sx, z=824))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"candy_{sx}", 210), *PINK), x=sx, z=900))

    # Character-bag display rack on rear uprights
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_l", 36, 36, 620), *WOOD), x=-420, y=260, z=824))
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_r", 36, 36, 620), *WOOD), x=420, y=260, z=824))
    parts.append(s3d.at(s3d.material(s3d.box("rack_shelf", 880, 140, 28), *BLUE), y=240, z=1220))

    return s3d.assembly("wf_jp_wataame_cotton_candy", *parts)
