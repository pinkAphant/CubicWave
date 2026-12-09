"""Stylized low-poly trophy case (hall of fame plaque) seated at z=0."""
import sand3d as s3d

W, D, H = 1450, 520, 1950
MARBLE = ("marble", "#dcd8d0")
BRASS = ("brass", "#c89838")
GLASS = ("glass", "#cfe8f0")


def build():
    parts = []
    # Angled marble wall-style floor stand
    parts.append(s3d.at(s3d.material(s3d.box("marble_stand", W, D, 120), *MARBLE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("marble_back", W, 120, H - 120), *MARBLE), y=D // 2 - 60, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("marble_side_l", 120, D - 120, H - 120), *MARBLE), x=-(W // 2 - 60), y=-60, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("marble_side_r", 120, D - 120, H - 120), *MARBLE), x=W // 2 - 60, y=-60, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("marble_top", W, D - 120, 120), *MARBLE), y=-60, z=H - 120))
    # 12 raised brass engraved inductee plates
    for i in range(12):
        px = -525 + (i % 4) * 350
        pz = 300 + (i // 4) * 420
        parts.append(s3d.at(s3d.material(s3d.box(f"plaque_{i}", 280, 24, 220), *BRASS), x=px, y=180, z=pz))
    # Front glass pane
    parts.append(s3d.at(s3d.material(s3d.box("front_glass", W - 240, 16, H - 240), *GLASS), y=-220, z=120))
    return s3d.assembly("ev_trophy_case_hall_of_fame_plaque", *parts)
