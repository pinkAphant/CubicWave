"""Korean red-and-blue silk cheongsachorong lantern seated at z=0."""
import sand3d as s3d

FABRIC_RED = ("fabric", "#d62424")
FABRIC_BLUE = ("fabric", "#28589a")
WALNUT = ("walnut", "#4a2b1a")


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal walnut base ring seated at z=0
        base_ring = s3d.at(
            s3d.material(s3d.cylinder("lantern_base_ring", 240, 24), *WALNUT),
            z=0,
        )
        # Lower blue silk shade (z=24..180)
        lower_shade = s3d.at(
            s3d.material(s3d.cylinder("lower_blue_shade", 220, 156), *FABRIC_BLUE),
            z=24,
        )
        # Upper red silk shade (z=180..336)
        upper_shade = s3d.at(
            s3d.material(s3d.cylinder("upper_red_shade", 220, 156), *FABRIC_RED),
            z=180,
        )
        # Walnut top cap (z=336..360)
        top_cap = s3d.at(
            s3d.material(s3d.cylinder("lantern_top_cap", 240, 24), *WALNUT),
            z=336,
        )
        parts.extend([base_ring, lower_shade, upper_shade, top_cap])

    # Hanging cord & tassel reaching z=560
    with s3d.facets(6):
        cord = s3d.at(
            s3d.material(s3d.cylinder("hanging_cord", 16, 120), *WALNUT),
            z=360,
        )
        tassel = s3d.at(
            s3d.material(s3d.cylinder("tassel_bell", 48, 80), *FABRIC_RED),
            z=480,
        )
        parts.extend([cord, tassel])

    return s3d.assembly("wf_korean_cheongsachorong_lantern", *parts)
