"""Vice City C12 beach_pastel stucco balcony seated at z=0: powder blue (#8ecae6) and sandy beige (#e0cbb0) curved Art Deco stucco balcony with chrome rail and fluted fascia. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 750, 1050, 2000
BLUE = ("painted_metal", "#8EC5E8")
BEIGE = ("concrete", "#E0CBB0")
CHROME = ("chrome", "#D8DEE6")
PIECE_META = {'dynamic_root': True, 'root_node': 'body', 'mass_kg': {'body': 120.0}, 'root_extras': {'propRole': 'vice_beach_balcony', 'socketType': 'floor', 'contactDots': [{'role': 'hand_l', 'pos': [-0.32, -0.55, 0.95]}, {'role': 'hand_r', 'pos': [0.32, -0.55, 0.95]}, {'role': 'foot_l', 'pos': [-0.18, -0.62, 0.0]}, {'role': 'foot_r', 'pos': [0.18, -0.62, 0.0]}]}}
def build():
    s3d.facets(8)
    body = s3d.material(s3d.box("body", W, D, 120), *BEIGE)
    body = s3d.at(body, z=0)
    body = s3d.chamfer(body, 20)
    # fluted stucco fascia on the front edge
    flutes = [s3d.at(s3d.material(s3d.box(f"flute_{i}", 40, 30, 100), *BEIGE), x=-280 + i * 80, y=-D // 2 + 15, z=10) for i in range(8)]
    # curved Art Deco stucco parapet along the back
    parapet = s3d.at(s3d.material(s3d.box("parapet", W, 120, 1180), *BLUE), y=D // 2 - 60, z=120)
    parapet = s3d.chamfer(parapet, 20)
    # chrome rail: top bar + balusters along the back
    rail = s3d.at(s3d.material(s3d.box("rail_top", W - 40, 40, 40), *CHROME), y=D // 2 - 60, z=1660)
    balusters = [s3d.at(s3d.material(s3d.box(f"baluster_{i}", 30, 30, 540), *CHROME), x=-300 + i * 120, y=D // 2 - 60, z=1120) for i in range(6)]
    # curved stucco end cheeks
    cheeks = [s3d.at(s3d.material(s3d.box(f"cheek_{i}", 80, 400, 900), *BLUE), x=sx * (W // 2 - 40), y=D // 2 - 260, z=120) for i, sx in enumerate((-1, 1))]
    return s3d.assembly("vice_beach_stucco_balcony", body, parapet, rail, *flutes, *balusters, *cheeks)
