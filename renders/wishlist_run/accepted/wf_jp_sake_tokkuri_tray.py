"""Japanese cedar serving tray with waisted ceramic sake tokkuri flask and 4 ochoko cups."""
import sand3d as s3d

PINE = ("pine", "#C49B63")
CERAMIC = ("ceramic", "#E8E0D0")
GLAZE = ("ceramic", "#2B3A4A")


def build():
    parts = []
    # Cedar serving tray (340 x 240 x 24)
    tray_base = s3d.at(s3d.material(s3d.box("tray_base", 340, 240, 16), *PINE), z=0)
    rim_f = s3d.at(s3d.material(s3d.box("tray_rim_f", 340, 16, 24), *PINE), y=-112, z=16)
    rim_b = s3d.at(s3d.material(s3d.box("tray_rim_b", 340, 16, 24), *PINE), y=112, z=16)
    rim_l = s3d.at(s3d.material(s3d.box("tray_rim_l", 16, 208, 24), *PINE), x=-162, z=16)
    rim_r = s3d.at(s3d.material(s3d.box("tray_rim_r", 16, 208, 24), *PINE), x=162, z=16)
    parts.extend([tray_base, rim_f, rim_b, rim_l, rim_r])

    with s3d.facets(12):
        # Waisted ceramic sake tokkuri flask (d=110, h=166)
        flask_base = s3d.at(s3d.material(s3d.cylinder("tokkuri_base", 96, 76), *CERAMIC), x=-70, y=20, z=16)
        flask_waist = s3d.at(s3d.material(s3d.cone("tokkuri_waist", 96, 36, d2=64), *CERAMIC), x=-70, y=20, z=92)
        flask_neck = s3d.at(s3d.material(s3d.cone("tokkuri_neck", 64, 54, d2=44), *CERAMIC), x=-70, y=20, z=128)

        # 4 ochoko sake cups (d=48, h=44)
        for i, (cx, cy) in enumerate([(40, -40), (96, -40), (40, 20), (96, 20)]):
            cup = s3d.at(s3d.material(s3d.cone(f"ochoko_cup_{i}", 32, 44, d2=48), *GLAZE), x=cx, y=cy, z=16)
            parts.append(cup)

    parts.extend([flask_base, flask_waist, flask_neck])
    return s3d.assembly("wf_jp_sake_tokkuri_tray", *parts)
