"""220x145x34 mm 31-day monthly medication organizer tray in oak caddy."""
import sand3d as s3d

OAK = ("oak", "#8F663C")
POD = ("plastic", "#E6EEF4")


def build():
    parts = []
    # Outer oak caddy base (220 x 145 x 26)
    caddy_base = s3d.at(s3d.material(s3d.box("oak_caddy_base", 220, 145, 12), *OAK), z=0)
    parts.append(caddy_base)

    # Four oak dividers (3 rows -> 4 columns of 8 pods)
    for dx in (-55, 0, 55):
        div = s3d.at(s3d.material(s3d.box(f"oak_divider_{dx}", 8, 145, 14), *OAK), x=dx, z=12)
        parts.append(div)
    div_l = s3d.at(s3d.material(s3d.box("oak_divider_left", 8, 145, 14), *OAK), x=-106, z=12)
    div_r = s3d.at(s3d.material(s3d.box("oak_divider_right", 8, 145, 14), *OAK), x=106, z=12)
    parts.extend([div_l, div_r])

    # 31 removable daily pods (4 columns x 8 rows, column 4 has 7)
    cols_x = [-80, -27, 27, 80]
    for c_idx, cx in enumerate(cols_x):
        n_pods = 7 if c_idx == 3 else 8
        for r_idx in range(n_pods):
            cy = -54 + r_idx * 15
            pod = s3d.at(s3d.material(s3d.box(f"daily_pod_{c_idx}_{r_idx}", 42, 12, 8), *POD), x=cx, y=cy, z=12)
            parts.append(pod)

    return s3d.assembly("pill_tray_monthly_31", *parts)
