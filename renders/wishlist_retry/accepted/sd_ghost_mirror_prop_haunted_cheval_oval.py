"""Haunted cheval floor mirror with spectral silhouette (720x460x1780mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#342018")
GLASS = ("glass", "#7AB8C8")
GHOST = ("light", "#9AEFFF")


def build():
    parts = []
    # Scrolled trestle feet + turned uprights
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_foot_{sx}", 120, 460, 60), *WALNUT), x=sx * 280, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 60, 60, 1720), *WALNUT), x=sx * 330, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("mirror_bottom_rail", 600, 60, 60), *WALNUT), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("mirror_top_rail", 600, 60, 60), *WALNUT), z=1720))
    # Tilting oval mirror pane + glowing spectral silhouette
    pane = s3d.at(s3d.material(s3d.box("mirror_pane", 600, 20, 1540), *GLASS), z=180)
    ghost = s3d.at(s3d.material(s3d.box("spectral_silhouette", 180, 12, 420), *GHOST), y=-16, z=520)
    tilt_grp = s3d.group("mirror_tilt_group", pane, ghost)
    parts.append(s3d.joint("mirror_tilt", tilt_grp, on=s3d.bbox(parts[3], "-Y-Z"), axis="X", range=(-15, 20)))
    return s3d.assembly("sd_ghost_mirror_prop_haunted_cheval_oval", *parts)
