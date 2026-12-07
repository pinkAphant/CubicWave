"""Alpine walnut cuckoo wall clock with hinged bird door and pendulum (260x140x480)."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#633D22")
OAK = ("oak", "#A67746")
CREAM = ("fabric", "#EFE6CE")
BRASS = ("brass", "#C9993E")
BLACK = ("glossy_plastic", "#1E2024")
YELLOW = ("painted_metal", "#E9C53A")
MAPLE = ("painted_metal", "#C75B39")


def build():
    parts = []
    with s3d.facets(12):
        case = s3d.at(s3d.box("walnut_chalet_case", 260, 120, 250), z=170)
        parts.append(s3d.material(case, *WALNUT))
        # stepped Alpine roof stack
        for i, (w, d, z0) in enumerate([(260, 136, 420), (208, 116, 432), (156, 96, 444), (108, 76, 456), (64, 56, 468), (30, 34, 480)]):
            step = s3d.at(s3d.box(f"roof_step_{i}", w, d, 12), z=z0)
            parts.append(s3d.material(step, *OAK))
        # round dial with Roman pips, protruding from case front
        dial = s3d.at(s3d.cylinder("cream_dial", 110, 10), y=62, z=330, rx=90)
        parts.append(s3d.material(dial, *CREAM))
        for i in range(12):
            a = math.radians(i * 30)
            pip = s3d.at(s3d.box(f"dial_pip_{i}", 10, 10, 10),
                         x=math.sin(a) * 42, y=64, z=330 + math.cos(a) * 42)
            parts.append(s3d.material(pip, *BLACK))
        hour = s3d.at(s3d.box("hour_hand", 10, 10, 46), y=63, z=344, rz=-8)
        parts.append(s3d.material(hour, *BLACK))
        minute = s3d.at(s3d.box("minute_hand", 10, 10, 64), y=66, z=336, rz=-50)
        parts.append(s3d.material(minute, *BLACK))
        # bird nook with hinged door, flush with the case front
        balcony = s3d.at(s3d.box("bird_balcony", 90, 24, 90), y=54, z=345)
        nook = s3d.at(s3d.box("nook_cutter", 56, 20, 50), y=62, z=380)
        balcony = s3d.cut(balcony, nook)
        parts.append(s3d.material(balcony, *WALNUT))
        bird = s3d.at(s3d.sphere("yellow_cuckoo_bird", 30), y=60, z=380)
        parts.append(s3d.material(bird, *YELLOW))
        door = s3d.at(s3d.box("cuckoo_door", 60, 8, 64), x=-30, y=61, z=382)
        door_group = s3d.group("cuckoo_door_group", s3d.material(door, *OAK))
        s3d.joint("cuckoo_door_hinge", door_group, on=s3d.bbox(balcony, "+X-Z"),
                  kind="revolute", axis="Z", range=(0, 95))
        parts.append(door_group)
        # hanging pinecone weights on rigid brass rods
        for sx in (-1, 1):
            rod = s3d.at(s3d.cylinder(f"weight_rod_{sx}", 10, 100), x=sx * 45, z=70)
            parts.append(s3d.material(rod, *BRASS))
            weight = s3d.at(s3d.cone(f"pinecone_weight_{sx}", 32, 46), x=sx * 45, z=30)
            parts.append(s3d.material(weight, *BRASS))
        # maple-leaf pendulum below the case
        pend_rod = s3d.at(s3d.cylinder("pendulum_rod", 10, 120), z=50)
        bob = s3d.at(s3d.sphere("maple_leaf_bob", 68), z=16)
        pend_group = s3d.group("pendulum_group", s3d.material(pend_rod, *BRASS), s3d.material(bob, *MAPLE))
        s3d.joint("pendulum_pivot", pend_group, on=s3d.bbox(case, "-Z"),
                  kind="revolute", axis="Y", range=(-20, 20))
        parts.append(pend_group)
    return s3d.assembly("decor_wall_clock_cuckoo", *parts)
