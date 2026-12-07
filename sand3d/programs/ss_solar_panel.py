"""ss_solar_panel — 3 m wing, 3000 x 100 x 1500 mm.

Slate spine (3000x100x100 at z 700..800, 5 mm proud front and back of the
arrays) clamps two indigo arrays (1450x90x1500 at x -1500..-50 / 50..1500).
Four silver busbars (20x10 strips at y 40..50, +-350 mm off each array
centre, z 2..1498 to keep 2 mm seams off the array faces) run the array
backs and pass the spine through cut reliefs; collider-free.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
BUSBAR_STEEL = ("steel", "#d8dce2")

PIECE_META = {"no_collider": ["panel_busbars"]}


def build():
    # spine with reliefs where each busbar crosses its back face
    spine = s3d.material(s3d.at(s3d.box("panel_spine", 3000, 100, 100), z=700), *SLATE)
    reliefs = [s3d.at(s3d.box(f"busbar_relief_{x}", 24, 24, 104), x=x, y=44, z=698)
               for x in (-1125, -425, 425, 1125)]
    spine = s3d.cut(spine, *reliefs)

    # twin indigo arrays, 100 mm centre gap over the spine
    array_l = s3d.material(
        s3d.at(s3d.box("panel_array_l", 1450, 90, 1500), x=-775),
        "painted_metal", "#1E2B48", roughness=0.55)
    array_r = s3d.material(
        s3d.at(s3d.box("panel_array_r", 1450, 90, 1500), x=775),
        "painted_metal", "#1E2B48", roughness=0.55)

    # silver busbars on the array backs, joined into one collider-free part
    busbars = None
    for i, x in enumerate((-1125, -425, 425, 1125)):
        bar = s3d.material(
            s3d.at(s3d.box("panel_busbars" if busbars is None else f"busbar_{i}",
                           20, 10, 1496), x=x, y=45, z=2), *BUSBAR_STEEL)
        busbars = bar if busbars is None else s3d.join(busbars, bar)

    return s3d.assembly("ss_solar_panel", spine, array_l, array_r, busbars)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_solar_panel_3m.glb")
