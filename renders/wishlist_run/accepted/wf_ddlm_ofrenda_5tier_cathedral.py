"""5-tier cathedral ofrenda with 16 veladoras, sugar skulls, and top cross."""
import sand3d as s3d

WALNUT = ("walnut", "#4F2F1E")
ORANGE = ("fabric", "#D95F18")
FLAME = ("light", "#FFAA2B")
BONE = ("ceramic", "#F2ECE0")
GOLD = ("brass", "#D8A84E")

WIDTH = 1600
DEPTH = 880
HEIGHT = 1950


def build():
    parts = []
    # Grand stepped walnut scaffold (5 tiers)
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_base", WIDTH, DEPTH, 120), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_tier_2", 1360, 760, 320), *WALNUT), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_tier_3", 1080, 620, 320), *WALNUT), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_tier_4", 800, 480, 320), *WALNUT), z=760))
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_tier_5", 520, 340, 320), *WALNUT), z=1080))

    # Orange cempasuchil fabric runners on each tier
    parts.append(s3d.at(s3d.material(s3d.box("runner_2", 1320, 220, 16), *ORANGE), y=-220, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("runner_3", 1040, 200, 16), *ORANGE), y=-160, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("runner_4", 760, 180, 16), *ORANGE), y=-100, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("runner_5", 480, 160, 16), *ORANGE), y=-60, z=1400))

    # 16 veladora candles (4 per tier)
    with s3d.facets(6):
        for i in range(16):
            tier = i // 4
            idx = i % 4
            tx = -540 + idx * 360 if tier == 1 else (-400 + idx * 266 if tier == 2 else (-260 + idx * 173 if tier == 3 else (-120 + idx * 80 if tier == 4 else -60 + idx * 40)))
            ty = -220 if tier == 1 else (-160 if tier == 2 else (-100 if tier == 3 else (-60 if tier == 4 else -20)))
            tz = 440 if tier == 1 else (760 if tier == 2 else (1080 if tier == 3 else (1400 if tier == 4 else 120)))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vela_{i}", 36, 90), *BONE), x=tx, y=ty, z=tz + 16))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 24, 48, d2=4), *FLAME), x=tx, y=ty, z=tz + 106))

    # Sugar skulls on tier 3
    with s3d.facets(6):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"sugar_skull_{i}", 110), *BONE), x=-240 + i * 240, y=-100, z=776))

    # Top cross at z=1416..1950
    parts.append(s3d.at(s3d.material(s3d.box("cross_v", 60, 60, 534), *GOLD), z=1416))
    parts.append(s3d.at(s3d.material(s3d.box("cross_h", 320, 60, 60), *GOLD), z=1740))

    return s3d.assembly("wf_ddlm_ofrenda_5tier_cathedral", *parts)
