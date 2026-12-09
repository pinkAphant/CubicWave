"""Winter snow globe with polar bear and cub on faceted ice floe (125x125x160 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#1E3A8A")
GLASS = ("glass", "#E6F4F8")
SNOW = ("snow", "#FAF7F2")
ICE = ("snow", "#DCEEF5")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("glacier_base", 125, 42), *CERAMIC), z=0)
        snow_mound = s3d.at(s3d.material(s3d.dome("snow_mound", 100, 22), *SNOW), z=42)
        globe = s3d.at(s3d.material(s3d.sphere("glass_globe", 125), *GLASS), z=42)

    # Polar bear and cub on the snow mound
    with s3d.facets(8):
        bear_body = s3d.at(s3d.material(s3d.sphere("polar_bear_body", 46), *SNOW), x=-12, z=58)
        bear_head = s3d.at(s3d.material(s3d.sphere("polar_bear_head", 28), *SNOW), x=-32, z=82)
        cub_body = s3d.at(s3d.material(s3d.sphere("polar_cub_body", 28), *SNOW), x=22, z=58)
        cub_head = s3d.at(s3d.material(s3d.sphere("polar_cub_head", 18), *SNOW), x=32, z=74)

    # Faceted ice shard rising behind the bear
    ice_shard = s3d.at(s3d.material(s3d.cone("ice_shard", 34, 62, d2=6), *ICE), x=26, y=14, z=58)

    return s3d.assembly(
        "xmas_snow_globe_polar_bear",
        base, snow_mound, globe, bear_body, bear_head, cub_body, cub_head, ice_shard,
    )
