"""Star-Patterned Wizard Hat: 420x420x440 mm, wide brim, bent spire, brass buckle."""
import sand3d as s3d

VELVET = ("velvet", "#28346E")
BRASS = ("brass", "#E8BE48")


def build():
    with s3d.facets(12):
        brim = s3d.at(s3d.cone("hat_brim", 420, 26, d2=380), z=0)
        crown = s3d.at(s3d.cone("hat_crown", 260, 200, d2=110), z=26)
        buckle = s3d.at(s3d.box("brass_buckle", 64, 24, 52), y=-124, z=48)
        parts = [s3d.material(brim, *VELVET), s3d.material(crown, *VELVET),
                 s3d.material(buckle, *BRASS)]
    # bent conical spire: two lofted sections so the tip curls over
    with s3d.facets(8):
        spire = s3d.loft("bent_spire",
                         s3d.at(s3d.circle(110), z=226),
                         s3d.at(s3d.circle(70), x=20, z=330),
                         s3d.at(s3d.circle(24), x=90, z=410))
        tip = s3d.at(s3d.sphere("spire_tip", 30), x=90, z=410)
        parts.append(s3d.material(spire, *VELVET))
        parts.append(s3d.material(tip, *BRASS))
    # star inlays around the crown
    for i, (sx, sy) in enumerate(((0, -108), (94, -54), (-94, -54), (66, 76), (-66, 76))):
        star = s3d.at(s3d.extrude(f"star_inlay_{i}", s3d.polygon(5, 44), 12),
                      x=sx, y=sy, z=120, rx=90)
        parts.append(s3d.material(star, *BRASS))
    return s3d.assembly("rpg_helm_wizard_pointed", *parts)
