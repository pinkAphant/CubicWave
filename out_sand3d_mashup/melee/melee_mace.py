"""Twenty-Spike Mace (1H) — flanged icosahedral war mace with 20 directional spikes ported from threejs-khr-melee, ~815 mm tall, seated at z=0."""
import math
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#3F4B59")
GRIP = ("leather", "#503527")
WRAP = ("leather", "#2F2019")


def _icosahedron_face_normals():
    phi = (1.0 + math.sqrt(5.0)) * 0.5
    verts = [
        (-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0),
        (0, -1, phi), (0, 1, phi), (0, -1, -phi), (0, 1, -phi),
        (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1),
    ]
    faces = [
        (0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
        (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
        (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
        (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1),
    ]
    normals = []
    for a, b, c in faces:
        cx = (verts[a][0] + verts[b][0] + verts[c][0]) / 3.0
        cy = (verts[a][1] + verts[b][1] + verts[c][1]) / 3.0
        cz = (verts[a][2] + verts[b][2] + verts[c][2]) / 3.0
        mag = math.sqrt(cx * cx + cy * cy + cz * cz)
        normals.append((cx / mag, cy / mag, cz / mag))
    return normals


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['mace'])
    pommel_size = 30.0
    grip_len = 200.0
    grip_r = 21.0
    grip_ribs = 6
    shaft_len = 360.0
    mace_r = 105.0
    spike_len = 60.0

    # Disk pommel seated at z=0
    disk_h = pommel_size * 0.6
    collar_h = max(8.0, pommel_size * 0.28)
    with s3d.facets(10):
        pommel = s3d.material(
            s3d.cone("pommel_disk", pommel_size * 1.7, disk_h, d2=pommel_size * 2.0),
            *DARK_STEEL,
        )
        parts.append(s3d.at(pommel, z=0.0))

    with s3d.facets(12):
        p_collar = s3d.material(
            s3d.cone("pommel_tang_collar", max(grip_r * 2.08, pommel_size * 1.04), collar_h, d2=grip_r * 2.18),
            *DARK_STEEL,
        )
        parts.append(s3d.at(p_collar, z=disk_h - 2.0))

        # Ribbed leather grip
        z_grip_bot = disk_h + collar_h - 2.0
        grip = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *GRIP,
        )
        parts.append(s3d.at(grip, z=z_grip_bot))

        for i in range(grip_ribs):
            t = i / (grip_ribs - 1)
            rz = z_grip_bot + grip_len * (0.09 + 0.82 * t)
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", grip_r * 2.22, 9.0), *WRAP)
            parts.append(s3d.at(rib, z=rz - 4.5))

        # Shaft transition collar + reinforced steel shaft
        z_shaft = z_grip_bot + grip_len
        g_collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.24, 14.0, d2=grip_r * 2.08),
            *DARK_STEEL,
        )
        parts.append(s3d.at(g_collar, z=z_shaft - 4.0))

        shaft = s3d.material(
            s3d.cone("shaft_main", grip_r * 1.80, shaft_len + 4.0, d2=grip_r * 1.64),
            *DARK_STEEL,
        )
        parts.append(s3d.at(shaft, z=z_shaft + 6.0))

    # Flared mace neck collar
    z_head_base = z_shaft + 8.0 + shaft_len
    with s3d.facets(8):
        neck = s3d.material(
            s3d.cone("mace_tang_collar", grip_r * 1.84, 24.0, d2=grip_r * 2.30),
            *DARK_STEEL,
        )
        parts.append(s3d.at(neck, z=z_head_base - 14.0))

    # Mace spherical/faceted core
    center_z = z_head_base + mace_r * 0.82
    with s3d.facets(10):
        core = s3d.material(s3d.sphere("mace_core_20face", mace_r * 2.0), *DARK_STEEL)
        parts.append(s3d.at(core, z=center_z))

    # 20 spikes oriented along the 20 icosahedron face normals
    inradius = mace_r * 0.78
    with s3d.facets(3):
        for idx, (nx, ny, nz) in enumerate(_icosahedron_face_normals()):
            # Orient +Z cone axis to (nx, ny, nz): tilt by theta around Y then spin by phi around Z
            theta = math.degrees(math.acos(max(-1.0, min(1.0, nz))))
            phi = math.degrees(math.atan2(ny, nx))
            bx = nx * inradius
            by = ny * inradius
            bz = center_z + nz * inradius
            spike = s3d.material(
                s3d.cone(f"mace_spike_{idx:02d}", 38.0, spike_len, d2=2.0),
                *STEEL,
            )
            parts.append(s3d.at(spike, x=bx, y=by, z=bz, ry=theta, rz=phi))

    asm = s3d.assembly("melee_mace", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
