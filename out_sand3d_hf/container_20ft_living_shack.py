"""Survivalist off-grid 20ft shipping-container shack at z=0 (6058x2680x3120mm)."""
import sand3d as s3d

OLIVE = ("painted_metal", "#5B6B47")
STEEL = ("steel", "#34393F")
PINE = ("pine", "#C89C64")
GLASS = ("glass", "#DDF0F4")


def build():
    cy = -120
    # Hollow 20ft container shell (6058x2438x2591) with doorway on +Y and window on -Y
    outer = s3d.box("container_shell_outer", 6058, 2438, 2591)
    inner_cut = s3d.at(s3d.box("container_inner_cut", 5880, 2260, 2430), x=0, y=0, z=80)
    door_cut = s3d.at(s3d.box("side_doorway_cut", 920, 220, 2040), x=800, y=1180, z=80)
    win_cut = s3d.at(s3d.box("side_window_cut", 1100, 220, 820), x=-800, y=-1180, z=1060)
    shell = s3d.at(s3d.material(s3d.cut(outer, inner_cut, door_cut, win_cut), *OLIVE), x=0, y=cy, z=0)

    # Pine floor planks + rear sleeping bunk ledge (overlapping inner walls)
    floor_planks = s3d.at(s3d.material(s3d.box("pine_floor_planks", 5870, 2250, 30), *PINE), x=0, y=cy, z=60)
    bunk = s3d.at(s3d.material(s3d.box("rear_bunk_ledge", 2090, 960, 40), *PINE), x=-1980, y=cy - 740, z=700)

    # Timber threshold step on +Y (outside shell at y=cy+1219..cy+1439 -> total depth 2678mm)
    step = s3d.at(s3d.material(s3d.box("timber_threshold_step", 1040, 220, 76), *PINE), x=800, y=cy + 1329, z=0)

    # Hinged heavy steel entry door on +Y
    entry_door = s3d.at(s3d.material(s3d.box("entry_door_panel", 910, 40, 2030), *STEEL), x=800, y=cy + 1180, z=82)
    entry_handle = s3d.at(s3d.material(s3d.box("entry_door_handle", 30, 24, 120), *STEEL), x=420, y=cy + 1204, z=1020)
    door_grp = s3d.group("entry_door_group", entry_door, entry_handle)
    s3d.joint("entry_door_hinge", door_grp, on=s3d.bbox(shell, "+Y-Z"), kind="revolute", axis="Z", range=(0, 115))

    # Window glass pane + upward-hinged corrugated steel storm shutter on -Y
    win_glass = s3d.at(s3d.material(s3d.box("window_glass_pane", 1100, 16, 820), *GLASS), x=-800, y=cy - 1170, z=1060)
    shutter = s3d.at(s3d.material(s3d.box("storm_shutter", 1130, 28, 840), *OLIVE), x=-800, y=cy - 1226, z=1050)
    s3d.joint("shutter_hinge", shutter, on=s3d.bbox(shell, "-Y+Z"), kind="revolute", axis="X", range=(0, 105))

    # Roof stove chimney stack capped at z=3120
    with s3d.facets(10):
        chimney = s3d.at(s3d.material(s3d.cylinder("stove_chimney_stack", 180, 500), *STEEL), x=-1600, y=cy + 400, z=2580)
        cap = s3d.at(s3d.material(s3d.cone("chimney_cap", 260, 46, d2=40), *STEEL), x=-1600, y=cy + 400, z=3074)

    return s3d.assembly(
        "container_20ft_living_shack",
        shell,
        floor_planks,
        bunk,
        step,
        door_grp,
        win_glass,
        shutter,
        chimney,
        cap,
    )
