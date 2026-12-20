"""Clear counter jar filled with colorful folded cocktail parasols."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
PINK = ("fabric", "#ff4e8a")
CYAN = ("fabric", "#48e8ff")
YELLOW = ("fabric", "#ffe45e")


def build():
    with s3d.facets(12):
        jar = s3d.at(s3d.material(s3d.cylinder("umbrella_jar", 92, 110), *GLASS), z=0)
        parasols = []
        for i, (mat, dx, dy, h) in enumerate([
            (PINK, -16, -10, 164),
            (CYAN, 16, -8, 152),
            (YELLOW, 0, 16, 158),
        ]):
            parasols.append(s3d.at(s3d.material(s3d.cone(f"umb_{i}", 14, h, d2=4), *mat), x=dx, y=dy, z=20))
    return s3d.assembly("bar_umbrella_jar", jar, *parasols)
