"""Plum-lacquered walnut gramophone with a brass horn, turntable platter, and articulated revolute tonearm."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2C2A")
PLUM = ("glossy_plastic", "#5E234E")
BRASS = ("brass", "#D4A84F")
STEEL = ("steel", "#40454C")
VELVET = ("velvet", "#6B275A")
RUBBER = ("rubber", "#1E1C20")

BASE_W = 380
BASE_D = 380
BASE_H = 120
PLATTER_D = 260
PLATTER_H = 18
RECORD_D = 240
RECORD_H = 10


def build():
    parts = []
    # Stepped plinth base with carved record-sleeve slot on the right side
    plinth_foot = s3d.at(s3d.material(s3d.box("plinth_foot", BASE_W + 20, BASE_D + 20, 24), *WALNUT), z=0)
    parts.append(plinth_foot)

    body_raw = s3d.box("gramophone_body", BASE_W, BASE_D, BASE_H)
    slot_cut = s3d.at(s3d.box("sleeve_slot_cut", 24, 280, 90), x=BASE_W // 2 - 12, y=0, z=20)
    body = s3d.at(s3d.material(s3d.cut(body_raw, slot_cut), *PLUM), z=24)
    parts.append(body)

    top_trim = s3d.at(s3d.material(s3d.box("top_walnut_deck", BASE_W - 16, BASE_D - 16, 16), *WALNUT), z=24 + BASE_H)
    parts.append(top_trim)

    deck_z = 24 + BASE_H + 16  # 160

    with s3d.facets(12):
        # Turntable platter, felt mat, vinyl record, spindle
        platter = s3d.at(s3d.material(s3d.cylinder("brass_platter", PLATTER_D, PLATTER_H), *BRASS), x=-20, y=-10, z=deck_z)
        velvet_mat = s3d.at(s3d.material(s3d.cylinder("velvet_mat", PLATTER_D - 16, 10), *VELVET), x=-20, y=-10, z=deck_z + PLATTER_H)
        vinyl = s3d.at(s3d.material(s3d.cylinder("vinyl_record", RECORD_D, RECORD_H), *RUBBER), x=-20, y=-10, z=deck_z + PLATTER_H + 10)
        spindle = s3d.at(s3d.material(s3d.cylinder("center_spindle", 14, 24), *BRASS), x=-20, y=-10, z=deck_z + PLATTER_H + 10 + RECORD_H)
        parts.extend([platter, velvet_mat, vinyl, spindle])

        # Tonearm pivot post (stationary)
        arm_post = s3d.at(s3d.material(s3d.cylinder("tonearm_pivot_post", 32, 50), *BRASS), x=130, y=-110, z=deck_z)
        parts.append(arm_post)

        # Articulated tonearm (revolute around Z on arm_post)
        arm_collar = s3d.at(s3d.material(s3d.cylinder("tonearm_collar", 26, 20), *STEEL), x=130, y=-110, z=deck_z + 50)
        arm_wand = s3d.at(s3d.material(s3d.box("tonearm_wand", 14, 150, 12), *BRASS), x=130, y=-35, z=deck_z + 54)
        soundbox = s3d.at(s3d.material(s3d.cylinder("reproducer_head", 44, 18), *BRASS), x=130, y=45, z=deck_z + 50)
        tonearm_grp = s3d.group("tonearm_assembly", arm_collar, arm_wand, soundbox)
        parts.append(s3d.joint("tonearm_swing", tonearm_grp, on=s3d.bbox(arm_post, "+Z"), kind="revolute", axis="Z", range=(-35, 35)))

        # Horn gooseneck bracket & flared hollow brass horn
        horn_mount = s3d.at(s3d.material(s3d.cylinder("horn_elbow_mount", 48, 90), *BRASS), x=140, y=135, z=deck_z)
        horn_stem = s3d.at(s3d.material(s3d.cylinder("horn_neck_stem", 36, 130), *BRASS), x=140, y=135, z=deck_z + 90)
        parts.extend([horn_mount, horn_stem])

        # Revolved flared hollow horn bell tilted forward-up
        horn_profile = s3d.poly([
            (18, 0), (38, 0), (54, 70), (96, 140), (156, 210),
            (144, 210), (84, 140), (42, 70), (18, 0)
        ])
        horn_bell = s3d.at(
            s3d.material(s3d.revolve("flared_brass_horn", horn_profile, 360), *BRASS),
            x=140, y=90, z=deck_z + 205, rx=-42
        )
        parts.append(horn_bell)

        # Side winding crank on -X side (away from +X sleeve slot)
        crank_boss = s3d.at(s3d.at(s3d.material(s3d.cylinder("crank_boss", 30, 24), *BRASS), ry=90), x=-BASE_W // 2 - 20, y=0, z=69)
        crank_arm = s3d.at(s3d.material(s3d.box("crank_arm", 14, 18, 80), *STEEL), x=-BASE_W // 2 - 16, y=0, z=78)
        crank_knob = s3d.at(s3d.at(s3d.material(s3d.cylinder("crank_wood_knob", 24, 48), *WALNUT), ry=90), x=-BASE_W // 2 - 64, y=0, z=138)
        parts.extend([crank_boss, crank_arm, crank_knob])

    return s3d.assembly("plm_damson_gramophone", *parts)
