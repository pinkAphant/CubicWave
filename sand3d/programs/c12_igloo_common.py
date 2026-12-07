"""Shared exact twelve-sector ice-course geometry for WO-C12-013.

Every ring vertex is an integer radius times 0, 1/2, or sqrt(3)/2.  Thus every
plan coordinate is exactly in (a + b sqrt(3)) / 2 without rounded polar poses.
"""
import math

import sand3d as s3d

SECTORS = 12
ENTRY_SECTORS = (9, 10)          # their shared vertex points at 300 degrees
ICE = ("ceramic", "#DCE9ED")
PACKED_SNOW = ("ceramic", "#F1F3F0")
SQRT3 = math.sqrt(3.0)

# x/y multipliers at 0, 30, ... 330 degrees, with no arbitrary-angle rotation.
_RING_FACTORS = (
    (1.0, 0.0), (SQRT3 / 2, 0.5), (0.5, SQRT3 / 2), (0.0, 1.0),
    (-0.5, SQRT3 / 2), (-SQRT3 / 2, 0.5), (-1.0, 0.0),
    (-SQRT3 / 2, -0.5), (-0.5, -SQRT3 / 2), (0.0, -1.0),
    (0.5, -SQRT3 / 2), (SQRT3 / 2, -0.5),
)


def ring_points(radius):
    """Twelve counter-clockwise exact-lattice vertices, radius in integer mm."""
    return [(radius * fx, radius * fy) for fx, fy in _RING_FACTORS]


def sector_profile(outer_radius, inner_radius, sector):
    """Closed annular-sector outline; adjacent sectors share identical points."""
    outer = ring_points(outer_radius)
    inner = ring_points(inner_radius)
    nxt = (sector + 1) % SECTORS
    return [outer[sector], outer[nxt], inner[nxt], inner[sector]]


def _discard_cap_slivers(obj):
    """Triangulate without retaining numerical slivers that collapse on rebase."""
    from mathutils import Vector

    mesh = obj.data
    mesh.calc_loop_triangles()
    coords = [vertex.co.copy() for vertex in mesh.vertices]
    lo = [min(v[k] for v in coords) for k in range(3)]
    hi = [max(v[k] for v in coords) for k in range(3)]
    centre = Vector([(lo[k] + hi[k]) / 2.0 for k in range(3)])
    faces = []
    for triangle in mesh.loop_triangles:
        indices = list(triangle.vertices)
        points = [coords[i] - centre for i in indices]
        cross2 = (points[1] - points[0]).cross(points[2] - points[0]).length_squared
        if cross2 > 1.0:  # mm^4; far below any intentional ice face
            faces.append(indices)
    if len(faces) != len(mesh.loop_triangles):
        mesh.clear_geometry()
        mesh.from_pydata(coords, [], faces)
        mesh.update()
    return obj


def annular_sector(name, course, sector):
    """One closed tapered ice block from (z0,z1,ro0,ro1,ri0,ri1)."""
    z0, z1, ro0, ro1, ri0, ri1 = course
    low = s3d.at(s3d.poly(sector_profile(ro0, ri0, sector)), z=z0)
    high = s3d.at(s3d.poly(sector_profile(ro1, ri1, sector)), z=z1)
    block = s3d.loft(name, low, high)
    s3d.material(block, *ICE)
    return block


def radial_point(radius, angle_deg):
    angle = math.radians(angle_deg)
    return radius * math.cos(angle), radius * math.sin(angle)


def place_radial(obj, radius, angle_deg):
    """Place local -Y outward on a C12 radial yaw and local +Y inward."""
    x, y = radial_point(radius, angle_deg)
    return s3d.at(obj, rz=angle_deg + 90, x=x, y=y)


def entry_cutter(width, height, angle_deg, radial_center=4500, depth=3400):
    x, y = radial_point(radial_center, angle_deg)
    return s3d.at(s3d.box("entry_aperture_tool", width, depth, height),
                  rz=angle_deg + 90, x=x, y=y)


def dome_parts(courses, crown_radius, crown_thickness, vent_diameter,
               entry_angle=300, entry_width=1800, entry_height=2400):
    """Supported courses plus a closed crown with only entry/vent apertures."""
    parts = []
    for index, course in enumerate(courses):
        for sector in range(SECTORS):
            block = annular_sector(f"course_{index:02d}_sector_{sector:02d}", course, sector)
            if course[0] < entry_height and sector in ENTRY_SECTORS:
                block = s3d.cut(block, entry_cutter(
                    entry_width, entry_height, entry_angle,
                    radial_center=courses[0][2] * 0.9))
            parts.append(_discard_cap_slivers(block))
    crown_base = courses[-1][1]
    crown = s3d.at(s3d.extrude("closed_crown", s3d.polygon(12, 2 * crown_radius),
                               crown_thickness), z=crown_base)
    s3d.material(crown, *PACKED_SNOW)
    vent = s3d.at(s3d.cylinder("vent_aperture_tool", vent_diameter,
                               crown_thickness + 200), z=crown_base - 100)
    parts.append(s3d.cut(crown, vent))
    return parts
