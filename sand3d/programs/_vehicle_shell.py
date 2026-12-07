"""Pure 3-view CSG boolean vehicle shell & closure partition engine.

Every outer panel, window frame, glass pane, hood, door, and trunk/tailgate is
carved directly out of one shared 3-view boolean manifold:
    H_out = intersect(YZ_side, XY_plan, XZ_cross) - wheel_arches
    S     = H_out - (H_in - wheelhouse_tubs)

Zero pasted box doors, zero vertical glass shooting past tumblehome roofs, zero
flat square truck sides, and 0.000 mm shutline continuity across all Harlequin
panels and hinged closures.

Authored in sand3d mm Z-up:
  - Nose at -Y, Tail at +Y (maps via Rx(-90) to +Z forward in glTF/ecctrl)
  - Width along X (+X left, -X right)
  - Height along Z (floor at Z = 0)
"""
import math
import sand3d as s3d

# Harlequin & trim material palette
HARLEQUIN_RED = ("painted_metal", "#D62828")
HARLEQUIN_YELLOW = ("painted_metal", "#F7B801")
HARLEQUIN_BLUE = ("painted_metal", "#1D63B8")
HARLEQUIN_GREEN = ("painted_metal", "#2A9D5C")
HARLEQUIN_ORANGE = ("painted_metal", "#F26419")
HARLEQUIN_TEAL = ("painted_metal", "#17A398")

TRIM_DARK = ("plastic", "#1E2229")
INTERIOR_DARK = ("plastic", "#2B303A")
SEAT_FABRIC = ("fabric", "#3A404D")
GLASS = ("glass", "#2B4257", {"opacity": 0.45})
STEEL = ("steel", "#7A828C")
ALUMINIUM = ("aluminium", "#B8C0C8")
CHROME = ("chrome", "#D8DEE6")
TIRE = ("rubber", "#242830")
HEADLAMP = ("light", "#EEF5FC")
TAILLAMP = ("light", "#C91F1F")
AMBER = ("light", "#E88B1C")


def _mat(ob, spec):
    if len(spec) == 3:
        kind, color, kw = spec
        return s3d.material(ob, kind, color=color, **kw)
    return s3d.material(ob, spec[0], color=spec[1])


def _rename(ob, name):
    """Give a boolean/split solid a clean exact s3d_name with no .NNN/_N suffix."""
    twin = s3d.copy(ob, name=name)
    s3d.delete(ob)
    return twin


def _frame_at(body, x, y, z):
    """Return a Frame anchored on `body` at world-aligned (x, y, z)."""
    f = s3d.bbox(body, "+Z")
    ox, oy, oz = f.origin.x, f.origin.y, f.origin.z
    return f.move(x=x - ox, y=y - oy, z=z - oz)


def _signed_area_2d(pts):
    n = len(pts)
    return 0.5 * sum(
        pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1]
        for i in range(n)
    )


def inset_poly_2d(pts, inset_mm, bottom_extra_mm=0.0):
    """Exact mitered inward offset of a 2D polygon (mirrors cadLoft.ts miter math).

    Ensures CCW winding, offsets every edge inward by `inset_mm` (plus
    `bottom_extra_mm` on horizontal-ish floor edges where ny < -0.85), and clamps
    acute miters so inner cavities stay clean and self-intersection-free.
    """
    ring = list(pts)
    if _signed_area_2d(ring) < 0:
        ring.reverse()
    n = len(ring)
    dirs = []
    inwards = []
    dists = []
    for i in range(n):
        ax, ay = ring[i]
        bx, by = ring[(i + 1) % n]
        dx, dy = bx - ax, by - ay
        elen = math.hypot(dx, dy)
        ux, uy = dx / elen, dy / elen
        # CCW polygon: inward unit normal is (-uy, +ux)
        inx, iny = -uy, ux
        d = inset_mm + (bottom_extra_mm if iny > 0.82 else 0.0)
        dirs.append((ux, uy))
        inwards.append((inx, iny))
        dists.append(d)

    out = []
    for i in range(n):
        prev = (i - 1) % n
        ox, oy = ring[i]
        ux, uy = dirs[i]
        inx, iny = inwards[i]
        pnx, pny = inwards[prev]
        d_curr = dists[i]
        d_prev = dists[prev]
        denom = ux * pnx + uy * pny
        if abs(denom) < 0.18:
            # Nearly colinear adjacent edges: shift directly along average inward normal
            mx, my = inx + pnx, iny + pny
            mlen = max(1e-6, math.hypot(mx, my))
            d_avg = 0.5 * (d_curr + d_prev)
            out.append((round(ox + d_avg * mx / mlen, 2), round(oy + d_avg * my / mlen, 2)))
        else:
            in_dot = inx * pnx + iny * pny
            alpha = (d_prev - d_curr * in_dot) / denom
            max_miter = 2.2 * max(d_curr, d_prev)
            alpha = max(-max_miter, min(max_miter, alpha))
            px = ox + alpha * ux + d_curr * inx
            py = oy + alpha * uy + d_curr * iny
            out.append((round(px, 2), round(py, 2)))
    return out


