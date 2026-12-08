"""Boy's Day kabuto samurai helmet on wooden box seated at z=0."""
import sand3d as s3d

HELMET = ("painted_metal", "#22252A")
BRASS = ("brass", "#E2B644")
WOOD = ("walnut", "#5A3822")
LACE = ("fabric", "#B82E2E")


def build():
    parts = []
    with s3d.facets(12):
        # Wooden display box base (440 x 400 x 120 at z=0)
        box_base = s3d.at(s3d.material(s3d.box("display_box_base", 440, 400, 120), *WOOD), z=0)
        parts.append(box_base)

        # Riveted dome helmet bowl (z=120..320)
        bowl = s3d.at(s3d.material(s3d.dome("kabuto_dome", 320, 200), *HELMET), z=120)
        parts.append(bowl)

        # Fanned shikoro neck guard skirt (z=120..220)
        shikoro = s3d.at(s3d.material(s3d.cone("shikoro_skirt", 380, 100, d2=300), *HELMET), z=120)
        parts.append(shikoro)

        # Sweeping brass crescent crest maedate (z=320..560)
        for side, sx in [("left", -1), ("right", 1)]:
            horn = s3d.at(
                s3d.material(s3d.box(f"crest_horn_{side}", 24, 24, 240), *BRASS),
                x=sx * 110,
                y=-40,
                z=320,
                ry=sx * 24,
            )
            parts.append(horn)
        crossbar = s3d.at(s3d.material(s3d.box("crest_crossbar", 240, 24, 24), *BRASS), y=-40, z=536)
        parts.append(crossbar)

    return s3d.assembly("wf_jp_kabuto_helmet_display", *parts)
