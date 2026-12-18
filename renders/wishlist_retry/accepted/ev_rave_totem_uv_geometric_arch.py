"""Stylized low-poly rave portal arch totem with UV-reactive neon ribs."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#201830")
NEON_VIOLET = ("light", "#9840FF")
NEON_CYAN = ("light", "#24E8FF")


def build():
    parts = []
    # Twin faceted portal pillars seated at z=0
    with s3d.facets(8):
        for side, sx in [("left", -1060), ("right", 1060)]:
            base = s3d.at(
                s3d.material(s3d.cylinder(f"portal_base_{side}", 340, 120), *DARK_METAL),
                x=sx,
                z=0,
            )
            pillar = s3d.at(
                s3d.material(s3d.cylinder(f"portal_pillar_{side}", 240, 2180), *DARK_METAL),
                x=sx,
                z=120,
            )
            rib = s3d.at(
                s3d.material(s3d.cylinder(f"portal_neon_rib_{side}", 264, 2040), *NEON_VIOLET),
                x=sx,
                z=160,
            )
            parts.extend([base, pillar, rib])

    # Sweeping faceted polygonal arch crown (2600 mm wide, 2750 mm tall)
    arch_outer = s3d.at(
        s3d.material(s3d.box("portal_arch_outer", 2600, 260, 460), *DARK_METAL),
        z=2290,
    )
    arch_cut = s3d.at(
        s3d.box("portal_arch_cut", 2040, 300, 360),
        z=2290,
    )
    arch = s3d.cut(arch_outer, arch_cut)
    parts.append(arch)

    # Glowing UV neon crest arch on top
    with s3d.facets(8):
        crest = s3d.at(
            s3d.material(s3d.torus("uv_crest_arch", 2120, 60), *NEON_CYAN),
            z=2690,
            rx=90,
        )
        parts.append(crest)

    return s3d.assembly("ev_rave_totem_uv_geometric_arch", *parts)
