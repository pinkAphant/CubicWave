"""Sculpted ceramic skull-base novelty water pipe seated at z=0 with glass rising neck tube and brass downstem."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E8E2D4")
GLASS = ("glass", "#D4EEF4")
BRASS = ("brass", "#C49C42")
DARK = ("ceramic", "#222428")


def build():
    parts = []
    with s3d.facets(8):
        # Sculpted ceramic skull base seated at z=0
        skull_base = s3d.at(
            s3d.material(s3d.sphere("skull_base", 148), *CERAMIC),
            z=0,
        )
        parts.append(skull_base)

        # Eye sockets and nasal cavity carved into front (-Y)
        eye_l = s3d.at(s3d.material(s3d.sphere("eye_socket_l", 36), *DARK), x=-32, y=-58, z=76)
        eye_r = s3d.at(s3d.material(s3d.sphere("eye_socket_r", 36), *DARK), x=32, y=-58, z=76)
        nose = s3d.at(s3d.material(s3d.wedge("nasal_cavity", 24, 24, 28), *DARK), y=-62, z=48)
        parts.extend([eye_l, eye_r, nose])

        # Glass rising neck tube
        neck = s3d.at(
            s3d.material(s3d.tube("glass_neck_tube", 48, 34, 180), *GLASS),
            x=0,
            y=18,
            z=150,
        )
        # Brass downstem connecting skull chamber to glass neck
        downstem = s3d.at(
            s3d.material(s3d.cylinder("brass_downstem", 16, 110), *BRASS),
            x=0,
            y=18,
            z=68,
        )
        parts.extend([neck, downstem])

    return s3d.assembly("bong_skull_base", *parts)
