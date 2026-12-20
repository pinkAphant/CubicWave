"""Ruby Chalice & Gem Hoard 680x580x440 mm seated at z=0: velvet cushion, brass chalice, faceted gems."""
import sand3d as s3d

VELVET = ("velvet", "#781828")
BRASS = ("brass", "#E8BE48")
RUBY = ("light", "#FF3858")
CYAN = ("light", "#38E8FF")


def build():
    parts = []
    with s3d.facets(10):
        cushion = s3d.at(s3d.material(s3d.cylinder("velvet_cushion", 580, 120), *VELVET), z=0)
        parts.append(cushion)
        # tall brass chalice
        foot = s3d.at(s3d.material(s3d.cylinder("chalice_foot", 200, 30), *BRASS), z=120)
        stem = s3d.at(s3d.material(s3d.cylinder("chalice_stem", 56, 150), *BRASS), z=150)
        cup = s3d.at(s3d.material(s3d.cone("chalice_cup", 90, 140, d2=240), *BRASS), z=300)
        parts += [foot, stem, cup]
        # faceted gems around the chalice
        for i, (gx, gy, mat) in enumerate([(-180, -60, RUBY), (180, -60, CYAN), (0, -180, RUBY), (-120, 140, CYAN), (120, 140, RUBY)]):
            gem = s3d.at(s3d.material(s3d.sphere(f"gem_{i}", 90), *mat), x=gx, y=gy, z=120)
            parts.append(gem)
    return s3d.assembly("treasure_ruby_chalice_hoard", *parts)
