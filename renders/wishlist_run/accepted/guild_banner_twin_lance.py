"""Twin-Lance War Standard 920x480x2360 mm seated at z=0: stone socket, two angled steel lances, twin swallowtail pennants."""
import sand3d as s3d

ROCK = ("rock", "#686C72")
STEEL = ("steel", "#8C96A0")
FABRIC = ("fabric", "#224888")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("socket_base", 420, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("socket_collar", 260, 140), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lance_l", 44, 2100), *STEEL), x=-180, z=120, ry=-10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lance_r", 44, 2100), *STEEL), x=180, z=120, ry=10))
        parts.append(s3d.at(s3d.material(s3d.cone("spear_l", 0, 220, d2=60), *STEEL), x=-363, z=2140))
        parts.append(s3d.at(s3d.material(s3d.cone("spear_r", 0, 220, d2=60), *STEEL), x=363, z=2140))
    parts.append(s3d.at(s3d.material(s3d.box("pennant_l", 340, 16, 560), *FABRIC), x=-330, z=1560, ry=-10))
    parts.append(s3d.at(s3d.material(s3d.box("pennant_r", 340, 16, 560), *FABRIC), x=330, z=1560, ry=10))
    return s3d.assembly("guild_banner_twin_lance", *parts)
