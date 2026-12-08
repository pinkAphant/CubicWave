"""Hexagonal imperial palace lantern with red-lacquer frame, glowing parchment, brass finials, and silk tassel."""
import sand3d as s3d

WIDTH = 420
DEPTH = 420
HEIGHT = 620

RED_LACQUER = ("painted_metal", "#B82020")
PARCHMENT = ("light", "#FF9D3B")
BRASS = ("brass", "#D6A84A")
SILK = ("fabric", "#C82828")


def build():
    parts = []
    with s3d.facets(6):
        # Hexagonal base plinth (z=0..40)
        base_plinth = s3d.at(
            s3d.material(s3d.cylinder("lantern_base_plinth", 260, 40), *RED_LACQUER),
            z=0,
        )
        # Glowing hexagonal parchment core (z=120..380)
        parchment_core = s3d.at(
            s3d.material(s3d.cylinder("lantern_parchment_core", 220, 260), *PARCHMENT),
            z=120,
        )
        # Six red-lacquer corner posts (z=40..420)
        for i in range(6):
            post = s3d.at(
                s3d.material(s3d.box(f"lantern_frame_post_{i}", 24, 24, 380), *RED_LACQUER),
                x=118,
                z=40,
                rz=i * 60,
            )
            parts.append(post)

        # Lower & upper hexagonal red-lacquer collars (z=40..120 and z=380..420)
        lower_collar = s3d.at(
            s3d.material(s3d.cylinder("lantern_lower_collar", 260, 80), *RED_LACQUER),
            z=40,
        )
        upper_collar = s3d.at(
            s3d.material(s3d.cylinder("lantern_upper_collar", 260, 40), *RED_LACQUER),
            z=380,
        )
        # Upturned hexagonal eave roof (z=420..520)
        eave_roof = s3d.at(
            s3d.material(s3d.cone("lantern_eave_roof", 420, 100, d2=120), *RED_LACQUER),
            z=420,
        )
        # Brass finial crown (z=520..580)
        finial_crown = s3d.at(
            s3d.material(s3d.cone("lantern_brass_finial", 120, 60, d2=24), *BRASS),
            z=520,
        )
        parts.extend([base_plinth, parchment_core, lower_collar, upper_collar, eave_roof, finial_crown])

    # Brass corner finials on eave rim (z=420..480)
    with s3d.facets(4):
        for i in range(6):
            finial = s3d.at(
                s3d.material(s3d.cylinder(f"lantern_eave_finial_{i}", 20, 60), *BRASS),
                x=190,
                z=420,
                rz=i * 60,
            )
            parts.append(finial)

    # Hanging silk tassel below base (z=0..40)
    with s3d.facets(6):
        tassel_cord = s3d.at(
            s3d.material(s3d.cylinder("lantern_tassel_cord", 16, 40), *SILK),
            z=0,
        )
        tassel_bell = s3d.at(
            s3d.material(s3d.cone("lantern_tassel_bell", 48, 40, d2=16), *SILK),
            z=0,
        )
        parts.extend([tassel_cord, tassel_bell])

    return s3d.assembly("wf_lny_lantern_palace_hex", *parts)
