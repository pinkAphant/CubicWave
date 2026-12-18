"""Compact side-by-side `aluminium` (#9aa2aa) SBS box mod seated at z=0 with dropped `steel` (#363b40) tank recess and flush `glass` (#d2ecf4) RTA chimney."""
import sand3d as s3d

ALU = ("aluminium", "#9AA2AA")
STEEL = ("steel", "#363B40")
GLASS = ("glass", "#D2ECF4")
PIECE_META = {"colliderMode": "box", "mass_kg": {"body": 0.28}}
def build():
    body = s3d.material(s3d.chamfer(s3d.box("body", 38, 22, 92), 2), *ALU)
    recess = s3d.at(s3d.box("tank_recess", 24, 12, 18), x=0, y=-6, z=74)
    body = s3d.cut(body, recess)
    tank = s3d.material(s3d.at(s3d.box("tank", 20, 8, 14), x=0, y=-5, z=74), *STEEL)
    chimney = s3d.material(s3d.at(s3d.box("chimney", 12, 8, 20), x=0, y=-5, z=88), *GLASS)
    return s3d.assembly("box_mod_side_by_side", body, tank, chimney)
