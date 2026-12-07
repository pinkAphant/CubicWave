"""Classic twin-bell analog bedside alarm clock with revolute hammer_pivot."""
import sand3d as s3d

RED_METAL = ("painted_metal", "#C9382E")
BRASS = ("brass", "#D8AB4E")
CREAM_FACE = ("ceramic", "#F4F0E5")
HAND_BLK = ("painted_metal", "#1E2025")


def build():
    parts = []
    # Two brass ball feet at z=0 (overlapping drum bottom at x=+-30)
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.sphere("foot_left", 32), *BRASS), x=-30, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("foot_right", 32), *BRASS), x=30, z=0))

    # Cylindrical red metal drum housing (108 mm dia x 60 mm deep, y = -30..30, z = 18..126)
    with s3d.facets(12):
        drum = s3d.at(s3d.material(s3d.cylinder("clock_drum", 108, 60), *RED_METAL), y=30, z=72, rx=90)
        parts.append(drum)

        # Cream ceramic face & clock hands on front (y = -30)
        dial = s3d.at(s3d.material(s3d.cylinder("clock_dial", 88, 10), *CREAM_FACE), y=-24, z=72, rx=90)
        parts.append(dial)

    parts.append(s3d.at(s3d.material(s3d.box("minute_hand", 10, 10, 32), *HAND_BLK), y=-33, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("hour_hand", 24, 10, 10), *HAND_BLK), x=8, y=-31, z=68))

    # Twin brass dome bells atop angled posts
    with s3d.facets(8):
        for side, sx, ang in (("left", -36, -28), ("right", 36, 28)):
            post = s3d.material(s3d.cylinder(f"bell_post_{side}", 12, 26), *BRASS)
            bell = s3d.material(s3d.dome(f"brass_bell_{side}", 46, 28), *BRASS)
            parts.append(s3d.at(post, x=sx * 3 // 4, z=116, ry=ang))
            parts.append(s3d.at(bell, x=sx, z=134, ry=ang))

    # Central brass striker hammer on revolute joint `hammer_pivot` (max Z = 168 mm)
    with s3d.facets(6):
        stem = s3d.at(s3d.material(s3d.cylinder("hammer_stem", 10, 34), *BRASS), z=122)
        head = s3d.at(s3d.material(s3d.sphere("hammer_head", 18), *BRASS), z=150)
        hammer_group = s3d.group("striker_hammer", stem, head)
        parts.append(s3d.joint("hammer_pivot", hammer_group, on=s3d.bbox(drum, "+Z"), kind="revolute", axis="Y", range=(-22, 22)))

    return s3d.assembly("tech_alarm_clock_twinbell", *parts)
