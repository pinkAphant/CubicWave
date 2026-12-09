"""Pastel cottage birdhouse on a garden post with a climbing vine."""
import sand3d as s3d

PINE = ("pine", "#EAE4DA")
ROCK = ("rock", "#7A7D80")
METAL = ("painted_metal", "#98D8E4")
OAK = ("oak", "#7D5432")
LEAF = ("leaf", "#528436")

POST_H = 1280


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rock_collar", 220, 60), *ROCK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("garden_post", 100, 100, POST_H), *PINE), z=60))

    # Gabled birdhouse body (240 x 240 x 240) + pitched roof
    body = s3d.at(s3d.material(s3d.box("birdhouse_body", 240, 240, 240), *PINE), z=POST_H + 60)
    roof = s3d.at(s3d.material(s3d.wedge("birdhouse_roof", 280, 280, 120), *METAL), z=POST_H + 300)
    parts.extend([body, roof])

    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_perch", 24, 90), *OAK), x=0, y=-120, z=POST_H + 120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("entry_hole", 56), *OAK), x=0, y=-120, z=POST_H + 180))

    # Climbing vine wrapping the post
    with s3d.facets(6):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"vine_leaf_{i}", 44), *LEAF), x=55, y=0, z=200 + i * 180))
    return s3d.assembly("sd_birdhouse_arbor_cottage_post_garden", *parts)
