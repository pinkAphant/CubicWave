"""Twelve-sided cul-de-sac planter island with mounded soil and turf."""
import sand3d as s3d

COBBLE = ("rock", "#706d67")
GRANITE = ("rock", "#96928a")
SOIL = ("soil", "#5a4738")
GRASS = ("grass", "#4f7a3c")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = [s3d.material(
        s3d.at(s3d.box("cobble_apron", 6000, 6000, 100), z=0), *COBBLE)]
    with s3d.facets(12):
        ring = s3d.at(s3d.cylinder("planter_curb_ring", 4400, 260), z=100)
    with s3d.facets(12):
        bore = s3d.at(s3d.cylinder("planter_curb_bore", 3800, 300), z=80)
    parts.append(s3d.material(s3d.cut(ring, bore), *GRANITE))
    with s3d.facets(12):
        soil = s3d.at(s3d.cone("soil_mound", 3760, 230, d2=1900), z=100)
    parts.append(s3d.material(soil, *SOIL))
    with s3d.facets(12):
        turf = s3d.at(s3d.cone("grass_turf", 2000, 35, d2=1700), z=320)
    parts.append(s3d.material(turf, *GRASS))
    return s3d.assembly("c12_cobble_culdesac_island_6x6", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_culdesac_island_6x6.glb")
