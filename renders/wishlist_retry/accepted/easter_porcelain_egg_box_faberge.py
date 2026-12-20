"""Jeweled Faberge-style hinged trinket egg on a brass tripod stand."""
import sand3d as s3d

BRASS = ("brass", "#D4A843")
COBALT = ("ceramic", "#2563EB")
CRYSTAL = ("glass", "#E0F2FE")


def build():
    parts = []
    with s3d.facets(8):
        # Brass tripod cradle seated at z=0
        for i, (lx, ly) in enumerate([(-28, -28), (28, -28), (0, 32)]):
            leg = s3d.at(
                s3d.material(s3d.cone(f"tripod_leg_{i}", 14, 42, d2=10), *BRASS),
                x=lx,
                y=ly,
                z=0,
            )
            parts.append(leg)

        cradle_ring = s3d.at(
            s3d.material(s3d.torus("brass_cradle_ring", 64, 10), *BRASS),
            z=36,
        )
        parts.append(cradle_ring)

        # Enameled cobalt lower egg body (z=40..96)
        lower_egg = s3d.at(
            s3d.material(s3d.cone("cobalt_lower_egg", 58, 56, d2=82), *COBALT),
            z=40,
        )
        parts.append(lower_egg)

        # Crystal equatorial band (z=96..108)
        crystal_band = s3d.at(
            s3d.material(s3d.cylinder("crystal_equator_band", 84, 12), *CRYSTAL),
            z=96,
        )
        parts.append(crystal_band)

        # Hinged upper cobalt egg lid (z=108..145)
        upper_lid = s3d.at(
            s3d.material(s3d.cone("cobalt_upper_lid", 82, 37, d2=24), *COBALT),
            z=108,
        )
        lid_finial = s3d.at(
            s3d.material(s3d.sphere("lid_brass_finial", 14), *BRASS),
            z=131,
        )
        lid_group = s3d.group("lid_group", upper_lid, lid_finial)
        parts.append(s3d.joint("lid_hinge", lid_group, on=s3d.bbox(crystal_band, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("easter_porcelain_egg_box_faberge", *parts)
