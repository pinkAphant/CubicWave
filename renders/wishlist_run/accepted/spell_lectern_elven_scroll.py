"""Elven Silver Scroll Easel 660x540x1300 mm seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#CFD8E0")
WALNUT = ("walnut", "#5E3E28")
PARCH = ("fabric", "#F0EAD8")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-240, -180), (240, -180), (0, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 36, 920), *CHROME), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_shelf", 660, 540, 44), *WALNUT), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("back_rail", 620, 36, 360), *WALNUT), y=220, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("parchment", 520, 24, 340), *PARCH), y=180, z=950, rx=-10))
    return s3d.assembly("spell_lectern_elven_scroll", *parts)
