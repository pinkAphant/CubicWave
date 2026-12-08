import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 340, 260, 145
TRAY_W, TRAY_D, TRAY_H = 340, 260, 12
CAMERA_W, CAMERA_D, CAMERA_H = 120, 78, 90


def build():
    parts = []
    oak = ("oak", "#a47647")
    parts.append(s3d.at(s3d.material(s3d.box("oak_station_tray", TRAY_W, TRAY_D, TRAY_H), *oak), z=0))
    for x in (-165, 165):
        parts.append(s3d.at(s3d.material(s3d.box(f"tray_side_{x}", 10, TRAY_D, 28), *oak), x=x, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("instant_camera_body", CAMERA_W, CAMERA_D, CAMERA_H), "plastic", "#faf7f2"), x=-85, y=55, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("camera_flash", 40, 10, 18), "light", "#ffe45e"), x=-112, y=11, z=75))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("camera_lens", 52, 28), "plastic", "#1e2226"), x=-65, y=-2, z=52, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("marker_cup", 58, 70), "plastic", "#ec4899"), x=120, y=70, z=12))
        for i, x in enumerate((102, 120, 138)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"metallic_marker_{i}", 10, 63), "plastic", "#ec4899"), x=x, y=70, z=82))
    parts.append(s3d.at(s3d.material(s3d.box("open_album_cover", 180, 130, 10), "velvet", "#faf7f2"), x=30, y=-60, z=12))
    for x in (-12, 72):
        parts.append(s3d.at(s3d.material(s3d.box(f"album_pages_{x}", 80, 120, 10), "fabric", "#f5f2eb"), x=x, y=-60, z=22))
        parts.append(s3d.at(s3d.material(s3d.box(f"instant_photo_{x}", 55, 70, 10), "plastic", "#faf7f2"), x=x, y=-60, z=32))
        parts.append(s3d.at(s3d.material(s3d.box(f"photo_image_{x}", 45, 45, 10), "plastic", "#64748b"), x=x, y=-52, z=42))
    return s3d.assembly("party_polaroid_guest_album", *parts)
