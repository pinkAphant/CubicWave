"""Tavern Ale-Guild standing banner with oak barrel base and amber fabric crest."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
AMBER = ("fabric", "#C87228")
CREAM = ("fabric", "#F2E3C6")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []
    with s3d.facets(8):
        # Barrel base seated at z=0
        barrel = s3d.at(
            s3d.material(s3d.cylinder("oak_barrel_base", 320, 420), *OAK),
            x=0,
            y=0,
            z=0,
        )
        parts.append(barrel)

        # Oak post rising from barrel base
        post = s3d.at(
            s3d.material(s3d.cylinder("banner_oak_post", 48, 1880), *OAK),
            x=0,
            y=0,
            z=420,
        )
        parts.append(post)

        # Crossbar at top
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("banner_crossbar", 32, 620), *OAK),
            x=-310,
            y=0,
            z=2080,
            ry=90,
        )
        parts.append(crossbar)

        # Amber fabric banner hanging from crossbar
        banner = s3d.at(
            s3d.material(s3d.box("amber_banner_cloth", 440, 20, 1180), *AMBER),
            x=0,
            y=0,
            z=880,
        )
        parts.append(banner)

        # Embroidered cream tankard crest on banner
        crest_body = s3d.at(
            s3d.material(s3d.box("tankard_crest_body", 140, 14, 160), *CREAM),
            x=0,
            y=-14,
            z=1420,
        )
        crest_handle = s3d.at(
            s3d.material(s3d.box("tankard_crest_handle", 60, 14, 100), *CREAM),
            x=95,
            y=-14,
            z=1460,
        )
        parts.extend([crest_body, crest_handle])

        # Brass finial on top of post
        finial = s3d.at(
            s3d.material(s3d.sphere("brass_post_finial", 64), *BRASS),
            x=0,
            y=0,
            z=2280,
        )
        parts.append(finial)

    return s3d.assembly("guild_banner_tavern_crest", *parts)
