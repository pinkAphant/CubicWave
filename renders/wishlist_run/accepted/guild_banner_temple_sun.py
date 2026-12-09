"""Temple Sunburst Standard 660x440x2300 mm seated at z=0."""
import sand3d as s3d

PLINTH = ("marble", "#E4E0D6")
POLE = ("brass", "#E2B44C")
CLOTH = ("fabric", "#F4F0E0")
TRIM = ("brass", "#E2B44C")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_base", 440, 120), *PLINTH), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_step", 300, 100), *PLINTH), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("banner_pole", 48, 2080), *POLE), z=220))
        parts.append(s3d.at(s3d.material(s3d.sphere("sun_disc", 160), *POLE), z=2140))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 660, 36, 44), *POLE), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("banner_cloth", 520, 24, 1120), *CLOTH), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("banner_trim_top", 540, 32, 48), *TRIM), z=1972))
    parts.append(s3d.at(s3d.material(s3d.box("banner_trim_bot", 540, 32, 48), *TRIM), z=876))
    return s3d.assembly("guild_banner_temple_sun", *parts)
