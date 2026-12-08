"""Haunted cheval floor mirror with spectral silhouette."""
import sand3d as s3d

WALNUT = ("walnut", "#342018")
GLASS = ("glass", "#7AB8C8")
GHOST = ("light", "#9AEFFF")

WIDTH = 720
DEPTH = 460
HEIGHT = 1780


def build():
    parts = []
    # Scrolled trestle feet seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_foot_{sx}", 120, DEPTH, 48), *WALNUT), x=sx * 290, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_scroll_{sx}", 48, 120, 120), *WALNUT), x=sx * 290, z=48))

    # Turned uprights
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 56, 56, 1612), *WALNUT), x=sx * 332, z=48))

    # Top and bottom frame rails
    parts.append(s3d.at(s3d.material(s3d.box("bottom_rail", WIDTH, 56, 64), *WALNUT), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", WIDTH, 56, 64), *WALNUT), z=HEIGHT - 64))

    # Tilting oval mirror pane + glowing spectral silhouette
    pane = s3d.at(s3d.material(s3d.box("mirror_pane", 608, 24, 1520), *GLASS), z=184)
    ghost = s3d.at(s3d.material(s3d.box("spectral_silhouette", 220, 12, 680), *GHOST), y=-18, z=420)
    mirror_group = s3d.group("mirror_tilt_group", pane, ghost)
    parts.append(s3d.joint("mirror_tilt", mirror_group, on=s3d.bbox(parts[3], "-Y-Z"), kind="revolute", axis="X", range=(-18, 18)))

    return s3d.assembly("sd_ghost_mirror_prop_haunted_cheval_oval", *parts)