def _extrude_yz(name, yz_pts, width, x_center=0):
    """Extrude a 2D (y, z) polygon along X centered at `x_center`."""
    ob = s3d.extrude(name, s3d.poly(yz_pts), width, both=True)
    return s3d.at(ob, x=x_center, rx=90, rz=90)


def _extrude_xz(name, xz_pts, length, y_max):
    """Extrude a 2D (x, z) polygon along Y spanning `[y_max - length, y_max]`."""
    ob = s3d.extrude(name, s3d.poly(xz_pts), length)
    return s3d.at(ob, y=y_max, rx=90)


def _build_3view_solid(tag, side_yz, plan_xy, cross_xz, half_w, y_nose, y_tail, z_top):
    """Intersect YZ side silhouette, XY planform, and XZ cross-section."""
    s_yz = _extrude_yz(f"{tag}_yz", side_yz, half_w * 2 + 80)
    s_xy = s3d.at(s3d.extrude(f"{tag}_xy", s3d.poly(plan_xy), z_top + 80), z=-40)
    s_xz = _extrude_xz(f"{tag}_xz", cross_xz, (y_tail - y_nose) + 120, y_tail + 60)
    solid = s3d.intersect(s_yz, s_xy)
    return s3d.intersect(solid, s_xz)


def _arch_poly_2d(radius, z_drop):
    """Concentric 9-point upper semicircle + skirt drop around wheel hub (0, 0)."""
    pts = [(-radius, -z_drop), (radius, -z_drop)]
    for k in range(7):
        ang = math.radians(12 + k * 26)  # 12 deg .. 168 deg concentric arc
        pts.append((round(radius * math.cos(ang), 1), round(radius * math.sin(ang), 1)))
    return s3d.poly(pts)


def _wheel_arch_solids(cfg, extra_r=0, depth=440):
    """4 concentric hub-centered wheel-arch cutters (extra_r=0) or tub shields (extra_r>0)."""
    wr = cfg["wheel_r"]
    ar = wr + cfg["arch_clearance"] + extra_r
    ax_f = cfg["axle_y_front"]
    ax_r = cfg["axle_y_rear"]
    hw = cfg["half_w"]
    prof = _arch_poly_2d(ar, wr + 60)
    solids = []
    tag_prefix = "tub_shield" if extra_r > 0 else "arch_cut"
    x_in = hw - depth + 40
    for tag, sx, wy in (("fl", 1, ax_f), ("fr", -1, ax_f), ("rl", 1, ax_r), ("rr", -1, ax_r)):
        c = s3d.extrude(f"{tag_prefix}_{tag}", prof, depth)
        c = s3d.at(c, x=sx * x_in, y=wy, z=wr, rx=90, rz=90 if sx > 0 else -90)
        solids.append(c)
    return solids


