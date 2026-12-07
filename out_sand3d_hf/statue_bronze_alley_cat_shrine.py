"""Folk-tribute chubby bronze alley-cat shrine statue (680x720x1080 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8580")
COPPER = ("copper", "#8A5A34")
BRASS = ("brass", "#D8A84E")


def build():
    plinth = s3d.chamfer(s3d.at(s3d.box("curb_plinth", 680, 720, 360), z=0), 14)
    plinth = s3d.material(plinth, *CONCRETE)

    with s3d.facets(10):
        body = s3d.fillet(s3d.box("cat_loaf_body", 500, 540, 400), 110)
        body = s3d.at(body, y=40, z=360)
        head = s3d.at(s3d.sphere("cat_head", 360), y=-140, z=680)
        cheek_l = s3d.at(s3d.sphere("cat_cheek", 150), x=-110, y=-280, z=720)
        cheek_r = s3d.at(s3d.sphere("cat_cheek", 150), x=110, y=-280, z=720)
        muzzle = s3d.at(s3d.sphere("cat_muzzle", 140), y=-285, z=740)
        ear_l = s3d.at(s3d.wedge("cat_ear_l", 110, 70, 110), x=-110, y=-140, z=970)
        ear_l = s3d.cut(ear_l, s3d.at(s3d.box("ear_notch", 60, 80, 50), x=-160, y=-140, z=1030))
        ear_r = s3d.at(s3d.wedge("cat_ear_r", 110, 70, 110), x=110, y=-140, z=970)
        paw_down = s3d.at(s3d.cylinder("cat_paw_down", 120, 120), x=-120, y=-260, z=360)
        paw_up = s3d.at(s3d.cylinder("cat_paw_raised", 120, 260), x=150, y=-240, z=400, rx=-24)
        tail = s3d.at(s3d.torus("cat_tail_curl", 280, 90), y=-170, z=380)
        fish_body = s3d.at(s3d.sphere("fish_body", 110), y=-300, z=360)
        fish_tail = s3d.at(s3d.cone("fish_tail", 90, 70), x=90, y=-300, z=380, ry=-90)
    cat = [s3d.material(p, *COPPER) for p in
           (body, head, cheek_l, cheek_r, muzzle, ear_l, ear_r, paw_down, paw_up, tail)]
    fish = [s3d.material(p, *BRASS) for p in (fish_body, fish_tail)]

    return s3d.assembly("statue_bronze_alley_cat_shrine", plinth, *fish, *cat)
