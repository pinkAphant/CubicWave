"""Square steel infinity-mirror wall frame with recessed glass and cascading LED dots."""
import sand3d as s3d

STEEL = ("steel", "#24282E")
GLASS = ("glass", "#D4EEF4")
LED = ("light", "#FF44CC")


def build():
    parts = []
    # Outer steel frame (540 x 540 x 84)
    frame_outer = s3d.at(s3d.material(s3d.box("mirror_frame_outer", 540, 84, 540), *STEEL), z=0)
    frame_cut = s3d.at(s3d.box("mirror_frame_cut", 440, 100, 440), z=50)
    frame = s3d.cut(frame_outer, frame_cut)
    parts.append(frame)

    # Deep recessed glass pane seated against inner back of frame
    glass_pane = s3d.at(s3d.material(s3d.box("mirror_glass_pane", 440, 16, 440), *GLASS), y=26, z=50)
    parts.append(glass_pane)

    # Cascading LED dots along inner top and left edges
    with s3d.facets(6):
        for i in range(6):
            off = -180 + i * 72
            parts.append(s3d.at(s3d.material(s3d.sphere(f"led_top_{i}", 20), *LED), x=off, y=-34, z=480))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"led_left_{i}", 20), *LED), x=-220, y=-34, z=120 + i * 60))

    return s3d.assembly("fx_infinity_mirror_frame", *parts)