def _build_hollow_shell_and_glass(cfg):
    """Construct hollow 3-view coachwork shell `S` and matching thin glass manifold `S_glass`."""
    wall_t = cfg.get("wall_t", 36)
    hw = cfg["half_w"]
    yn, yt, zt = cfg["y_nose"], cfg["y_tail"], cfg["z_top"]

    h_out = _build_3view_solid(
        "h_out", cfg["side_yz"], cfg["plan_xy"], cfg["cross_xz"], hw, yn, yt, zt
    )
    h_out = s3d.cut(h_out, *_wheel_arch_solids(cfg, extra_r=0, depth=cfg["wheel_w"] + 150))

    # Inner cavity inset by wall_t (with thicker 54 mm structural floorpan)
    yz_in = inset_poly_2d(cfg["side_yz"], wall_t, bottom_extra_mm=20.0)
    xy_in = inset_poly_2d(cfg["plan_xy"], wall_t)
    xz_in = inset_poly_2d(cfg["cross_xz"], wall_t, bottom_extra_mm=20.0)
    h_in = _build_3view_solid("h_in", yz_in, xy_in, xz_in, hw, yn, yt, zt)
    # Subtract wheelhouse tub envelopes from h_in so H_out - h_in leaves integral closed wheelwells
    h_in = s3d.cut(h_in, *_wheel_arch_solids(cfg, extra_r=wall_t, depth=cfg["wheel_w"] + 150 + wall_t))

    shell = s3d.cut(h_out, h_in)

    # Matching 12 mm curved/tumblehome glass shell recessed 8 mm inside outer skin
    g_out = _build_3view_solid(
        "g_out",
        inset_poly_2d(cfg["side_yz"], 8.0),
        inset_poly_2d(cfg["plan_xy"], 8.0),
        inset_poly_2d(cfg["cross_xz"], 8.0),
        hw, yn, yt, zt,
    )
    g_in = _build_3view_solid(
        "g_in",
        inset_poly_2d(cfg["side_yz"], 20.0),
        inset_poly_2d(cfg["plan_xy"], 20.0),
        inset_poly_2d(cfg["cross_xz"], 20.0),
        hw, yn, yt, zt,
    )
    glass_shell = s3d.cut(g_out, g_in)
    return shell, glass_shell


def _raked_slab_cutter(name, y0, z0, y1, z1, width, depth=260):
    """Build a cutting prism aligned strictly along the raked segment (y0,z0)->(y1,z1)
    so A-pillars and C-pillars keep exact uniform thickness with zero vertical shark-fins.
    """
    dy, dz = y1 - y0, z1 - z0
    length = math.hypot(dy, dz)
    # Outward normal in (y, z) for roof moving +Y: (-dz, +dy)/length
    nx, nz = -dz / length, dy / length
    d_in, d_out = depth * 0.65, depth * 0.55
    yz = [
        (y0 - nx * d_in, z0 - nz * d_in),
        (y1 - nx * d_in, z1 - nz * d_in),
        (y1 + nx * d_out, z1 + nz * d_out),
        (y0 + nx * d_out, z0 + nz * d_out),
    ]
    return _extrude_yz(name, yz, width)


