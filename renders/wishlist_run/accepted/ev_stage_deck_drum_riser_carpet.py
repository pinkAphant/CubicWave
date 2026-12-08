"""Stylized low-poly charcoal-carpeted drum riser stage deck with kick-stop rail."""
import sand3d as s3d

CARPET = ("fabric", "#282C32")
STEEL = ("steel", "#C8D0D8")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # 4 rubber leveling feet at z=0..40
    with s3d.facets(8):
        for i, (fx, fy) in enumerate(((-1080, -880), (1080, -880), (-1080, 880), (1080, 880))):
            foot = s3d.at(s3d.cylinder("rubber_foot_%d" % i, 64, 40), x=fx, y=fy, z=0)
            parts.append(s3d.material(foot, *RUBBER))

    # Main deck body at z=40..440
    deck = s3d.at(s3d.box("riser_deck_body", 2400, 2000, 400), z=40)
    parts.append(s3d.material(deck, *CARPET))

    # Steel kick-stop rail along front edge (y = -980, protruding 20 mm forward)
    rail = s3d.at(s3d.box("kick_stop_rail", 2360, 40, 40), y=-980, z=440)
    parts.append(s3d.material(rail, *STEEL))

    return s3d.assembly("ev_stage_deck_drum_riser_carpet", *parts)
