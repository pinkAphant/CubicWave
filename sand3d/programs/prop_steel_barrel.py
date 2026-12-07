"""prop_steel_barrel: 580 x 580 x 880 12-gon ribbed drum, 25 kg.

Drum = extruded regular 12-gon, 560 across corners (z 0..880, 12 mm chamfers
on the flat top/bottom cut at creation); three rib bands polygon(12, 580) x 30
at z 150/425/700 (2 mm chamfers at creation); d40 bung recess 15 deep on the
top. The collider is overridden to a cylinder r 0.29 m x 0.88 m. ONE `body`.
"""
import sand3d as s3d

W, D, H = 580, 580, 880

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 25.0},
    "root_extras": {
        "propRole": "steel_barrel",
        "socketType": "floor",
        "contactDots": [],
    },
    "shapes": {"body": {"type": "cylinder",
                        "cylinder": {"radiusBottom": 0.29, "radiusTop": 0.29, "height": 0.88}}},
}


def build():
    body = s3d.chamfer(s3d.extrude("body", s3d.polygon(12, 560), 880),
                       12, ["top", "bottom"])    # join keeps this name
    for z in (150, 425, 700):
        rib = s3d.chamfer(s3d.at(s3d.extrude("rib", s3d.polygon(12, 580), 30), z=z),
                          2, ["top", "bottom"])
        body = s3d.join(body, rib)
    body = s3d.hole(body, 40, on=(0, 60), depth=15)
    return s3d.assembly("prop_steel_barrel", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_steel_barrel.glb")
