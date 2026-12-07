"""smash_crate_military_ammo — 1080x480x440 mm olive-drab surplus ammo trunk with a real hinged lid.

Hollow pine plank chest body (z=0..370, 35 mm walls, open interior cavity) armored with dark
painted_metal corner bracket strips, side rope-handle cleats, and twin front steel latch clasps.
Battened pine lid (z=370..440) swings on joint `lid_hinge` (revolute, axis -X, 0..115 deg).
Dynamic physics prop (22 kg).
"""
import sand3d as s3d

W, D, H = 1080, 480, 440
BODY_W, BODY_D, BODY_H = 1056, 456, 370
WALL_T = 35

PINE = ("pine", "#8a8a52")
PINE_D = ("pine", "#767644")
ARMOR = ("painted_metal", "#3a3f38")
STEEL = ("steel", "#6a6f75")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "chest_body",
    "mass_kg": {"chest_body": 22.0},
    "root_extras": {"propRole": "smash_crate_military", "socketType": "prop", "contactDots": []},
}


def build():
    body = s3d.box("chest_body", BODY_W, BODY_D, BODY_H)
    body = s3d.cut(body, s3d.at(s3d.box("cavity_tool", BODY_W - 2 * WALL_T, BODY_D - 2 * WALL_T, 360),
                                 z=WALL_T - 10))
    body = s3d.material(s3d.at(body, z=0), *PINE)

    parts = [body]
    # corner bracket strips: front/back faces and side faces (outer envelope 1080 x 480)
    for i, (xc, yc) in enumerate(((-493, -234), (493, -234), (-493, 234), (493, 234))):
        parts.append(s3d.material(s3d.at(s3d.box(f"bracket_fb_{i}", 70, 12, BODY_H), x=xc, y=yc, z=0), *ARMOR))
    for i, (xc, yc) in enumerate(((-534, -193), (-534, 193), (534, -193), (534, 193))):
        parts.append(s3d.material(s3d.at(s3d.box(f"bracket_side_{i}", 12, 70, BODY_H), x=xc, y=yc, z=0), *ARMOR))
    # side rope-handle cleats
    for i, (xc, yc) in enumerate(((-530, -120), (-530, 120), (530, -120), (530, 120))):
        parts.append(s3d.material(s3d.at(s3d.box(f"rope_cleat_{i}", 12, 60, 40), x=xc, y=yc, z=170), *STEEL))
    # front latch clasps (recessed 4 mm behind the lid front plane)
    for i, xc in enumerate((-200, 200)):
        parts.append(s3d.material(s3d.at(s3d.box(f"latch_{i}", 60, 12, 110), x=xc, y=-230, z=320), *STEEL))

    # battened lid, hinged along the rear top edge
    lid_slab = s3d.material(s3d.at(s3d.box("lid_slab", W, D, 50), z=BODY_H), *PINE)
    batten_a = s3d.material(s3d.at(s3d.box("lid_batten_a", W, 80, 20), y=-140, z=BODY_H + 50), *PINE_D)
    batten_b = s3d.material(s3d.at(s3d.box("lid_batten_b", W, 80, 20), y=140, z=BODY_H + 50), *PINE_D)
    lid = s3d.group("lid", lid_slab, batten_a, batten_b)
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+Y+Z"), axis="-X", range=(0, 115))

    return s3d.assembly("smash_crate_military_ammo", body, *parts[1:], lid)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_crate_military_ammo.glb")
