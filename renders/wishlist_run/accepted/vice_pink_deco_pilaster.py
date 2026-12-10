"""Vice City C12 ocean_pink deco pilaster seated at z=0: pastel flamingo pink and crisp white stucco stepped Art Deco corner pilaster column with fluted vertical ribs."""
import sand3d as s3d

PINK = ("painted_metal", "#F294B0")
WHITE = ("painted_metal", "#F4F4F6")
TRIM = ("painted_metal", "#E87A9E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_1", 550, 120), *WHITE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_2", 460, 100), *PINK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaft_main", 380, 1920), *PINK), z=220))
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flute_{i}", 44, 1840), *WHITE), x=190, z=260, rz=i * 45))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital_1", 460, 90), *WHITE), z=2140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital_2", 520, 70), *TRIM), z=2230))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_cap", 420, 100), *WHITE), z=2300))
    return s3d.assembly("vice_pink_deco_pilaster", *parts)
