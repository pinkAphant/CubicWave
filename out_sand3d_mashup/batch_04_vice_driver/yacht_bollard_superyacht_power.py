"""Chrome superyacht bollard paired with marina shore-power pedestal (760x360x1040mm)."""
import sand3d as s3d

BODY = ("chrome", "#DCE4EA")
ACC = ("painted_metal", "#1D4E89")
TRIM = ("light", "#38E8FF")
ROPE = ("fabric", "#C8A97E")
STEEL = ("steel", "#262A30")


def build():
    parts = []
    # Superyacht chrome bollard beside illuminated marina shore-power pedestal
    parts.append(s3d.material(s3d.box("plinth_1", 760, 360, 60), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bollard_col_2", 180, 520), *BODY), x=-200, z=60))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bollard_top_3", 250, 70), *BODY), x=-200, z=580))
    parts.append(s3d.at(s3d.material(s3d.box("power_ped_4", 280, 240, 880), *ACC), x=180, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("outlet_panel_5", 200, 24, 340), *STEEL), x=180, y=-124, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("cap_light_6", 290, 250, 100), *TRIM), x=180, z=940))
    return s3d.assembly("yacht_bollard_superyacht_power", *parts)
