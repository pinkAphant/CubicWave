"""Ruffled rainbow donkey piñata with upright ears and hanging rope."""
import sand3d as s3d

CYAN = ("fabric", "#00B4D8")
PINK = ("fabric", "#E0287A")
YELLOW = ("fabric", "#F5C518")
GREEN = ("fabric", "#24A148")
ROPE = ("fabric", "#D4B896")


def build():
    parts = []
    # Blocky donkey body seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("donkey_body", 220, 420, 240), *CYAN), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_chest", 200, 180, 220), *PINK), y=-140, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_neck", 140, 140, 220), *YELLOW), y=-200, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_head", 150, 200, 140), *CYAN), y=-260, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_muzzle", 110, 100, 90), *PINK), y=-390, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_ear_l", 36, 40, 110), *YELLOW), x=-48, y=-220, z=490))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_ear_r", 36, 40, 110), *YELLOW), x=48, y=-220, z=490))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_mane", 40, 160, 120), *GREEN), y=-140, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("donkey_tail", 40, 60, 200), *PINK), y=230, z=120))
    for sx in (-70, 70):
        for sy in (-120, 120):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 120), *GREEN), x=sx, y=sy, z=0))
    # Hanging rope reaching z=780
    parts.append(s3d.at(s3d.material(s3d.box("hanging_rope", 16, 16, 220), *ROPE), y=-200, z=560))
    return s3d.assembly("wf_carnival_pinata_donkey", *parts)
