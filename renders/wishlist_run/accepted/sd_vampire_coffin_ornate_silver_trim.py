"""Silver-trimmed gothic casket with cross-ribbed lid and six carrying rails."""
import sand3d as s3d

WIDTH = 760
LENGTH = 1980
HEIGHT = 560
BODY_H = 420
LID_H = 140
TRIM = 20
DARK = ("painted_metal", "#1E2024")
SILVER = ("chrome", "#C2CCD4")


def build():
    parts = []
    body = s3d.at(s3d.material(s3d.box("coffin_body", WIDTH, LENGTH, BODY_H), *DARK), z=0)
    parts.append(body)
    lid = s3d.at(s3d.material(s3d.box("raised_cross_ribbed_lid", WIDTH, LENGTH, LID_H), *DARK), z=BODY_H)
    parts.append(lid)
    for i, y in enumerate((-600, 0, 600)):
        parts.append(s3d.at(s3d.material(s3d.box(f"lid_cross_rib_{i}", WIDTH, 60, TRIM), *SILVER), y=y, z=HEIGHT - TRIM))
    parts.append(s3d.at(s3d.material(s3d.box("lid_cross_rib_long", 60, LENGTH, TRIM), *SILVER), z=HEIGHT - TRIM))
    for i, y in enumerate((-650, 0, 650)):
        for side, x in (("left", -WIDTH // 2), ("right", WIDTH // 2 - TRIM)):
            parts.append(s3d.at(s3d.material(s3d.box(f"carrying_rail_{i}_{side}", TRIM, 180, 60), *SILVER), x=x, y=y, z=220))
    return s3d.assembly("sd_vampire_coffin_ornate_silver_trim", *parts)
