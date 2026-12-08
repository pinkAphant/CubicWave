"""Stacked Cellar Wine Barrel Rack 1360x740x1480 mm seated at z=0: heavy oak timber stillage holding three walnut wine casks in two tiers (s3d.facets(12))."""
import sand3d as s3d

OAK = ("oak", "#5E3E26")
WALNUT = ("walnut", "#543420")
IRON = ("steel", "#3A3E44")


def build():
    parts = []
    # Heavy oak stillage frame
    for sx in (-620, 620):
        for sy in (-310, 310):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 90, 90, 1480), *OAK), x=sx, y=sy, z=0))
    for z in (120, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{z}", 1360, 740, 60), *OAK), z=z))
    # Three walnut wine casks in two tiers
    with s3d.facets(12):
        for i, (cx, cz) in enumerate(((-400, 180), (0, 180), (400, 180), (-200, 820), (200, 820))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cask_{i}", 340, 560), *WALNUT), x=cx, z=cz, ry=90))
    return s3d.assembly("tavern_stacked_wine_rack", *parts)
