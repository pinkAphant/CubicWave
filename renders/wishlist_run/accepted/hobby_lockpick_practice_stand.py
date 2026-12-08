"""Transparent cutaway training padlock on desktop clamp stand with pick set."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
GLASS = ("glass", "#DCEEF4")
BRASS = ("brass", "#E0B43E")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#22252A")

WIDTH = 180
DEPTH = 110
HEIGHT = 130


def build():
    parts = []
    # Desktop clamp stand seated at z=0
    clamp_base = s3d.at(
        s3d.material(s3d.box("stand_clamp_base", 64, 64, 14), *STEEL),
        x=-62,
        y=22,
        z=0,
    )
    clamp_post = s3d.at(
        s3d.material(s3d.box("stand_clamp_post", 22, 22, 96), *STEEL),
        x=-62,
        y=22,
        z=14,
    )
    clamp_arm = s3d.at(
        s3d.material(s3d.box("stand_clamp_arm", 56, 22, 16), *STEEL),
        x=-40,
        y=22,
        z=96,
    )
    parts.extend([clamp_base, clamp_post, clamp_arm])

    # Transparent cutaway training padlock body (100 x 36 x 76)
    lock_body = s3d.at(
        s3d.material(s3d.box("cutaway_lock_body", 100, 36, 76), *GLASS),
        x=18,
        y=10,
        z=34,
    )
    parts.append(lock_body)

    # Brass pin chambers & shackle inside/above lock
    for i in range(5):
        pin = s3d.at(
            s3d.material(s3d.box(f"brass_pin_{i}", 10, 14, 26), *BRASS),
            x=-14 + i * 16,
            y=10,
            z=84,
        )
        parts.append(pin)

    with s3d.facets(8):
        shackle = s3d.at(
            s3d.material(s3d.torus("lock_shackle", 56, 10), *CHROME),
            x=18,
            y=10,
            z=102,
            rx=90,
        )
        parts.append(shackle)

    # 3 chrome picks resting on stand base
    for i in range(3):
        pick = s3d.at(
            s3d.material(s3d.box(f"chrome_pick_{i}", 104, 8, 8), *CHROME),
            x=14,
            y=-34 + i * 14,
            z=14,
        )
        parts.append(pick)

    return s3d.assembly("hobby_lockpick_practice_stand", *parts)
