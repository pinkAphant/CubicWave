"""Storefront ceramic raccoon-dog folk statue with straw hat (620x620x1140 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8580")
BROWN = ("ceramic", "#6B4A2E")
CREAM = ("ceramic", "#E8DCC0")
DARK = ("ceramic", "#2A2018")
PINE = ("pine", "#C9A86A")
WALNUT = ("walnut", "#5E3A20")


def build():
    pad = s3d.chamfer(s3d.at(s3d.box("oct_pad", 620, 620, 100), z=0), 60)
    parts = [s3d.material(pad, *CONCRETE)]

    with s3d.facets(12):
        leg_l = s3d.at(s3d.cylinder("stub_leg", 130, 140), x=-100, z=100)
        leg_r = s3d.at(s3d.cylinder("stub_leg", 130, 140), x=100, z=100)
        torso = s3d.at(s3d.sphere("belly_torso", 470), z=210)
        belly = s3d.at(s3d.sphere("belly_patch", 340), y=-110, z=260)
        head = s3d.at(s3d.sphere("tanuki_head", 340), z=630)
        muzzle = s3d.at(s3d.sphere("tanuki_muzzle", 170), y=-170, z=690)
        mask_l = s3d.at(s3d.sphere("eye_mask", 110), x=-90, y=-140, z=790)
        mask_r = s3d.at(s3d.sphere("eye_mask", 110), x=90, y=-140, z=790)
        ear_l = s3d.at(s3d.wedge("tanuki_ear", 90, 60, 90), x=-100, y=0, z=930)
        ear_r = s3d.at(s3d.wedge("tanuki_ear", 90, 60, 90), x=100, y=0, z=930)
        hat = s3d.at(s3d.cone("straw_hat", 500, 190), x=15, z=950)
        paw_l = s3d.at(s3d.cylinder("paw_jug", 90, 140), x=-210, y=-120, z=420, ry=30)
        paw_r = s3d.at(s3d.cylinder("paw_ledger", 90, 140), x=210, y=-120, z=440, ry=-30)
        jug = s3d.at(s3d.sphere("sake_jug", 150), x=-230, y=-190, z=300)
        jug_neck = s3d.at(s3d.cylinder("jug_neck", 60, 60), x=-230, y=-190, z=440)

    for p, m in ((leg_l, BROWN), (leg_r, BROWN), (torso, BROWN), (belly, CREAM),
                 (head, BROWN), (muzzle, CREAM), (mask_l, DARK), (mask_r, DARK),
                 (ear_l, BROWN), (ear_r, BROWN), (hat, PINE),
                 (paw_l, BROWN), (paw_r, BROWN), (jug, CREAM), (jug_neck, WALNUT)):
        parts.append(s3d.material(p, *m))
    ledger = s3d.at(s3d.box("ledger_tablet", 170, 30, 210), x=215, y=-160, z=430, ry=-12)
    parts.append(s3d.material(ledger, *WALNUT))

    return s3d.assembly("statue_ceramic_tanuki_folk", *parts)
