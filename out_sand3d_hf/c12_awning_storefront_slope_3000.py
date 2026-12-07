"""C12 3000x1100x860 mm sloped residential/townhouse entrance canopy awning seated at z=0.

Matte dark `steel` (#2e333a) tubular frame wrapped in taut navy `fabric` (#24384f)
sloped canvas, triangular closed side cheeks, and a 180 mm vertical front valance
flap with a crisp bottom hem. Spans x +-1500, y +-550, z 0..860.
"""
import sand3d as s3d

W, D, H = 3000, 1100, 860

FABRIC = ("fabric", "#24384f")
STEEL = ("steel", "#2e333a")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "fabric_canopy",
    "mass_kg": {"fabric_canopy": 22.0},
    "root_extras": {"propRole": "awning_storefront", "socketType": "door", "contactDots": []},
}


def build():
    parts = []

    # taut sloped canvas: top edge z=180 (front) -> z=860 (wall), 40 mm thick
    fabric_prof = s3d.poly([(-550, 140), (550, 820), (550, 860), (-550, 180)])
    fabric = s3d.extrude("fabric_canopy", fabric_prof, W)
    parts.append(s3d.material(s3d.at(fabric, rx=90, rz=90, x=-1500, y=0, z=0), *FABRIC))

    # 180 mm vertical front valance flap with a folded bottom hem at z=0
    parts.append(s3d.material(
        s3d.at(s3d.box("valance_flap", 2960, 24, 156), y=-534, z=24), *FABRIC))
    parts.append(s3d.material(
        s3d.at(s3d.box("valance_hem", 2900, 32, 28), y=-534, z=0), *FABRIC))

    # steel front cross tube and wall bar
    parts.append(s3d.material(
        s3d.at(s3d.box("front_tube", 2900, 40, 40), y=-500, z=160), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("wall_bar", 2900, 36, 60), y=528, z=800), *STEEL))

    # triangular closed side cheeks tucked 2 mm into the canvas underside
    cheek_prof = s3d.poly([(-550, 0), (-550, 142), (550, 822), (550, 680)])
    for side, xc in (("west", -1486), ("east", 1456)):
        cheek = s3d.extrude(f"cheek_{side}", cheek_prof, 30)
        parts.append(s3d.material(s3d.at(cheek, rx=90, rz=90, x=xc, y=0, z=0), *FABRIC))

    return s3d.assembly("c12_awning_storefront_slope_3000", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_awning_storefront_slope_3000.glb")
