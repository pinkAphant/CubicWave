"""Stylized low-poly red carpet studio softbox stand with octagonal diffuser."""
import sand3d as s3d

STEEL = ("steel", "#24282E")
FABRIC = ("fabric", "#1E2024")
LIGHT = ("light", "#F8F8FF")
RED = ("fabric", "#C82828")


def build():
    parts = []
    with s3d.facets(12):
        # 3-leg black steel tripod stand seated at z=0
        for i, (lx, ly) in enumerate([(-320, -320), (320, -320), (0, 360)]):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{i}", 28, 1120), *STEEL),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

        hub = s3d.at(s3d.material(s3d.cylinder("tripod_hub", 80, 120), *STEEL), z=960)
        mast = s3d.at(s3d.material(s3d.cylinder("center_mast", 36, 1120), *STEEL), z=1020)
        parts.extend([hub, mast])

        # Octagonal black fabric softbox hood + glowing white diffuser face
        hood = s3d.at(
            s3d.material(s3d.cylinder("softbox_hood", 920, 220), *FABRIC),
            z=2030,
        )
        diffuser = s3d.at(
            s3d.material(s3d.cylinder("softbox_diffuser", 860, 24), *LIGHT),
            z=2010,
        )
        parts.extend([hood, diffuser])

    return s3d.assembly("ev_red_carpet_studio_softbox_stand", *parts)
