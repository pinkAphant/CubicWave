"""Gothic oval mirror with bone-and-rose frame and spectral silhouette."""
import sand3d as s3d

STEEL = ("steel", "#27272A")
GLASS = ("glass", "#BAE6FD")
GHOST = ("light", "#38BDF8")
ROSE = ("painted_metal", "#BE123C")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mirror_foot", 220, 24), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mirror_stem", 42, 120), *STEEL), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oval_frame_outer", 420, 28), *STEEL), y=14, z=410, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mirror_pane", 350, 12), *GLASS), y=-10, z=410, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ghostly_silhouette", 110, 10), *GHOST), y=-18, z=390, rx=90))
        for x in (-170, 170):
            parts.append(s3d.at(s3d.material(s3d.box(f"rose_frame_{x}", 24, 24, 120), *ROSE), x=x, y=-18, z=410))
    return s3d.assembly("hallow_mirror_haunted_oval", *parts)
