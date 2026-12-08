"""Sweetheart throne chair with heart backrest seated at z=0 (560x540x1180 mm).

`painted_metal` (#EAE4DC) cabriole legs, plush `velvet` (#A8182C) tufted seat,
and a sculpted `brass` (#D4A23E) heart-framed backrest.
"""
import sand3d as s3d

METAL = ("painted_metal", "#EAE4DC")
VELVET = ("velvet", "#A8182C")
BRASS = ("brass", "#D4A23E")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "throne_body",
    "mass_kg": {"throne_body": 24.0},
    "root_extras": {"propRole": "sweetheart_throne_chair", "socketType": "chair", "contactDots": []},
}


def build():
    parts = []
    # four cabriole legs (tapered metal)
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-220, -220), (220, -220), (-220, 220), (220, 220))):
            leg = s3d.at(s3d.cone(f"cabriole_leg_{i}", 44, 380, d2=30), x=lx, y=ly, z=0)
            parts.append(s3d.material(leg, *METAL))
    # seat frame + plush velvet seat
    frame = s3d.at(s3d.box("throne_frame", 520, 500, 60), z=380)
    parts.append(s3d.material(frame, *METAL))
    seat = s3d.at(s3d.box("velvet_seat", 500, 480, 110), z=440)
    parts.append(s3d.material(seat, *VELVET))
    # heart backrest: two brass lobes + point, rising to z=1180
    with s3d.facets(8):
        for i, sx in enumerate((-1, 1)):
            lobe = s3d.at(s3d.sphere(f"heart_lobe_{i}", 220), x=sx * 100, y=220, z=960)
            parts.append(s3d.material(lobe, *BRASS))
    heart_point = s3d.at(s3d.cone("heart_point", 200, 300, d2=20), y=220, z=640)
    parts.append(s3d.material(heart_point, *BRASS))
    heart_stem = s3d.at(s3d.box("heart_stem", 60, 40, 420), y=220, z=540)
    parts.append(s3d.material(heart_stem, *BRASS))
    return s3d.assembly("sd_sweetheart_chair_heart_back_throne", *parts)
