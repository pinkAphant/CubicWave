"""Weathered cedar and slate double casement window with stone sill."""
import sand3d as s3d

CEDAR = ("walnut", "#6E472B")
SLATE = ("concrete", "#3B424C")
STONE = ("concrete", "#7A7C80")
GLASS = ("glass", "#8AA6B8")
IRON = ("steel", "#2E3238")


def build():
    parts = []
    # Stone sill at z=0
    parts.append(s3d.at(s3d.material(s3d.box("stone_sill", 300, 1250, 60), *STONE), z=0))
    # Lower and upper cedar wall panels
    parts.append(s3d.at(s3d.material(s3d.box("lower_cedar_wall", 120, 1250, 440), *CEDAR), x=60, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("upper_cedar_wall", 120, 1250, 200), *CEDAR), x=60, z=1100))
    # Left & right cedar side walls
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 120, 180, 600), *CEDAR), x=60, y=-535, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 120, 180, 600), *CEDAR), x=60, y=535, z=500))
    # Slate coping cap at z=1300
    parts.append(s3d.at(s3d.material(s3d.box("slate_coping", 300, 1250, 50), *SLATE), z=1250))
    # Twin casement glass panes + iron cross muntins
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_l", 16, 440, 580), *GLASS), x=20, y=-230, z=510))
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_r", 16, 440, 580), *GLASS), x=20, y=230, z=510))
    parts.append(s3d.at(s3d.material(s3d.box("muntin_v", 24, 30, 600), *IRON), x=20, y=0, z=500))
    parts.append(s3d.at(s3d.material(s3d.box("muntin_h", 24, 920, 30), *IRON), x=20, y=0, z=790))
    return s3d.assembly("shenmue_dobuita_double_casement_window", *parts)
