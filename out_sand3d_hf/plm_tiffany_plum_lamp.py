"""Fluted walnut and brass Tiffany-style table lamp with a faceted plum stained-glass dome shade."""
import sand3d as s3d

WALNUT = ("walnut", "#462A22")
BRASS = ("brass", "#C99A44")
PLUM_GLASS = ("glass", "#7B2C69")
AMBER_GLASS = ("glass", "#E6A145")
BULB = ("light", "#FFF0B3")


def build():
    parts = []
    with s3d.facets(12):
        # Stepped base, fluted stem, and brass finial
        base_pad = s3d.at(s3d.material(s3d.cylinder("lamp_base_pad", 210, 26), *WALNUT), z=0)
        base_bell = s3d.at(s3d.material(s3d.cone("lamp_base_bell", 170, 56, d2=84), *BRASS), z=26)
        stem = s3d.at(s3d.material(s3d.cylinder("lamp_fluted_stem", 46, 260), *WALNUT), z=82)
        neck = s3d.at(s3d.material(s3d.cylinder("lamp_brass_neck", 62, 34), *BRASS), z=342)
        bulb = s3d.at(s3d.material(s3d.sphere("lamp_warm_bulb", 72), *BULB), z=376)
        parts.extend([base_pad, base_bell, stem, neck, bulb])

        # Hollow revolved stained-glass plum shade (thick >= 12 mm wall)
        shade_profile = s3d.poly([
            (46, 170), (190, 0), (176, 0), (40, 156), (46, 170)
        ])
        shade = s3d.at(s3d.material(s3d.revolve("plum_stained_shade", shade_profile, 360), *PLUM_GLASS), z=330)
        parts.append(shade)

        # Amber rim band, spider rod & top brass cap finial
        spider_rod = s3d.at(s3d.material(s3d.cylinder("shade_spider_rod", 16, 130), *BRASS), z=370)
        rim_ring = s3d.at(s3d.material(s3d.torus("amber_rim_ring", 368, 16), *AMBER_GLASS), z=322)
        top_cap = s3d.at(s3d.material(s3d.cone("shade_brass_cap", 104, 34, d2=26), *BRASS), z=494)
        finial = s3d.at(s3d.material(s3d.sphere("top_finial_ball", 28), *BRASS), z=528)
        parts.extend([spider_rod, rim_ring, top_cap, finial])

    return s3d.assembly("plm_tiffany_plum_lamp", *parts)
