"""Gold-foil wrapped giant chocolate Easter bunny with red neck ribbon."""
import sand3d as s3d

FOIL = ("brass", "#e5c158")
RIBBON = ("velvet", "#dc2626")
BELL = ("brass", "#f5d042")


def build():
    parts = []
    with s3d.facets(8):
        # Seated upright rabbit silhouette (110 x 95 x 240 mm)
        body = s3d.at(s3d.sphere("foil_body", 96), x=0, y=0, z=0)
        head = s3d.at(s3d.sphere("foil_head", 68), x=0, y=-6, z=108)
        ear_l = s3d.at(s3d.cylinder("foil_ear_l", 22, 76), x=-18, y=0, z=164)
        ear_r = s3d.at(s3d.cylinder("foil_ear_r", 22, 76), x=18, y=0, z=164)
        parts.extend([s3d.material(body, *FOIL), s3d.material(head, *FOIL), s3d.material(ear_l, *FOIL), s3d.material(ear_r, *FOIL)])

        # Red velvet neck ribbon + tiny gold bell
        ribbon = s3d.at(s3d.torus("velvet_neck_ribbon", 56, 14), x=0, y=-4, z=102)
        bell = s3d.at(s3d.sphere("gold_bell", 18), x=0, y=-32, z=92)
        parts.extend([s3d.material(ribbon, *RIBBON), s3d.material(bell, *BELL)])

    return s3d.assembly("easter_chocolate_bunny_foil", *parts)
