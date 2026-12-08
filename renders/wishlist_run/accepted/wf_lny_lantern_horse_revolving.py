"""Revolving trotting-horse lantern with walnut pedestal and glowing drum shade."""
import sand3d as s3d

WALNUT = ("walnut", "#4F2F1D")
LIGHT = ("light", "#FFE49C")
IRON = ("painted_metal", "#22252A")

WIDTH = 380
DEPTH = 380
HEIGHT = 560


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal walnut pedestal seated at z=0
        pedestal = s3d.at(
            s3d.material(s3d.cylinder("walnut_pedestal", 260, 120), *WALNUT),
            z=0,
        )
        parts.append(pedestal)

        # Glowing translucent drum shade
        shade = s3d.at(
            s3d.material(s3d.cylinder("lantern_drum_shade", 320, 280), *LIGHT),
            z=120,
        )
        parts.append(shade)

        # Top walnut cap
        cap = s3d.at(
            s3d.material(s3d.cylinder("lantern_top_cap", 340, 40), *WALNUT),
            z=400,
        )
        finial = s3d.at(
            s3d.material(s3d.cone("lantern_finial", 120, 120, d2=24), *WALNUT),
            z=440,
        )
        parts.extend([cap, finial])

    # Inner painted_metal silhouette rotor ring on revolve_rotor joint
    with s3d.facets(8):
        rotor_ring = s3d.at(
            s3d.material(s3d.tube("horse_silhouette_rotor", 220, 180, 180), *IRON),
            z=170,
        )
    rotor = s3d.group("revolving_horse_rotor", rotor_ring)
    s3d.at(rotor, z=0)
    s3d.joint(
        "revolve_rotor",
        rotor,
        on=s3d.bbox(pedestal, "+Z"),
        kind="revolute",
        axis="Z",
        range=(0, 360),
    )
    parts.append(rotor)

    return s3d.assembly("wf_lny_lantern_horse_revolving", *parts)
