"""Stylized low-poly ring toss stall (balloon dart wall) seated at z=0."""
import sand3d as s3d

COUNTER = ("painted_metal", "#2A68A8")
FRAME = ("painted_metal", "#D83832")
ACCENT = ("painted_metal", "#E8C028")
TRIM = ("painted_metal", "#F4F2EC")
GLOW = ("light", "#FFE45E")
GLASS = ("glass", "#D8EEF4")
STEEL = ("steel", "#2E333B")
BRASS = ("brass", "#C99A3E")


def build():
    parts = []
    # Main counter body seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("counter_body", 2400, 1200, 880), *COUNTER), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 2480, 1280, 60), *TRIM), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", 2400, 80, 1560), *FRAME), y=560, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("sign_board", 1800, 60, 320), *ACCENT), y=540, z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("sign_glow", 1640, 20, 180), *GLOW), y=504, z=2250))
    return s3d.assembly("ev_ring_toss_stall_balloon_dart_wall", *parts)