def _build_segmented_wheel(tag, side, wy, cfg):
    """Single-mesh low-tri 12-segment revolved wheel + 5-gon rally dish relief cut.

    ~160 tris/wheel, exact Z=0 seating at z=wr, and single MESH node named
    `wheel_fl`..`wheel_rr` for `no_collider` + `ecctrlWheel`.
    """
    wr = cfg["wheel_r"]
    ww = cfg["wheel_w"]
    tx = cfg["track_x"]
    rim_r = int(wr * 0.60)
    hub_r = int(wr * 0.22)

    wheel_prof = [
        (0, 18),
        (wr - 20, 0),
        (wr, 22),
        (wr, ww - 22),
        (wr - 20, ww),
        (rim_r, ww - 14),
        (0, ww - 14),
    ]
    with s3d.facets(12):
        wheel = s3d.revolve(tag, wheel_prof)
    with s3d.facets(5):
        dish_cut = s3d.at(s3d.cylinder(f"{tag}_dish", rim_r * 2 - 28, 28), z=ww - 34)
    wheel = _mat(s3d.cut(wheel, dish_cut), TIRE)

    cx = side * tx
    x_inner = cx - side * (ww // 2)
    ry = 90 if side > 0 else -90
    return s3d.at(wheel, x=x_inner, y=wy, z=wr, ry=ry)


def _build_engine_bay(cfg):
    """Sculpted engine block, cam cover, strut brace, and radiator >=25mm below closed hood."""
    ey = cfg["engine_y"]
    ez = cfg["engine_z"]
    block = _mat(s3d.at(s3d.box("eng_block", 360, 420, 190), y=ey, z=ez), ALUMINIUM)
    plenum = _mat(s3d.at(s3d.box("eng_plenum", 270, 340, 64), y=ey + 10, z=ez + 190), HARLEQUIN_RED)
    brace = _mat(s3d.at(s3d.box("strut_brace", 940, 34, 24), y=ey - 25, z=ez + 262), CHROME)
    rad = _mat(s3d.at(s3d.box("radiator", 640, 44, 220), y=cfg["hood_y0"] + 110, z=ez - 10), TRIM_DARK)
    return s3d.group("engine_bay", block, plenum, brace, rad)


def _build_interior(cfg):
    """Bucket seats, dished rally steering wheel, column, shifter, dashboard, pedals."""
    cy = cfg["cabin_y"]
    fz = cfg["floor_z"] + 56
    parts = []
    for side_tag, sx in (("l", 1), ("r", -1)):
        base = _mat(s3d.at(s3d.box(f"seat_base_{side_tag}", 400, 440, 100),
                           x=sx * 320, y=cy + 80, z=fz), SEAT_FABRIC)
        back = _mat(s3d.at(s3d.box(f"seat_back_{side_tag}", 380, 95, 500),
                           x=sx * 320, y=cy + 280, z=fz + 95, rx=-12), SEAT_FABRIC)
        parts.extend((base, back))

    dash = _mat(s3d.at(s3d.box("dashboard", 1120, 220, 180), y=cy - 330, z=fz + 240), INTERIOR_DARK)
    binnacle = _mat(s3d.at(s3d.box("dash_binnacle", 300, 120, 80), x=320, y=cy - 280, z=fz + 420), TRIM_DARK)
    col = _mat(s3d.at(s3d.cylinder("steer_col", 40, 210), x=320, y=cy - 200, z=fz + 365, rx=70), STEEL)
    with s3d.facets(12):
        wheel_rim = _mat(s3d.at(s3d.torus("steer_wheel", 290, 28),
                                x=320, y=cy - 130, z=fz + 415, rx=70), TRIM_DARK)
    shifter = _mat(s3d.at(s3d.cylinder("shifter", 22, 170), x=0, y=cy - 70, z=fz + 55, rx=-10), CHROME)
    pedal_b = _mat(s3d.at(s3d.box("pedal_brake", 62, 32, 85), x=300, y=cy - 400, z=fz + 35, rx=20), STEEL)
    pedal_t = _mat(s3d.at(s3d.box("pedal_throttle", 48, 28, 105), x=215, y=cy - 410, z=fz + 25, rx=25), ALUMINIUM)
    parts.extend((dash, binnacle, col, wheel_rim, shifter, pedal_b, pedal_t))
    return s3d.group("cabin_interior", *parts)


def _build_bed_ribs(cfg):
    """Solid cargo bed floor deck, wheelhouse tubs, and anti-slip floor ribs for 4x4 pickup."""
    rb = cfg["bed_cut"]
    z_deck = rb["z"] - 30
    parts = [
        _mat(s3d.at(s3d.box("bed_floor", rb["w"] + 120, rb["d"] + 40, 30),
                    y=rb["y"] - 10, z=z_deck), INTERIOR_DARK),
        _mat(s3d.at(s3d.box("cab_bulkhead", cfg["waist_half_w"] * 2 - 90, 38, z_deck + 30 - (cfg["floor_z"] + 50) + 495),
                    y=rb["y"] - rb["d"] // 2 - 8, z=cfg["floor_z"] + 50), INTERIOR_DARK),
    ]
    for tag, sx in (("l", 1), ("r", -1)):
        parts.append(
            _mat(s3d.at(s3d.box(f"bed_tub_{tag}", 190, 780, 230),
                        x=sx * (rb["w"] // 2 - 75), y=cfg["axle_y_rear"], z=z_deck + 30), TRIM_DARK)
        )
    for k in range(-2, 3):
        parts.append(
            _mat(s3d.at(s3d.box(f"bed_rib_{k + 2}", 42, rb["d"] - 160, 14),
                        x=k * 165, y=rb["y"] - 20, z=z_deck + 30), TRIM_DARK)
        )
    return s3d.group("bed_details", *parts)


def _build_bay_bulkheads(cfg):
    """Front engine firewall (+ rear trunk floor on coupe) separating the 3 bays cleanly."""
    dc = cfg["door_cut"]
    fz = cfg["floor_z"] + 50
    fw_h = dc["z_belt"] - fz - 30
    parts = [
        _mat(s3d.at(s3d.box("firewall", cfg["waist_half_w"] * 2 - 110, 34, fw_h),
                    y=dc["y_hinge"] - 40, z=fz), INTERIOR_DARK),
    ]
    if "bed_cut" not in cfg:
        parts.append(
            _mat(s3d.at(s3d.box("trunk_floor", 1080, 1120, 26),
                        y=1320, z=fz + 190), INTERIOR_DARK)
        )
    return s3d.group("bay_bulkheads", *parts)


def build_vehicle(cfg):
    """Build complete sculpted CSG-partitioned Harlequin KHR vehicle from `cfg`."""
    s3d.facets(16)
    hw = cfg["half_w"]

    # 1. True hollow 3-view coachwork shell + curved tumblehome glass manifold
    shell, glass_shell = _build_hollow_shell_and_glass(cfg)

    # 2. Cut raked windshield, side window apertures, and rear window / open bed
    ws = cfg["windshield"]
    sw_yz = cfg["side_window_yz"]
    aperture_cuts = [
        _raked_slab_cutter("cut_ws", ws["y0"], ws["z0"], ws["y1"], ws["z1"], ws["w"]),
        _extrude_yz("cut_side_win", sw_yz, hw * 2 + 120),
    ]
    if "quarter_window_yz" in cfg:
        aperture_cuts.append(_extrude_yz("cut_qtr_win", cfg["quarter_window_yz"], hw * 2 + 120))
    if "rear_window" in cfg:
        rw = cfg["rear_window"]
        aperture_cuts.append(_raked_slab_cutter("cut_rw", rw["y0"], rw["z0"], rw["y1"], rw["z1"], rw["w"]))
    if "bed_cut" in cfg:
        bc = cfg["bed_cut"]
        aperture_cuts.append(s3d.at(s3d.box("cut_bed_open", bc["w"], bc["d"], bc["h"]), y=bc["y"], z=bc["z"]))

    shell = s3d.cut(shell, *aperture_cuts)

    # 3. Slice all 4 closures directly out of `shell` (0.000 mm manifold flushness!)
    # --- 3a. Hood ---
    hc = cfg["hood_cut"]
    v_hood = _extrude_yz("v_hood", hc["yz"], hc["w"])
    hood_skin = _mat(_rename(s3d.intersect(s3d.copy(shell), s3d.copy(v_hood)), "hood_skin"), cfg["colors"]["hood"])
    hood_vent = _mat(
        s3d.at(s3d.box("hood_vent", hc["vent_w"], hc["vent_d"], 26),
               y=hc["vent_y"], z=hc["vent_z"], rx=hc["vent_rx"]),
        TRIM_DARK,
    )
    hood_grp = s3d.group("hood_grp", hood_skin, hood_vent)

    # --- 3b. Left & Right Cambered + Tumblehome Doors ---
    dc = cfg["door_cut"]
    z_belt = dc["z_belt"]
    door_grps = {}
    door_cutters = []
    for tag, sx in (("door_fl", 1), ("door_fr", -1)):
        x_mid = sx * (hw // 2 + 110)
        x_span = hw - 140
        v_door = _extrude_yz(f"v_{tag}", dc["yz"], x_span, x_center=x_mid)
        door_cutters.append(v_door)

        d_shell = s3d.intersect(s3d.copy(shell), s3d.copy(v_door))
        d_frame_raw, d_skin_raw = s3d.split(d_shell, s3d.Frame((0, 0, z_belt), (0, 0, 1)), keep="both")
        d_skin = _mat(_rename(d_skin_raw, f"{tag}_skin"), cfg["colors"][tag])
        d_frame = _mat(_rename(d_frame_raw, f"{tag}_frame"), TRIM_DARK)

        # Curved/tumblehome door glass sliced directly from glass_shell!
        v_dglass = _extrude_yz(f"vg_{tag}", sw_yz, x_span, x_center=x_mid)
        d_glass = _mat(_rename(s3d.intersect(s3d.copy(glass_shell), v_dglass), f"{tag}_glass"), GLASS)

        # Recessed inner door card, flush rally handle, and beltline aero mirror (inside +-half_w)
        x_waist = sx * cfg["waist_half_w"]
        ym_d = (dc["y_hinge"] + dc["y_latch"]) // 2
        d_card = _mat(
            s3d.at(s3d.box(f"{tag}_card", 18, dc["y_latch"] - dc["y_hinge"] - 110, z_belt - dc["z_sill"] - 90),
                   x=x_waist - sx * 48, y=ym_d, z=dc["z_sill"] + 45),
            INTERIOR_DARK,
        )
        d_handle = _mat(
            s3d.at(s3d.box(f"{tag}_handle", 14, 110, 24),
                   x=x_waist - sx * 4, y=dc["y_latch"] - 130, z=z_belt - 95),
            TRIM_DARK,
        )
        d_mirror = _mat(
            s3d.at(s3d.box(f"{tag}_mirror", 64, 78, 56),
                   x=x_waist + sx * 28, y=dc["y_hinge"] + 155, z=z_belt + 8),
            cfg["colors"][tag],
        )
        door_grps[tag] = s3d.group(f"{tag}_grp", d_skin, d_frame, d_glass, d_card, d_handle, d_mirror)

    # --- 3c. Rear Closure: Fastback Liftback Trunk (coupe) or Sculpted Tailgate (pickup) ---
    rc = cfg["rear_closure"]
    rname = rc["name"]
    v_rear = _extrude_yz(f"v_{rname}", rc["yz"], rc["w"])
    v_rear_panel = _extrude_yz(f"vp_{rname}", rc["yz"], rc.get("w_panel", rc["w"] - 6))
    r_skin = _mat(_rename(s3d.intersect(s3d.copy(shell), v_rear_panel), f"{rname}_skin"), cfg["colors"][rname])
    rear_parts = [r_skin]
    if "rear_window" in cfg and rc.get("has_glass"):
        rw = cfg["rear_window"]
        v_rglass = _raked_slab_cutter(f"vg_{rname}", rw["y0"], rw["z0"], rw["y1"], rw["z1"], rw["w"] + 24)
        r_glass = _mat(_rename(s3d.intersect(s3d.copy(glass_shell), v_rglass), f"{rname}_glass"), GLASS)
        rear_parts.append(r_glass)
    if "wing" in rc:
        wg = rc["wing"]
        rear_parts.append(
            _mat(s3d.at(s3d.box(f"{rname}_wing", wg["w"], wg["d"], wg["h"]),
                        y=wg["y"], z=wg["z"], rx=wg.get("rx", 0)), TRIM_DARK)
        )
    rear_grp = s3d.group(f"{rname}_grp", *rear_parts)

    # Subtract all 4 closure volumes from static coachwork shell
    static_shell = s3d.cut(shell, v_hood, *door_cutters, v_rear)

    # Optional fixed rear quarter windows sliced from glass_shell
    extra_statics = []
    if "quarter_window_yz" in cfg:
        v_qglass = _extrude_yz("vg_qtr", cfg["quarter_window_yz"], hw * 2 + 80)
        q_raw = s3d.intersect(s3d.copy(glass_shell), v_qglass)
        ql_raw, qr_raw = s3d.split(q_raw, s3d.Frame((0, 0, 0), (1, 0, 0)), keep="both")
        q_l = _mat(_rename(ql_raw, "qtr_glass_l"), GLASS)
        q_r = _mat(_rename(qr_raw, "qtr_glass_r"), GLASS)
        extra_statics.append(s3d.group("quarter_glass", q_l, q_r))
    s3d.delete(glass_shell)

    # 4. Split static shell by 0 mm shutlines into Harlequin sub-panels.
    # Splitting roof_cage above z_cantrail_split keeps every static box collider out of doorways!
    z_sill_split = dc["z_sill"] - 4
    y_f_split = dc["y_hinge"]
    y_r_split = dc["y_latch"]
    z_cantrail_split = cfg["z_cantrail_split"]

    upper_shell, lower_body = s3d.split(static_shell, s3d.Frame((0, 0, z_sill_split), (0, 0, 1)), keep="both")
    body = _mat(_rename(lower_body, "body"), cfg["colors"]["body"])

    mid_rear, front_sec = s3d.split(upper_shell, s3d.Frame((0, y_f_split, 0), (0, 1, 0)), keep="both")
    fl_raw, fr_raw = s3d.split(front_sec, s3d.Frame((0, 0, 0), (1, 0, 0)), keep="both")
    fender_fl = _mat(_rename(fl_raw, "fender_fl"), cfg["colors"]["fender_fl"])
    fender_fr = _mat(_rename(fr_raw, "fender_fr"), cfg["colors"]["fender_fr"])

    rear_sec, cab_sec = s3d.split(mid_rear, s3d.Frame((0, y_r_split, 0), (0, 1, 0)), keep="both")
    roof_raw, pillars_raw = s3d.split(cab_sec, s3d.Frame((0, 0, z_cantrail_split), (0, 0, 1)), keep="both")
    roof_cage = _mat(_rename(roof_raw, "roof_cage"), cfg["colors"]["roof_cage"])
    apl_raw, apr_raw = s3d.split(pillars_raw, s3d.Frame((0, 0, 0), (1, 0, 0)), keep="both")
    apillar_l = _mat(_rename(apl_raw, "apillar_l"), cfg["colors"]["roof_cage"])
    apillar_r = _mat(_rename(apr_raw, "apillar_r"), cfg["colors"]["roof_cage"])

    rl_raw, rr_raw = s3d.split(rear_sec, s3d.Frame((0, 0, 0), (1, 0, 0)), keep="both")
    quarter_rl = _mat(_rename(rl_raw, "quarter_rl"), cfg["colors"]["quarter_rl"])
    quarter_rr = _mat(_rename(rr_raw, "quarter_rr"), cfg["colors"]["quarter_rr"])

    # 5. Recessed headlamps, amber corners, grille, and taillamps
    lt = cfg["lighting"]
    lights = [
        _mat(s3d.at(s3d.box("front_grille", lt["grille_w"], 26, lt["grille_h"]),
                    y=lt["nose_y"], z=lt["nose_z"]), TRIM_DARK),
    ]
    for k, sx in enumerate((1, -1)):
        lights.append(_mat(s3d.at(s3d.box(f"hl_{k}", 190, 28, 92),
                                  x=sx * lt["hl_x"], y=lt["nose_y"] + 8, z=lt["nose_z"] + 6), HEADLAMP))
        lights.append(_mat(s3d.at(s3d.box(f"ind_{k}", 70, 28, 64),
                                  x=sx * (lt["hl_x"] + 145), y=lt["nose_y"] + 28, z=lt["nose_z"] + 6), AMBER))
        lights.append(_mat(s3d.at(s3d.box(f"tl_{k}", 150, 28, 120),
                                  x=sx * lt["tl_x"], y=lt["tail_y"], z=lt["tail_z"]), TAILLAMP))
    lights_grp = s3d.group("lighting", *lights)

    # 6. Engine bay + Cabin interior + 3-bay bulkheads (+ optional pickup bed deck)
    eng_grp = _build_engine_bay(cfg)
    int_grp = _build_interior(cfg)
    extra_statics.append(_build_bay_bulkheads(cfg))
    if cfg.get("bed_ribs"):
        extra_statics.append(_build_bed_ribs(cfg))

    # 7. Articulated closures anchored via s3d.joint onto `body`
    s3d.joint("hood", hood_grp, on=_frame_at(body, *hc["pivot"]), axis="-X", range=(0, 55))
    s3d.joint("door_fl", door_grps["door_fl"],
              on=_frame_at(body, cfg["waist_half_w"] - 18, dc["y_hinge"] + 12, (dc["z_sill"] + z_belt) // 2),
              axis="-Z", range=(0, 70))
    s3d.joint("door_fr", door_grps["door_fr"],
              on=_frame_at(body, -(cfg["waist_half_w"] - 18), dc["y_hinge"] + 12, (dc["z_sill"] + z_belt) // 2),
              axis="+Z", range=(0, 70))
    s3d.joint(rname, rear_grp, on=_frame_at(body, *rc["pivot"]), axis=rc["axis"], range=rc["range"])

    # 8. 4 detached single-mesh 12-segment wheels seated at Z = 0
    wheels = [
        _build_segmented_wheel("wheel_fl", 1, cfg["axle_y_front"], cfg),
        _build_segmented_wheel("wheel_fr", -1, cfg["axle_y_front"], cfg),
        _build_segmented_wheel("wheel_rl", 1, cfg["axle_y_rear"], cfg),
        _build_segmented_wheel("wheel_rr", -1, cfg["axle_y_rear"], cfg),
    ]

    return s3d.assembly(
        cfg["id"],
        body, fender_fl, fender_fr, quarter_rl, quarter_rr, roof_cage, apillar_l, apillar_r,
        lights_grp, eng_grp, int_grp, *extra_statics,
        hood_grp, door_grps["door_fl"], door_grps["door_fr"], rear_grp,
        *wheels,
    )
