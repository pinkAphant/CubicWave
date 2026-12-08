"""1960s Italian step-through retro scooter seated at z=0 (720x1820x1120 mm)."""
import sand3d as s3d

TEAL = ("painted_metal", "#52B8B4")
LEATHER = ("leather", "#8A5A38")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    with s3d.facets(12):
        # small rubber tires (280 dia) + chrome hubcaps
        for tag, sy in (("f", -560), ("r", 620)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{tag}", 280, 90), *RUBBER),
                                x=-45, y=sy, z=140, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hub_{tag}", 120, 100), *CHROME),
                                x=-50, y=sy, z=140, ry=90))
        # floorboard spine
        parts.append(s3d.at(s3d.material(s3d.box("floorboard", 300, 900, 60), *TEAL), z=180))
        # bulbous legshield front cowl + steering column
        parts.append(s3d.at(s3d.material(s3d.box("legshield", 420, 260, 620), *TEAL),
                            y=-520, z=240))
        parts.append(s3d.at(s3d.material(s3d.box("steering_column", 120, 120, 560), *TEAL),
                            y=-480, z=560))
        # rear engine cowl + dual saddle
        parts.append(s3d.at(s3d.material(s3d.box("rear_cowl", 460, 620, 420), *TEAL),
                            y=520, z=240))
        parts.append(s3d.at(s3d.material(s3d.box("saddle", 340, 620, 110), *LEATHER),
                            y=300, z=660))
        # chrome luggage rack over rear cowl
        parts.append(s3d.at(s3d.material(s3d.box("luggage_rack", 380, 420, 30), *CHROME),
                            y=560, z=680))
        # handlebar + grips + headlamp
        parts.append(s3d.at(s3d.material(s3d.cylinder("handlebar", 36, 620), *CHROME),
                            x=-310, y=-480, z=1080, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grip_l", 50, 110), *RUBBER),
                            x=-360, y=-480, z=1080, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grip_r", 50, 110), *RUBBER),
                            x=250, y=-480, z=1080, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("headlamp", 150, 120), *CHROME),
                            y=-620, z=880, rx=90))
        # rear fender skirt
        parts.append(s3d.at(s3d.material(s3d.box("rear_fender", 300, 300, 120), *TEAL),
                            y=760, z=180))

    fork = s3d.group("steer_fork_leaf",
                     s3d.at(s3d.material(s3d.box("fork_leg", 60, 60, 420), *STEEL),
                            x=-120, y=-560, z=140),
                     s3d.at(s3d.material(s3d.box("fork_leg_r", 60, 60, 420), *STEEL),
                            x=120, y=-560, z=140))
    s3d.joint("steer_fork", fork, on=s3d.bbox(parts[3], "-Y-Z"),
              kind="revolute", axis="Z", range=(-35, 35))
    parts.append(fork)
    return s3d.assembly("moto_vespa_retro_scooter", *parts)
