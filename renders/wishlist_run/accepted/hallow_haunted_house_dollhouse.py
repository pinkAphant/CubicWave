"""3-story gothic haunted dollhouse mansion with crooked porch, mansard turret, and hinged door."""
import sand3d as s3d

OAK = ("oak", "#27272A")
TRIM = ("pine", "#D4C9B8")
ROOF = ("painted_metal", "#1E293B")
GLOW = ("light", "#F59E0B")
VELVET = ("velvet", "#6B21A8")
DOOR = ("walnut", "#4A2C2A")

W, D, H = 380, 280, 520


def build():
    parts = []
    # Main 3-story gothic house body (260 x 220 x 360 at z=0)
    main_body = s3d.at(s3d.material(s3d.box("main_house_body", 260, 220, 360), *OAK), x=40, y=20, z=0)
    parts.append(main_body)

    # Steep gabled roof (z=360..520)
    gable_roof = s3d.at(s3d.material(s3d.wedge("steep_gable_roof", 280, 240, 160, top=20), *ROOF), x=40, y=20, z=360)
    parts.append(gable_roof)

    # Crooked front porch (z=0..220)
    porch = s3d.at(s3d.material(s3d.box("crooked_porch", 140, 80, 220), *OAK), x=-100, y=-110, z=0)
    parts.append(porch)

    # Mansard turret on left (x=-170..-110)
    with s3d.facets(8):
        turret = s3d.at(s3d.material(s3d.cylinder("mansard_turret", 76, 420), *OAK), x=-152, y=20, z=0)
        turret_roof = s3d.at(s3d.material(s3d.cone("turret_roof", 88, 100, d2=16), *ROOF), x=-152, y=20, z=420)
        parts.extend([turret, turret_roof])

    # Trim bands, lit attic window, and velvet drapes
    for idx, bz in enumerate((120, 240)):
        band = s3d.at(s3d.material(s3d.box(f"trim_band_{idx}", 268, 228, 14), *TRIM), x=40, y=20, z=bz)
        parts.append(band)

    attic_win = s3d.at(s3d.material(s3d.box("lit_attic_window", 56, 16, 56), *GLOW), x=40, y=-94, z=290)
    drape_l = s3d.at(s3d.material(s3d.box("velvet_drape_l", 24, 16, 110), *VELVET), x=-10, y=-96, z=140)
    drape_r = s3d.at(s3d.material(s3d.box("velvet_drape_r", 24, 16, 110), *VELVET), x=90, y=-96, z=140)
    parts.extend([attic_win, drape_l, drape_r])

    # Hinged front door on porch
    door_panel = s3d.at(s3d.material(s3d.box("front_door_panel", 64, 16, 140), *DOOR), x=-100, y=-152, z=0)
    door_grp = s3d.group("door_hinge_group", door_panel)
    parts.append(s3d.joint("door_hinge", door_grp, on=s3d.bbox(porch, "-X-Y"), axis="Z", range=(0, 105)))

    return s3d.assembly("hallow_haunted_house_dollhouse", *parts)
