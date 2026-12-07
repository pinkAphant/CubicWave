"""20L heavy-duty yellow plastic diesel fuel jug with carry handle slot and pour spout."""
import sand3d as s3d

YELLOW = ("glossy_plastic", "#E6B81E")
BLACK = ("plastic", "#1E2024")

W, D, H = 350, 200, 440


def build():
    parts = []
    # Chamfered safety-yellow blow-molded tank body (350 x 200 x 390) with cut-through top/rear handle slot
    body_raw = s3d.extrude("diesel_jug_body", s3d.rect(350, 200, chamfer=16), 390)
    body_raw = s3d.at(s3d.material(body_raw, *YELLOW), z=0)

    handle_cut = s3d.at(s3d.box("carry_handle_slot", 120, 212, 48), x=20, y=0, z=310)
    body = s3d.cut(body_raw, handle_cut)
    parts.append(body)

    # Side gallon-level sight rib
    sight_rib = s3d.at(s3d.material(s3d.box("gallon_sight_rib", 26, 12, 260), *YELLOW), x=100, y=-96, z=60)
    parts.append(sight_rib)

    # Black plastic screw collar + angled tapered pour spout nozzle (z=384..438)
    with s3d.facets(10):
        collar = s3d.at(
            s3d.material(s3d.cylinder("spout_screw_collar", 68, 28), *BLACK),
            x=-96, y=0, z=384,
        )
        spout = s3d.at(
            s3d.material(s3d.cone("diesel_pour_spout", 46, 52, d2=26), *BLACK),
            x=-104, y=0, z=384, ry=-26,
        )
        parts.extend([collar, spout])

    return s3d.assembly("garage_jerrycan_diesel", *parts)
