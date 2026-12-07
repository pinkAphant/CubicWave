"""Commercial 1.8 m stainless kitchen prep table with undershelf and 80 mm backsplash."""
import sand3d as s3d

ALUM = ("aluminium", "#BAC2CA")
GALV = ("steel", "#9DA5AD")
BRUSHED = ("brushed_steel", "#CDD4DC")
RUBBER = ("rubber", "#22252A")

W, D, H = 1800, 760, 960


def build():
    parts = []
    # Four tubular aluminium cylindrical legs (d=44 mm, facets(10)) with adjustable bullet feet
    with s3d.facets(10):
        for idx, (lx, ly) in enumerate(((-835, -315), (835, -315), (-835, 315), (835, 315))):
            foot = s3d.at(s3d.material(s3d.cylinder(f"bullet_foot_{idx+1}", 48, 24), *RUBBER), x=lx, y=ly, z=0)
            leg = s3d.at(s3d.material(s3d.cylinder(f"table_leg_{idx+1}", 44, 824), *ALUM), x=lx, y=ly, z=20)
            parts.extend([foot, leg])

    # Galvanized steel open undershelf at z=240..280
    undershelf = s3d.at(s3d.material(s3d.box("galvanized_undershelf", 1740, 700, 40), *GALV), x=0, y=0, z=240)
    parts.append(undershelf)

    # Thick rolled-edge brushed_steel worktop at z=840..880 + 80 mm rear backsplash rising to z=960
    worktop = s3d.at(s3d.material(s3d.box("stainless_worktop", 1800, 760, 40), *BRUSHED), x=0, y=0, z=840)
    backsplash = s3d.at(s3d.material(s3d.box("rear_backsplash_lip", 1792, 32, 82), *BRUSHED), x=0, y=364, z=878)
    parts.extend([worktop, backsplash])

    return s3d.assembly("diner_stainless_prep_table", *parts)
