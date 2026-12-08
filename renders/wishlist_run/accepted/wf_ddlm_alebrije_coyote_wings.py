"""Howling coyote alebrije with wide patterned butterfly wings seated at z=0: 360x560x540 mm, crimson painted_metal figure."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#D92525")
GOLD = ("painted_metal", "#E8B830")
TEAL = ("painted_metal", "#1F8A8A")
BLACK = ("painted_metal", "#22242A")


def build():
    parts = []
    # seated haunches + crouched body
    parts.append(s3d.at(s3d.material(s3d.box("haunch_l", 90, 150, 130), *CRIMSON), x=-70, y=60, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("haunch_r", 90, 150, 130), *CRIMSON), x=70, y=60, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crouched_body", 150, 220, 170), *CRIMSON), y=40, z=110))
    # chest ruff
    parts.append(s3d.at(s3d.material(s3d.box("chest_ruff", 170, 60, 120), *GOLD), y=-70, z=150))
    # upright howling head + muzzle
    parts.append(s3d.at(s3d.material(s3d.box("howling_head", 110, 120, 110), *CRIMSON), y=-60, z=270))
    parts.append(s3d.at(s3d.material(s3d.box("muzzle", 60, 90, 50), *GOLD), y=-150, z=330))
    parts.append(s3d.at(s3d.material(s3d.box("nose", 30, 20, 26), *BLACK), y=-196, z=345))
    # tall pointed ears
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_l", 40, 40, 90), *CRIMSON), x=-38, y=-30, z=370))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_r", 40, 40, 90), *CRIMSON), x=38, y=-30, z=370))
    # curled tail
    parts.append(s3d.at(s3d.material(s3d.box("tail_curl", 60, 60, 160), *GOLD), y=150, z=60, rx=-30))
    # wide patterned butterfly wings rising behind the back
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_lower_{tag}", 160, 26, 200), *TEAL),
                            x=sx * 100, y=110, z=180, ry=sx * 20))
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_upper_{tag}", 150, 26, 170), *GOLD),
                            x=sx * 95, y=130, z=330, ry=sx * 28))
    return s3d.assembly("wf_ddlm_alebrije_coyote_wings", *parts)
