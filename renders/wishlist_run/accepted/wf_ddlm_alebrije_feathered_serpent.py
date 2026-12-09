"""Coiled feathered-serpent alebrije with fanned crest collar and rattle tail."""
import sand3d as s3d

EMERALD = ("painted_metal", "#24A148")
GOLD = ("painted_metal", "#E8B830")
CORAL = ("painted_metal", "#E85D4E")
OBSIDIAN = ("painted_metal", "#1E222A")


def build():
    parts = []
    with s3d.facets(12):
        # Coiled serpent base at z=0
        coil = s3d.at(s3d.material(s3d.torus("serpent_coil", 280, 76), *EMERALD), z=38)
        parts.append(coil)
        coil_top = s3d.at(s3d.material(s3d.torus("serpent_coil_top", 210, 68), *EMERALD), z=96)
        parts.append(coil_top)

        # S-curved upright neck & head
        neck = s3d.at(s3d.material(s3d.cylinder("serpent_neck", 96, 260), *EMERALD), x=40, z=120, ry=-12)
        head = s3d.at(s3d.material(s3d.sphere("serpent_head", 124), *EMERALD), x=88, z=360)
        snout = s3d.at(s3d.material(s3d.box("serpent_snout", 76, 64, 48), *GOLD), x=136, z=396)
        parts.extend([neck, head, snout])

        # Fanned crest collar (7 radiating feathers)
        for i in range(7):
            ang = -60 + i * 20
            feather = s3d.at(
                s3d.material(s3d.box(f"crest_feather_{i}", 22, 14, 110), *(GOLD if i % 2 == 0 else CORAL)),
                x=88, y=48, z=420, ry=ang,
            )
            parts.append(feather)

        # Rattle tail curling outward
        with s3d.facets(8):
            tail = s3d.at(s3d.material(s3d.cone("rattle_tail", 64, 160, d2=24), *EMERALD), x=-120, y=-60, z=60, ry=65)
            rattle = s3d.at(s3d.material(s3d.sphere("rattle_bell", 56), *GOLD), x=-200, y=-80, z=110)
            parts.extend([tail, rattle])

    return s3d.assembly("wf_ddlm_alebrije_feathered_serpent", *parts)
