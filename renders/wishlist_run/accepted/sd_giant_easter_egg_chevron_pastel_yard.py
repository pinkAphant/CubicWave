"""Giant chevron-painted pastel Easter egg statue on a concrete lawn base."""
import sand3d as s3d

CONCRETE = ("concrete", "#EAE4DC")
EGG_BLUE = ("glossy_plastic", "#98D8F4")
CHEVRON_PINK = ("painted_metal", "#F4A8C8")
CHEVRON_YELLOW = ("painted_metal", "#F4E268")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(
            s3d.material(s3d.cylinder("concrete_lawn_base", 580, 60), *CONCRETE),
            z=0,
        )
        parts.append(base)

        # Faceted ovoid egg (d=520, h=760) seated atop base at z=60
        egg_profile = s3d.poly([
            (0, 0),
            (140, 0),
            (240, 180),
            (260, 380),
            (210, 600),
            (100, 740),
            (0, 760),
        ])
        egg = s3d.at(
            s3d.material(s3d.revolve("pastel_blue_egg", egg_profile), *EGG_BLUE),
            z=60,
        )
        parts.append(egg)

        # Pink and yellow chevron rings around the egg
        for idx, (rz, rd, mat) in enumerate([
            (240, 480, CHEVRON_PINK),
            (380, 520, CHEVRON_YELLOW),
            (520, 480, CHEVRON_PINK),
        ]):
            ring = s3d.at(
                s3d.material(s3d.cylinder(f"chevron_ring_{idx}", rd, 44), *mat),
                z=60 + rz,
            )
            parts.append(ring)

    return s3d.assembly("sd_giant_easter_egg_chevron_pastel_yard", *parts)
