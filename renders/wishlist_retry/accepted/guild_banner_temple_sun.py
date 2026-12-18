"""Temple Sunburst Standard 660x440x2300 mm: white marble plinth, brass sun-disc pole, radiant gold-trimmed cloth."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 660, 440, 2300
MARBLE = ("marble", "#e4e0d6")
BRASS = ("brass", "#e2b44c")
FABRIC = ("fabric", "#f4f0e0")
GOLD = ("brass", "#d8a84e")


def build():
    plinth = s3d.chamfer(s3d.box("marble_plinth", WIDTH, DEPTH, 120), 12)
    plinth = s3d.at(plinth, z=0)
    s3d.material(plinth, *MARBLE)

    with s3d.facets(10):
        pole = s3d.at(s3d.cylinder("brass_pole", 48, HEIGHT - 120), z=120)
        s3d.material(pole, *BRASS)
        disc = s3d.at(s3d.cylinder("sun_disc", 220, 24), z=HEIGHT - 220)
        disc = s3d.at(disc, rx=90)
        s3d.material(disc, *BRASS)

    cloth = s3d.at(s3d.box("banner_cloth", 420, 14, 960), x=210, z=1240)
    cloth = s3d.chamfer(cloth, 6)
    s3d.material(cloth, *FABRIC)

    trim_top = s3d.at(s3d.box("banner_trim_top", 440, 20, 40), x=210, z=2160)
    trim_bot = s3d.at(s3d.box("banner_trim_bot", 440, 20, 40), x=210, z=1240)
    s3d.material(trim_top, *GOLD)
    s3d.material(trim_bot, *GOLD)

    return s3d.assembly("guild_banner_temple_sun", plinth, pole, disc, cloth, trim_top, trim_bot)
