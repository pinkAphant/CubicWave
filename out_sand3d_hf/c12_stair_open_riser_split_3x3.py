"""Contemporary open-riser split-level half-flight with glass balustrades."""
import sand3d as s3d

STEEL = ("steel", "#30353b")
OAK = ("oak", "#c4945a")
GLASS = ("glass", "#a8d6f0")
METAL = ("brushed_steel", "#bcc3ca")
N, RISE, GOING = 10, 150, 240


def _profile(name, yz, thickness):
    return s3d.extrude(name, s3d.poly([(-z, y) for y, z in yz]), thickness)


def build():
    parts = []
    for i, x in enumerate((-1060, 1060)):
        parts.append(s3d.material(s3d.at(s3d.box(f"side_floor_pad_{i}", 880, 3000, 40), x=x, z=0), *OAK))
    stepped = [(-1500, 40), (900, 1040), (900, 1440)]
    for k in range(N - 1, -1, -1):
        front = -1500 + GOING * k
        z = 90 + RISE * k
        stepped.extend([(front + GOING, z), (front, z)])
    for i, x in enumerate((-620, 596)):
        parts.append(s3d.material(s3d.at(_profile(f"laser_cut_stepped_stringer_{i}", stepped, 24), ry=90, x=x, z=0), *STEEL))
    for k in range(N):
        top = RISE * (k + 1)
        y = -1500 + GOING * k + GOING // 2
        parts.append(s3d.material(s3d.at(s3d.box(f"floating_oak_tread_{k:02d}", 1250, GOING, 60), y=y, z=top - 60), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("top_landing", 1250, 600, 60), y=1200, z=1440), *OAK))
    for side, x in enumerate((-680, 680)):
        panel = [(-1390, 150), (790, 1050), (790, 1450), (-1390, 450)]
        parts.append(s3d.material(s3d.at(_profile(f"glass_balustrade_panel_{side}", panel, 12), ry=90, x=x - 6, z=0), *GLASS))
        for j, y in enumerate((-1200, -450, 300, 750)):
            z = 180 + round((y + 1390) * 900 / 2180)
            parts.append(s3d.material(s3d.at(s3d.box(f"glass_standoff_{side}_{j}", 120, 45, 70), x=x, y=y, z=z), *METAL))
    return s3d.assembly("c12_stair_open_riser_split_3x3", *parts)
