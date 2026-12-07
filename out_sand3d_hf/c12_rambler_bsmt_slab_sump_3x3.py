"""C12 3000x3000 mm basement sump-pit floor module seated at z=0: 200 mm `concrete` (#8d8c87) floor slab with a 480x480x120 mm recessed sump basin near (+900,+900), static bolted sealed dark `plastic` (#2c3035) radon basin flange (non-operable bolted service plate), and a 60 mm diameter `plastic` (#e8eaec) PVC discharge riser pipe climbing from the flange to z=1200 mm with a `rubber` (#222428) check-valve collar (use `s3d.facets(12)`)."""
import sand3d as s3d

W, D, H = 3000, 3000, 1200
SLAB_H = 200
SUMP_W, SUMP_D, SUMP_H = 480, 480, 120
FLANGE_W, FLANGE_D, FLANGE_H = 540, 540, 40
RISER_D = 60
CHECK_D = 80

CONCRETE = ("concrete", "#8d8c87")
FLANGE = ("plastic", "#2c3035")
RISER = ("plastic", "#e8eaec")
CHECK = ("rubber", "#222428")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["radon_flange", "discharge_riser", "check_valve_collar"],
    "roles": {
        "basement_floor": "floor",
        "radon_flange": "radon_flange",
        "discharge_riser": "radon_riser",
        "check_valve_collar": "radon_collar",
    },
}


def build():
    floor = s3d.material(s3d.box("basement_floor", W, D, SLAB_H), *CONCRETE)
    s3d.chamfer(floor, 10, "top side")
    basin = s3d.material(
        s3d.at(s3d.box("sump_basin", SUMP_W, SUMP_D, SUMP_H), x=900, y=900, z=SLAB_H),
        *CONCRETE)
    flange = s3d.material(
        s3d.at(s3d.box("radon_flange", FLANGE_W, FLANGE_D, FLANGE_H), x=900, y=900, z=SLAB_H + SUMP_H),
        *FLANGE)
    riser = s3d.material(
        s3d.at(s3d.cylinder("discharge_riser", RISER_D, H - SLAB_H - SUMP_H - FLANGE_H),
               x=900, y=900, z=SLAB_H + SUMP_H + FLANGE_H),
        *RISER)
    collar = s3d.material(
        s3d.at(s3d.extrude("check_valve_collar", s3d.polygon(12, CHECK_D), 100),
               rx=-90, x=900, y=900, z=H - 100),
        *CHECK)

    return s3d.assembly("c12_rambler_bsmt_slab_sump_3x3", floor, basin, flange, riser, collar)
