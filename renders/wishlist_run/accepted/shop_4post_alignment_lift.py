"""shop_4post_alignment_lift — 3180x5240x2240 mm 4-post drive-on alignment car lift seated at z=0.

Four `painted_metal` (#c83428) corner posts supporting twin `steel` (#383c42) runway decks,
approach ramps, and a rolling bridge jack (`s3d.facets(10)`).
`deck_raise` (prismatic Z, 0..1200 mm) lifts both runway decks together.
"""
import sand3d as s3d

RED = ("painted_metal", "#c83428")
DECK = ("steel", "#383c42")
RAMP = ("steel", "#5a6068")
JACK = ("painted_metal", "#d8a828")

POST_X = 1320
POST_Y = 1900
POST_H = 2240


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            tag = f"{'l' if sx < 0 else 'r'}_{'f' if sy < 0 else 'b'}"
            parts.append(s3d.at(s3d.material(s3d.box(f"lift_post_{tag}", 220, 220, POST_H), *RED),
                                x=sx * POST_X, y=sy * POST_Y, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"post_foot_{tag}", 320, 320, 40), *DECK),
                                x=sx * POST_X, y=sy * POST_Y, z=0))

    # runway decks + approach ramps on the moving carriage
    decks = []
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        deck = s3d.at(s3d.material(s3d.box(f"runway_deck_{tag}", 620, 3400, 60), *DECK),
                      x=sx * 700, y=0, z=880)
        ramp = s3d.at(s3d.material(s3d.wedge(f"approach_ramp_{tag}", 620, 700, 880, top=60), *RAMP),
                      x=sx * 700, y=-2070, z=0)
        decks.extend([deck, ramp])
    carriage = s3d.group("lift_carriage", *decks)
    s3d.joint("deck_raise", carriage, on=s3d.bbox(parts[0], "+Z"),
              kind="prismatic", axis="Z", range=(0, 1200))
    parts.append(carriage)

    # rolling bridge jack between the runways
    with s3d.facets(10):
        jack = s3d.material(s3d.cylinder("bridge_jack", 160, 820), *JACK)
    parts.append(s3d.at(jack, x=0, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jack_base", 420, 420, 60), *DECK), x=0, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jack_saddle", 500, 200, 60), *JACK), x=0, y=0, z=820))

    return s3d.assembly("shop_4post_alignment_lift", *parts)
