"""C12 3000x6000x140 mm narrow atmospheric back-alley cobble strip seated at z=0 (runs along Y): dark wet-look `rock` (#595855, #67645f) cobbles sloped gently inward to a recessed central 300 mm concave drainage trough at x=0 (z=85 mm) flanked by raised 350 mm wide, 140 mm tall granite `rock` (#87837b) wheel-guard curbs along ±X.

Cobble joints: four 150 mm x 150 mm x 20 mm stepped stone joints (joint_cobble_0..3) in the drainage trough, flush with the trough floor (z=85 mm), so the joints sit inside the 85..105 mm slab band flush with the curb tops.
"""
import sand3d as s3d

W, D, H = 3000, 6000, 140
TRough, TDeck = 300, 85              # trough width, deck slab z up to here (85 mm)
CurbW, CurbH = 350, 140             # curb width, curb + deck height
CurbX = (W - 2 * CurbW) / 2         # curb center x, 1175 mm from +/-X
Cobble = ("rock", "#595855", 0.9)
CurbMat = ("rock", "#87837b", 0.9)
TRoughMat = ("concrete", "#2b2d30", 0.85)

PIECE_META = {
    "colliderMode": "trimesh",
    "mass_kg": {"joint_cobble_0": 2.5, "joint_cobble_1": 2.5, "joint_cobble_2": 2.5, "joint_cobble_3": 2.5},
    "no_collider": [],
    "roles": {
        "drainage_cobble_0": "joint_cobble_0",
        "drainage_cobble_1": "joint_cobble_1",
        "drainage_cobble_2": "joint_cobble_2",
        "drainage_cobble_3": "joint_cobble_3",
        "drainage_trough": "concrete",
        "drainage_curb_l": "concrete",
        "drainage_curb_r": "concrete",
    },
}


def stepped_cobble(tag):
    """Four stepped cobble joints (150 x 150 x 20 mm) flush inside the trough floor."""
    part = None
    for i in range(4):
        name = f"joint_cobble_{i}"
        x = -750 + i * 150
        p = s3d.poly([(x - 75, TDeck), (x - 75, TDeck + 20), (x + 75, TDeck + 20), (x + 75, TDeck)])
        c = s3d.at(s3d.extrude(name, p, 150), rx=90, y=-D / 2)
        part = c if part is None else s3d.join(part, c)
    return s3d.material(part, *Cobble)


def build():
    # drainage trough at x = 0, z = 85 mm, inner width 3000 mm, inner deck z = 85 mm
    trough = s3d.material(s3d.at(s3d.box("drainage_trough", W, D, TRough), z=TDeck), *TRoughMat)
    # curb on -X, x = -1562.5 mm, z = 0..140 mm, top at z = 140 mm
    curb_l = s3d.material(s3d.at(s3d.box("drainage_curb_l", CurbW, D, CurbH), x=-CurbX), *CurbMat)
    # curb on +X, x =  1562.5 mm, z = 0..140 mm, top at z = 140 mm
    curb_r = s3d.material(s3d.at(s3d.box("drainage_curb_r", CurbW, D, CurbH), x=CurbX), *CurbMat)
    # stepped cobble joints inside the trough floor, flush with the trough floor at z = 85 mm
    cobble_joints = stepped_cobble("stepped_cobble")
    return s3d.group("c12_cobble_alley_straight",
                     trough, curb_l, curb_r, cobble_joints)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/C12_CobbleAlley_3x6.glb")
