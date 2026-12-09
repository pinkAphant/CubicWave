"""roadside_railroad_crossbuck_post — 1240x280x2640 mm railroad crossing X-buck signal post.

`concrete` (#787a74) pad with a `steel` (#9aa2aa) mast carrying crossed `painted_metal`
(#eae8e0) X-blades and twin `light` (#ff3828) flashers (`s3d.facets(10)`).
"""
import sand3d as s3d

W, D, H = 1240, 280, 2640
CONCRETE = ("concrete", "#787a74")
STEEL = ("steel", "#9aa2aa")
BLADE = ("painted_metal", "#eae8e0")
RED = ("light", "#ff3828")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 48.0},
    "root_extras": {"propRole": "railroad_crossbuck_post", "socketType": "floor", "contactDots": []},
}


def build():
    pad = s3d.at(s3d.material(s3d.box("body", 320, 280, 120), *CONCRETE), z=0)
    with s3d.facets(10):
        mast = s3d.at(s3d.material(s3d.cylinder("mast", 90, H - 120), *STEEL), z=120)
    # crossed X-blades: two 1240 mm bars rotated about Y, overlapping at the mast head
    blade_a = s3d.at(s3d.material(s3d.box("x_blade_a", W, 40, 120), *BLADE),
                     x=0, y=-30, z=H - 120, ry=45)
    blade_b = s3d.at(s3d.material(s3d.box("x_blade_b", W, 40, 120), *BLADE),
                     x=0, y=30, z=H - 120, ry=-45)
    with s3d.facets(10):
        flasher_l = s3d.at(s3d.material(s3d.cylinder("flasher_l", 120, 120), *RED),
                           x=-320, y=0, z=H - 120)
        flasher_r = s3d.at(s3d.material(s3d.cylinder("flasher_r", 120, 120), *RED),
                           x=320, y=0, z=H - 120)
    return s3d.assembly("roadside_railroad_crossbuck_post", pad, mast, blade_a, blade_b,
                        flasher_l, flasher_r)
