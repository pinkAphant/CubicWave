"""ev_ticket_booth_peaked_canopy — 1400x1300x2750 mm stylized low-poly ticket booth.

Square `painted_metal` (#2a5c9a) wainscot cabin with arched `glass` (#9ec4d8)
service pane, speak-hole grille, and a steep four-sided pyramid tent roof with a
`brass` (#d4a83a) finial.
"""
import sand3d as s3d

W, D, H = 1400, 1300, 2750
BLUE = ("painted_metal", "#2a5c9a")
GLASS = ("glass", "#9ec4d8")
BRASS = ("brass", "#d4a83a")
STEEL = ("steel", "#3a3f45")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "booth_body",
    "mass_kg": {"booth_body": 120.0},
    "root_extras": {"propRole": "ev_ticket_booth", "socketType": "floor", "contactDots": []},
}


def build():
    parts = []
    # square wainscot cabin: base plinth + four corner posts + wainscot band
    plinth = s3d.at(s3d.material(s3d.box("booth_plinth", W, D, 120), *STEEL), z=0)
    parts.append(plinth)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.material(s3d.box(f"corner_post_{i}", 90, 90, 2030), *BLUE),
                      x=sx * (W / 2 - 45), y=sy * (D / 2 - 45), z=120)
        parts.append(post)
    wainscot = s3d.at(s3d.material(s3d.box("wainscot_band", W - 180, D - 180, 760), *BLUE), z=120)
    parts.append(wainscot)
    # arched service pane on the front (-Y) face
    pane = s3d.at(s3d.material(s3d.box("service_pane", 900, 30, 900), *GLASS), y=-(D / 2 - 100), z=980)
    parts.append(pane)
    arch = s3d.at(s3d.material(s3d.box("pane_arch_head", 900, 40, 60), *BLUE), y=-(D / 2 - 100), z=1880)
    parts.append(arch)
    # speak-hole grille on the right (+X) face
    grille = s3d.at(s3d.material(s3d.box("speak_grille", 30, 300, 300), *STEEL), x=(W / 2 - 95), z=1300)
    parts.append(grille)
    # steep four-sided pyramid tent roof
    roof = s3d.at(s3d.material(s3d.wedge("tent_roof", W, D, 500, top=0), *BLUE), z=2150)
    parts.append(roof)
    with s3d.facets(12):
        finial = s3d.at(s3d.material(s3d.cone("brass_finial", 120, 100, d2=20), *BRASS), z=2650)
    parts.append(finial)
    return s3d.assembly("ev_ticket_booth_peaked_canopy", *parts)
