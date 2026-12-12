"""mt_track_stadium_wall_fence - 6000 x 500 x 3000 mm concrete stadium wall with catch fence.

Concrete wall (z 0..1400) with a sponsor band proud of the sides along the base, seven steel
posts sunk 20 mm into the wall top, red/white fence panels between the posts and a top rail.
One connected island.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8f8d88")
BAND = ("painted_metal", "#c0262d")
STEEL = ("steel", "#9aa0a6")
RED = ("fabric", "#d12a2a")
WHITE = ("fabric", "#f2f2f2")

POST_X = [-2900, -1950, -950, 0, 950, 1950, 2900]


def build():
    parts = []
    wall = s3d.at(s3d.box("wall", 6000, 500, 1400), z=0)
    parts.append(s3d.material(wall, *CONCRETE))
    band = s3d.at(s3d.box("sponsor_band", 5980, 520, 400), z=0)
    parts.append(s3d.material(band, *BAND))

    for k, x in enumerate(POST_X):
        post = s3d.at(s3d.box(f"post_{k}", 80, 80, 1620), x=x, z=1380)
        parts.append(s3d.material(post, *STEEL))

    for k in range(len(POST_X) - 1):
        x0, x1 = POST_X[k], POST_X[k + 1]
        w = (x1 - x0) + 40  # 20 mm into each post
        panel = s3d.at(s3d.box(f"fence_panel_{k}", w, 20, 1400), x=(x0 + x1) // 2, z=1500)
        parts.append(s3d.material(panel, *(RED if k % 2 == 0 else WHITE)))

    rail = s3d.at(s3d.box("top_rail", 5860, 60, 60), z=2940)
    parts.append(s3d.material(rail, *STEEL))
    return s3d.assembly("mt_track_stadium_wall_fence", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/mt_track_stadium_wall_fence.glb")
