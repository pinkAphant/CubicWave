"""Carved wooden pouwhenua festival post with spiral relief carvings and paua-shell eyes."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
PINE = ("pine", "#8C5A34")
POTTERY = ("ceramic", "#B84A32")
POTTERY_DARK = ("ceramic", "#3A2820")
POTTERY_LIGHT = ("ceramic", "#E8E0D0")
GLASS = ("glass", "#229C8B")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_base", 480, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_shaft", 260, 1280), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_collar", 340, 80), *PINE), z=1400))
        parts.append(s3d.at(s3d.material(s3d.sphere("figure_head", 320), *OAK), z=1480))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 48), *GLASS), x=-65, y=-140, z=1640))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 48), *GLASS), x=65, y=-140, z=1640))
        parts.append(s3d.at(s3d.material(s3d.cone("crown_spike", 180, 350, d2=20), *POTTERY), z=1800))
    return s3d.assembly("wf_maori_carved_tekoteko_post", *parts)
