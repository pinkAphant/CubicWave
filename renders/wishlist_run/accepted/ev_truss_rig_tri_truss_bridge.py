"""3000x480x2750 mm stylized low-poly truss rig (tri truss bridge) seated at z=0: 3-chord triangular aluminium truss span resting on twin steel crank towers with cross-lacing bars."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
STEEL = ("steel", "#383E45")
DARK = ("painted_metal", "#23272C")


def build():
    parts = []
    # Twin steel crank towers at x=+-1250
    for sx in (-1250, 1250):
        parts.append(s3d.at(s3d.material(s3d.box(f"tower_base_{sx}", 260, 480, 60), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"tower_col_{sx}", 120, 120, 2240), *STEEL), x=sx, z=60))
        parts.append(s3d.at(s3d.material(s3d.box(f"tower_cap_{sx}", 220, 220, 50), *DARK), x=sx, z=2300))
        parts.append(s3d.at(s3d.material(s3d.box(f"tower_lace_{sx}", 40, 40, 2100), *STEEL), x=sx, y=140, z=60, rx=12))
    # 3-chord triangular aluminium truss span (z=2350..2750)
    parts.append(s3d.at(s3d.material(s3d.box("truss_chord_bot_l", 3000, 60, 60), *ALU), y=-180, z=2350))
    parts.append(s3d.at(s3d.material(s3d.box("truss_chord_bot_r", 3000, 60, 60), *ALU), y=180, z=2350))
    parts.append(s3d.at(s3d.material(s3d.box("truss_chord_apex", 3000, 60, 60), *ALU), y=0, z=2690))
    for i, lx in enumerate((-1200, -600, 0, 600, 1200)):
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_web_l_{i}", 40, 40, 380), *ALU), x=lx, y=-90, z=2410, rx=-26))
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_web_r_{i}", 40, 40, 380), *ALU), x=lx, y=90, z=2410, rx=26))
    return s3d.assembly("ev_truss_rig_tri_truss_bridge", *parts)
