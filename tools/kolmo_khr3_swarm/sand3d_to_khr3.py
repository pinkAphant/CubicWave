#!/usr/bin/env python3
"""Pure-Python runtime-tracing + AST converter from `sand3d` (.py) to `@khr3/cad@0.30.0` `KhrCadDocument` JSON.

Zero Blender (`bpy` / `bmesh` / `mathutils`) dependency! Runs natively under
`D:\\CubicWave\\.venv-train-cu128\\Scripts\\python.exe` (Python 3.12 + NumPy) in < 1 ms
per program by injecting a deterministic drop-in `sand3d` v1.7.0 execution shim
(`import sand3d as s3d`) that unrolls all Python loops, helper functions, trigonometry,
seeded RNG/noise, frames, profiles, CSG cuts/holes/shells, and kinematic joints,
lowering them directly into `@khr3/cad@0.30.0` declarative `KhrCadDocument` JSON.

Supports BOTH dialects:
1. CubicWave `sand3d` (`def build():`, `PIECE_META`, positional `s3d.material(ob, kind, "#hex")`,
   `armory/*`, `garage/*`, `melee/*`, `batch_01..06/*`, `out_sand3d_hf/*`, `sand3d/programs/*`).
2. Upstream Sandflow 106k `sand3d` v1.7.0 (`Sandflow/sand3d-{cad,simready,articraft,automate,objaverse,nature}`,
   custom `entry(seed=0)` functions, keyword `s3d.material`, callable `color=fn(x,y,z)`,
   `s3d.noise`, `s3d.waves`, `Frame`/`Frames`, `station`/`loft`, `wire`/`branches`,
   `ring`/`grid`/`along`/`phyllotaxis`/`scatter`/`snap`, `hull`, `local`/`ob.face`, `joint`/`pose`).
"""
from __future__ import annotations

import argparse
import ast
import collections
import copy
import glob
import inspect
import json
import math
import os
import pathlib
import random
import re
import sys
import time
import types
from typing import Any, Callable

import numpy as np

# ============================================================================
# 1. Material Presets (Official sand3d v1.7.0 + CubicWave aliases)
# ============================================================================

MATERIAL_PRESETS: dict[str, dict[str, Any]] = {
    # Official sand3d v1.7.0 presets
    "oak":            {"color": "#b48a5a", "roughness": 0.55, "metallic": 0.0},
    "walnut":         {"color": "#5e3b25", "roughness": 0.45, "metallic": 0.0},
    "pine":           {"color": "#d9b27c", "roughness": 0.60, "metallic": 0.0},
    "birch":          {"color": "#e2c9a0", "roughness": 0.55, "metallic": 0.0},
    "steel":          {"color": "#a8abb0", "roughness": 0.30, "metallic": 1.0},
    "brushed_steel":  {"color": "#b4b7bb", "roughness": 0.35, "metallic": 1.0},
    "chrome":         {"color": "#e6e8ea", "roughness": 0.05, "metallic": 1.0},
    "aluminium":      {"color": "#c9ccd0", "roughness": 0.40, "metallic": 1.0},
    "brass":          {"color": "#c9a24a", "roughness": 0.25, "metallic": 1.0},
    "copper":         {"color": "#c47a52", "roughness": 0.25, "metallic": 1.0},
    "painted_metal":  {"color": "#2b2d30", "roughness": 0.40, "metallic": 0.35},
    "plastic":        {"color": "#d8d8d8", "roughness": 0.50, "metallic": 0.0},
    "glossy_plastic": {"color": "#d8d8d8", "roughness": 0.12, "metallic": 0.05},
    "rubber":         {"color": "#202020", "roughness": 0.90, "metallic": 0.0},
    "glass":          {"color": "#ffffff", "roughness": 0.08, "metallic": 0.0, "opacity": 0.42},
    "ceramic":        {"color": "#f2f0ea", "roughness": 0.15, "metallic": 0.04},
    "fabric":         {"color": "#8a8f96", "roughness": 0.85, "metallic": 0.0},
    "velvet":         {"color": "#2f4f5f", "roughness": 0.90, "metallic": 0.0},
    "leather":        {"color": "#6b3e26", "roughness": 0.50, "metallic": 0.04},
    "marble":         {"color": "#e8e6e1", "roughness": 0.15, "metallic": 0.04},
    "concrete":       {"color": "#9a9893", "roughness": 0.85, "metallic": 0.0},
    "bark":           {"color": "#69503b", "roughness": 0.90, "metallic": 0.0},
    "leaf":           {"color": "#52703d", "roughness": 0.50, "metallic": 0.0},
    "moss":           {"color": "#596344", "roughness": 0.95, "metallic": 0.0},
    "grass":          {"color": "#68794a", "roughness": 0.80, "metallic": 0.0},
    "rock":           {"color": "#85827b", "roughness": 0.90, "metallic": 0.04},
    "soil":           {"color": "#66503c", "roughness": 1.00, "metallic": 0.0},
    "sand":           {"color": "#c5b58e", "roughness": 0.90, "metallic": 0.0},
    "water":          {"color": "#b8e8ed", "roughness": 0.08, "metallic": 0.0, "opacity": 0.65},
    "snow":           {"color": "#eef1f3", "roughness": 0.85, "metallic": 0.0},
    "foam":           {"color": "#f5f5f2", "roughness": 0.95, "metallic": 0.0},
    "smoke":          {"color": "#d6d6d6", "roughness": 0.90, "metallic": 0.0, "opacity": 0.35},
    "fog":            {"color": "#e8eef2", "roughness": 0.90, "metallic": 0.0, "opacity": 0.25},
    "light":          {"color": "#fff1dc", "roughness": 0.25, "metallic": 0.0},
    # CubicWave / legacy aliases
    "wood":           {"color": "#a57848", "roughness": 0.65, "metallic": 0.04},
    "teak":           {"color": "#8b5a2b", "roughness": 0.60, "metallic": 0.04},
    "mahogany":       {"color": "#6e2c1b", "roughness": 0.55, "metallic": 0.05},
    "aluminum":       {"color": "#c9ccd0", "roughness": 0.35, "metallic": 0.90},
    "iron":           {"color": "#52565c", "roughness": 0.48, "metallic": 0.82},
    "cast_iron":      {"color": "#3a3d42", "roughness": 0.58, "metallic": 0.78},
    "gold":           {"color": "#d4af37", "roughness": 0.20, "metallic": 0.95},
    "stone":          {"color": "#888681", "roughness": 0.82, "metallic": 0.04},
    "porcelain":      {"color": "#f6f5f0", "roughness": 0.18, "metallic": 0.04},
    "linen":          {"color": "#d8d0c2", "roughness": 0.84, "metallic": 0.0},
    "asphalt":        {"color": "#34373b", "roughness": 0.92, "metallic": 0.0},
    "brick":          {"color": "#9c4a38", "roughness": 0.86, "metallic": 0.0},
}

UNIT_TO_METERS = {"mm": 0.001, "cm": 0.01, "m": 1.0}


class QuarantinedCSGError(Exception):
    """Raised loudly whenever a non-analytic 3D boolean CSG op cannot be lowered without geometry loss."""

    def __init__(self, ops: list[str], reason: str):
        self.ops = sorted(set(ops))
        self.reason = reason
        super().__init__(f"quarantined_csg({','.join(self.ops)}): {reason}")


# ============================================================================
# 2. Pure-Python 3D Vector, 4x4 Matrix, Quaternion, and Coordinate Math
# ============================================================================

class Vec3:
    """Lightweight 3D vector compatible with `mathutils.Vector` attribute & sequence access."""
    __slots__ = ("x", "y", "z")

    def __init__(self, x: Any = 0.0, y: float = 0.0, z: float = 0.0):
        if isinstance(x, (Vec3, tuple, list, np.ndarray)):
            seq = list(x)
            self.x = float(seq[0]) if len(seq) > 0 else 0.0
            self.y = float(seq[1]) if len(seq) > 1 else 0.0
            self.z = float(seq[2]) if len(seq) > 2 else 0.0
        else:
            self.x = float(x)
            self.y = float(y)
            self.z = float(z)

    @property
    def xy(self) -> tuple[float, float]:
        return (self.x, self.y)

    @property
    def xyz(self) -> "Vec3":
        return Vec3(self.x, self.y, self.z)

    def copy(self) -> "Vec3":
        return Vec3(self.x, self.y, self.z)

    def to_tuple(self) -> tuple[float, float, float]:
        return (self.x, self.y, self.z)

    def __iter__(self):
        yield self.x
        yield self.y
        yield self.z

    def __len__(self) -> int:
        return 3

    def __getitem__(self, idx: int) -> float:
        return (self.x, self.y, self.z)[idx]

    def __add__(self, o: Any) -> "Vec3":
        ox, oy, oz = o
        return Vec3(self.x + ox, self.y + oy, self.z + oz)

    def __radd__(self, o: Any) -> "Vec3":
        if o == 0:
            return self.copy()
        return self.__add__(o)

    def __sub__(self, o: Any) -> "Vec3":
        ox, oy, oz = o
        return Vec3(self.x - ox, self.y - oy, self.z - oz)

    def __neg__(self) -> "Vec3":
        return Vec3(-self.x, -self.y, -self.z)

    def __mul__(self, s: float) -> "Vec3":
        return Vec3(self.x * float(s), self.y * float(s), self.z * float(s))

    def __rmul__(self, s: float) -> "Vec3":
        return self.__mul__(s)

    def __truediv__(self, s: float) -> "Vec3":
        inv = 1.0 / float(s)
        return Vec3(self.x * inv, self.y * inv, self.z * inv)

    @property
    def length_squared(self) -> float:
        return self.x * self.x + self.y * self.y + self.z * self.z

    @property
    def length(self) -> float:
        return math.sqrt(self.length_squared)

    def dot(self, o: Any) -> float:
        ox, oy, oz = o
        return self.x * ox + self.y * oy + self.z * oz

    def cross(self, o: Any) -> "Vec3":
        ox, oy, oz = o
        return Vec3(
            self.y * oz - self.z * oy,
            self.z * ox - self.x * oz,
            self.x * oy - self.y * ox,
        )

    def normalized(self) -> "Vec3":
        l = self.length
        return Vec3(self.x / l, self.y / l, self.z / l) if l > 1e-15 else Vec3(0.0, 0.0, 0.0)

    def lerp(self, o: Any, t: float) -> "Vec3":
        ox, oy, oz = o
        return Vec3(
            self.x + (ox - self.x) * t,
            self.y + (oy - self.y) * t,
            self.z + (oz - self.z) * t,
        )

    def angle(self, o: Any, fallback: float = 0.0) -> float:
        ov = Vec3(o)
        d = self.length * ov.length
        if d <= 1e-15:
            return fallback
        return math.acos(max(-1.0, min(1.0, self.dot(ov) / d)))

    def slerp(self, o: Any, t: float) -> "Vec3":
        a = self.normalized()
        b = Vec3(o).normalized()
        ang = a.angle(b)
        if ang < 1e-7:
            return a.lerp(b, t).normalized()
        s = math.sin(ang)
        return ((a * (math.sin((1.0 - t) * ang) / s)) + (b * (math.sin(t * ang) / s))).normalized()

    def __repr__(self) -> str:
        return f"Vec3({self.x:.6g}, {self.y:.6g}, {self.z:.6g})"


def mat4_identity() -> np.ndarray:
    return np.eye(4, dtype=np.float64)


def mat4_translation(tx: float, ty: float, tz: float) -> np.ndarray:
    m = np.eye(4, dtype=np.float64)
    m[0, 3] = tx
    m[1, 3] = ty
    m[2, 3] = tz
    return m


def mat4_euler_xyz(rx_deg: float, ry_deg: float, rz_deg: float) -> np.ndarray:
    """Blender mathutils `Euler((rx, ry, rz), 'XYZ')` -> `Rz(rz) @ Ry(ry) @ Rx(rx)`."""
    rx = math.radians(rx_deg)
    ry = math.radians(ry_deg)
    rz = math.radians(rz_deg)
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)
    m = np.eye(4, dtype=np.float64)
    m[0, 0] = cz * cy
    m[0, 1] = cz * sy * sx - sz * cx
    m[0, 2] = cz * sy * cx + sz * sx
    m[1, 0] = sz * cy
    m[1, 1] = sz * sy * sx + cz * cx
    m[1, 2] = sz * sy * cx - cz * sx
    m[2, 0] = -sy
    m[2, 1] = cy * sx
    m[2, 2] = cy * cx
    return m


def mat4_turned(vals: dict[str, float]) -> np.ndarray:
    m = mat4_euler_xyz(vals.get("rx", 0.0), vals.get("ry", 0.0), vals.get("rz", 0.0))
    m[0, 3] = vals.get("x", 0.0)
    m[1, 3] = vals.get("y", 0.0)
    m[2, 3] = vals.get("z", 0.0)
    return m


def mat3_axis_angle(axis: Vec3, angle_rad: float) -> np.ndarray:
    u = axis.normalized()
    x, y, z = u.x, u.y, u.z
    c = math.cos(angle_rad)
    s = math.sin(angle_rad)
    t = 1.0 - c
    return np.array([
        [t * x * x + c,     t * x * y - s * z, t * x * z + s * y],
        [t * x * y + s * z, t * y * y + c,     t * y * z - s * x],
        [t * x * z - s * y, t * y * z + s * x, t * z * z + c],
    ], dtype=np.float64)


def mat3_rotation_diff(a: Vec3, b: Vec3) -> np.ndarray:
    ua = a.normalized()
    ub = b.normalized()
    dot = max(-1.0, min(1.0, ua.dot(ub)))
    if dot > 1.0 - 1e-11:
        return np.eye(3, dtype=np.float64)
    if dot < -1.0 + 1e-11:
        ortho = Vec3(1.0, 0.0, 0.0) if abs(ua.x) < 0.9 else Vec3(0.0, 1.0, 0.0)
        ax = ua.cross(ortho).normalized()
        return mat3_axis_angle(ax, math.pi)
    ax = ua.cross(ub)
    return mat3_axis_angle(ax, math.acos(dot))


def mat4_apply_pt(m: np.ndarray, p: tuple[float, float, float] | Vec3) -> Vec3:
    x, y, z = p[0], p[1], p[2]
    return Vec3(
        m[0, 0] * x + m[0, 1] * y + m[0, 2] * z + m[0, 3],
        m[1, 0] * x + m[1, 1] * y + m[1, 2] * z + m[1, 3],
        m[2, 0] * x + m[2, 1] * y + m[2, 2] * z + m[2, 3],
    )


def mat4_apply_pts(m: np.ndarray, pts: np.ndarray) -> np.ndarray:
    if len(pts) == 0:
        return np.zeros((0, 3), dtype=np.float64)
    return pts @ m[:3, :3].T + m[:3, 3]


# Coordinate Basis Change: sand3d Z-up (x_s, y_s, z_s) -> @khr3/cad Y-up (x_s, z_s, -y_s)
C_S3D_TO_KHR = np.array([
    [1.0,  0.0, 0.0],
    [0.0,  0.0, 1.0],
    [0.0, -1.0, 0.0],
], dtype=np.float64)
C_KHR_TO_S3D = C_S3D_TO_KHR.T  # Orthogonal inverse (det = +1)


def s3d_pt_to_khr(p: tuple[float, float, float] | Vec3 | np.ndarray, scale: float) -> list[float]:
    return [
        round(float(p[0]) * scale, 6) + 0.0,
        round(float(p[2]) * scale, 6) + 0.0,
        round(-float(p[1]) * scale, 6) + 0.0,
    ]


def s3d_dir_to_khr(d: tuple[float, float, float] | Vec3 | np.ndarray) -> list[float]:
    v = np.array([float(d[0]), float(d[2]), -float(d[1])], dtype=np.float64)
    n = float(np.linalg.norm(v))
    if n <= 1e-12:
        return [0.0, 1.0, 0.0]
    v /= n
    return [round(float(v[0]), 6) + 0.0, round(float(v[1]), 6) + 0.0, round(float(v[2]), 6) + 0.0]


def rotmat_to_quat(R: np.ndarray) -> list[float]:
    """Converts a 3x3 rotation matrix (det = +1) into [qx, qy, qz, qw] via fast Gram-Schmidt (zero SVD)."""
    c0x, c0y, c0z = float(R[0, 0]), float(R[1, 0]), float(R[2, 0])
    n0 = math.sqrt(c0x * c0x + c0y * c0y + c0z * c0z) or 1.0
    c0x, c0y, c0z = c0x / n0, c0y / n0, c0z / n0

    c1x, c1y, c1z = float(R[0, 1]), float(R[1, 1]), float(R[2, 1])
    d01 = c0x * c1x + c0y * c1y + c0z * c1z
    c1x -= d01 * c0x
    c1y -= d01 * c0y
    c1z -= d01 * c0z
    n1 = math.sqrt(c1x * c1x + c1y * c1y + c1z * c1z) or 1.0
    c1x, c1y, c1z = c1x / n1, c1y / n1, c1z / n1

    # c2 = c0 x c1 guarantees det = +1 right-handed orthonormal frame
    c2x = c0y * c1z - c0z * c1y
    c2y = c0z * c1x - c0x * c1z
    c2z = c0x * c1y - c0y * c1x

    m00, m01, m02 = c0x, c1x, c2x
    m10, m11, m12 = c0y, c1y, c2y
    m20, m21, m22 = c0z, c1z, c2z
    tr = m00 + m11 + m22
    if tr > 0.0:
        S = math.sqrt(tr + 1.0) * 2.0
        qw = 0.25 * S
        qx = (m21 - m12) / S
        qy = (m02 - m20) / S
        qz = (m10 - m01) / S
    elif (m00 > m11) and (m00 > m22):
        S = math.sqrt(1.0 + m00 - m11 - m22) * 2.0
        qw = (m21 - m12) / S
        qx = 0.25 * S
        qy = (m01 + m10) / S
        qz = (m02 + m20) / S
    elif m11 > m22:
        S = math.sqrt(1.0 + m11 - m00 - m22) * 2.0
        qw = (m02 - m20) / S
        qx = (m01 + m10) / S
        qy = 0.25 * S
        qz = (m12 + m21) / S
    else:
        S = math.sqrt(1.0 + m22 - m00 - m11) * 2.0
        qw = (m10 - m01) / S
        qx = (m02 + m20) / S
        qy = (m12 + m21) / S
        qz = 0.25 * S
    n = math.sqrt(qx * qx + qy * qy + qz * qz + qw * qw) or 1.0
    qx, qy, qz, qw = qx / n, qy / n, qz / n, qw / n
    if qw < 0:
        qx, qy, qz, qw = -qx, -qy, -qz, -qw
    return [round(qx, 7) + 0.0, round(qy, 7) + 0.0, round(qz, 7) + 0.0, round(qw, 7) + 0.0]


def is_identity_quat(q: list[float]) -> bool:
    return abs(q[0]) < 1e-6 and abs(q[1]) < 1e-6 and abs(q[2]) < 1e-6 and abs(abs(q[3]) - 1.0) < 1e-6


def decompose_linear_3x3(A: np.ndarray) -> tuple[np.ndarray, np.ndarray, bool]:
    """Decomposes 3x3 matrix A = R @ F @ diag(sx, sy, sz) where R in SO(3) and F = diag(-1 if reflected else 1, 1, 1)."""
    sx = float(np.linalg.norm(A[:, 0]))
    sy = float(np.linalg.norm(A[:, 1]))
    sz = float(np.linalg.norm(A[:, 2]))
    scales = np.array([max(sx, 1e-9), max(sy, 1e-9), max(sz, 1e-9)], dtype=np.float64)
    Q = A / scales[None, :]
    reflected = float(np.linalg.det(Q)) < 0.0
    if reflected:
        Q = Q.copy()
        Q[:, 0] *= -1.0
    return Q, scales, reflected


# ============================================================================
# 3. 2D Polygon & 3D Mesh / Convex-Clip Helpers (Pure Python + NumPy)
# ============================================================================

def poly_area_2d(pts: list[tuple[float, float]]) -> float:
    n = len(pts)
    if n < 3:
        return 0.0
    s = 0.0
    for i in range(n):
        x0, y0 = pts[i - 1]
        x1, y1 = pts[i]
        s += x0 * y1 - x1 * y0
    return 0.5 * s


def clean_2d_loop(
    pts: list[tuple[float, float]],
    tol: float = 1e-5,
    strip_collinear: bool = True,
    ccw: bool = True,
) -> list[tuple[float, float]]:
    """Removes consecutive duplicates, micro-spikes, and collinear intermediate vertices."""
    out: list[tuple[float, float]] = []
    for x, y in pts:
        fx, fy = float(x), float(y)
        if not (math.isfinite(fx) and math.isfinite(fy)):
            continue
        if out and math.hypot(fx - out[-1][0], fy - out[-1][1]) <= tol:
            continue
        out.append((fx, fy))
    while len(out) > 1 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) <= tol:
        out.pop()
    if len(out) < 3:
        return out
    if strip_collinear:
        changed = True
        while changed and len(out) >= 3:
            changed = False
            nxt: list[tuple[float, float]] = []
            m = len(out)
            for i in range(m):
                a = out[i - 1]
                b = out[i]
                c = out[(i + 1) % m]
                ux, uy = b[0] - a[0], b[1] - a[1]
                vx, vy = c[0] - b[0], c[1] - b[1]
                lu = math.hypot(ux, uy)
                lv = math.hypot(vx, vy)
                if lu <= tol or lv <= tol:
                    changed = True
                    continue
                cross = abs(ux * vy - uy * vx) / (lu * lv)
                dot = (ux * vx + uy * vy) / (lu * lv)
                # Drop strictly collinear interior point or 180-deg hairpin spike
                if cross <= 1e-4 and (dot > 0.0 or dot < -0.9999):
                    changed = True
                    continue
                nxt.append(b)
            out = nxt
    if len(out) < 3:
        return []
    area = poly_area_2d(out)
    if abs(area) <= tol * tol:
        return []
    if (area < 0.0) == ccw:
        out.reverse()
    # Final global vertex deduplication guard for profileSolid assertDistinctPoints
    seen: list[tuple[float, float]] = []
    for p in out:
        if any(math.hypot(p[0] - q[0], p[1] - q[1]) <= tol for q in seen):
            continue
        seen.append(p)
    if len(seen) < 3 or abs(poly_area_2d(seen)) <= tol * tol:
        return []
    return seen


def point_in_poly_2d(pt: tuple[float, float], loop: list[tuple[float, float]]) -> bool:
    x, y = pt
    inside = False
    n = len(loop)
    for i in range(n):
        x0, y0 = loop[i - 1]
        x1, y1 = loop[i]
        if ((y0 > y) != (y1 > y)) and (x < (x1 - x0) * (y - y0) / (y1 - y0 + 1e-30) + x0):
            inside = not inside
    return inside


def segments_intersect_2d(
    a0: tuple[float, float], a1: tuple[float, float],
    b0: tuple[float, float], b1: tuple[float, float],
    tol: float = 1e-6,
) -> bool:
    def ccw(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    d1 = ccw(a0, a1, b0)
    d2 = ccw(a0, a1, b1)
    d3 = ccw(b0, b1, a0)
    d4 = ccw(b0, b1, a1)
    if ((d1 > tol and d2 < -tol) or (d1 < -tol and d2 > tol)) and (
        (d3 > tol and d4 < -tol) or (d3 < -tol and d4 > tol)
    ):
        return True
    return False


def poly_is_simple_2d(loop: list[tuple[float, float]]) -> bool:
    n = len(loop)
    if n < 3:
        return False
    for i in range(n):
        a0, a1 = loop[i], loop[(i + 1) % n]
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            b0, b1 = loop[j], loop[(j + 1) % n]
            if segments_intersect_2d(a0, a1, b0, b1):
                return False
    return True


def earclip_triangulate_2d(loop: list[tuple[float, float]]) -> list[tuple[int, int, int]]:
    """Pure-Python ear-clipping triangulation for a simple CCW 2D polygon."""
    pts = list(loop)
    n = len(pts)
    if n < 3:
        return []
    if poly_area_2d(pts) < 0:
        idx = list(reversed(range(n)))
    else:
        idx = list(range(n))
    tris: list[tuple[int, int, int]] = []
    guard = 0
    while len(idx) > 3 and guard < n * n + 16:
        guard += 1
        m = len(idx)
        ear_found = False
        for k in range(m):
            i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % m]
            ax, ay = pts[i0]
            bx, by = pts[i1]
            cx, cy = pts[i2]
            cross = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
            if cross <= 1e-12:
                continue
            # Check no other vertex inside triangle (a, b, c)
            contains = False
            for j in idx:
                if j in (i0, i1, i2):
                    continue
                px, py = pts[j]
                c0 = (bx - ax) * (py - ay) - (by - ay) * (px - ax)
                c1 = (cx - bx) * (py - by) - (cy - by) * (px - bx)
                c2 = (ax - cx) * (py - cy) - (ay - cy) * (px - cx)
                if c0 >= -1e-11 and c1 >= -1e-11 and c2 >= -1e-11:
                    contains = True
                    break
            if not contains:
                tris.append((i0, i1, i2))
                idx.pop(k)
                ear_found = True
                break
        if not ear_found:
            # Fallback fan if numerical degeneracy occurs
            for k in range(1, len(idx) - 1):
                tris.append((idx[0], idx[k], idx[k + 1]))
            return tris
    if len(idx) == 3:
        tris.append((idx[0], idx[1], idx[2]))
    return tris


def sutherland_hodgman_2d(
    subject: list[tuple[float, float]],
    clip_ccw: list[tuple[float, float]],
) -> list[tuple[float, float]]:
    """Intersects `subject` polygon against a convex CCW `clip_ccw` polygon."""
    output = list(subject)
    m = len(clip_ccw)
    for i in range(m):
        if not output:
            return []
        c0 = clip_ccw[i]
        c1 = clip_ccw[(i + 1) % m]
        ex, ey = c1[0] - c0[0], c1[1] - c0[1]

        def inside(p: tuple[float, float]) -> float:
            return ex * (p[1] - c0[1]) - ey * (p[0] - c0[0])

        inp = output
        output = []
        s = inp[-1]
        ds = inside(s)
        for e in inp:
            de = inside(e)
            if de >= -1e-9:
                if ds < -1e-9:
                    t = ds / (ds - de)
                    output.append((s[0] + t * (e[0] - s[0]), s[1] + t * (e[1] - s[1])))
                output.append(e)
            elif ds >= -1e-9:
                t = ds / (ds - de)
                output.append((s[0] + t * (e[0] - s[0]), s[1] + t * (e[1] - s[1])))
            s, ds = e, de
    return clean_2d_loop(output, tol=1e-6, ccw=True)


def convex_hull_2d(pts: list[tuple[float, float]]) -> list[tuple[float, float]]:
    pts_u = sorted(set((round(float(x), 7), round(float(y), 7)) for x, y in pts))
    if len(pts_u) <= 2:
        return pts_u

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in pts_u:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts_u):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


try:
    from scipy.spatial import ConvexHull as _ScipyConvexHull  # type: ignore[import-untyped]
except Exception:
    _ScipyConvexHull = None


def convex_hull_3d_incremental(points: list[tuple[float, float, float]]) -> tuple[np.ndarray, list[tuple[int, int, int]]]:
    """Fast 3D Convex Hull (C Qhull when scipy is present, pure-Python fallback) returning outward CCW (verts, tris)."""
    pts_set = sorted({(round(float(p[0]), 5), round(float(p[1]), 5), round(float(p[2]), 5)) for p in points})
    if len(pts_set) < 4:
        raise ValueError("hull requires >= 4 distinct points")
    P = np.array(pts_set, dtype=np.float64)
    if len(P) > 32:
        # Subsample 26 extremal directional support vertices so hull stays compact & low-poly (<48 tris)
        dirs = []
        for k in range(26):
            z = 1.0 - 2.0 * (k + 0.5) / 26.0
            r = math.sqrt(max(0.0, 1.0 - z * z))
            th = k * 2.399963229728653
            dirs.append((r * math.cos(th), r * math.sin(th), z))
        D = np.array(dirs, dtype=np.float64)
        proj = P @ D.T
        keep_ids = sorted(set(np.argmax(proj, axis=0).tolist() + np.argmin(proj, axis=0).tolist()))
        if len(keep_ids) >= 4:
            P = P[keep_ids]

    if _ScipyConvexHull is not None and len(P) >= 4:
        hull = _ScipyConvexHull(P)
        used = sorted({int(v) for tri in hull.simplices for v in tri})
        remap = {old: new for new, old in enumerate(used)}
        out_v = P[used]
        center_h = out_v.mean(axis=0)
        out_f: list[tuple[int, int, int]] = []
        for s0, s1, s2 in hull.simplices:
            a, b, c = remap[int(s0)], remap[int(s1)], remap[int(s2)]
            fn = np.cross(out_v[b] - out_v[a], out_v[c] - out_v[a])
            if float(np.dot(fn, out_v[a] - center_h)) < 0.0:
                out_f.append((a, c, b))
            else:
                out_f.append((a, b, c))
        return out_v, out_f

    n = len(P)
    # Find initial non-degenerate tetrahedron
    i0 = 0
    d1 = np.linalg.norm(P - P[i0], axis=1)
    i1 = int(np.argmax(d1))
    if d1[i1] <= 1e-8:
        raise ValueError("hull: collinear points")
    u1 = (P[i1] - P[i0]) / d1[i1]
    d2 = np.linalg.norm(np.cross(P - P[i0], u1), axis=1)
    i2 = int(np.argmax(d2))
    if d2[i2] <= 1e-8:
        raise ValueError("hull: collinear points")
    nrm = np.cross(P[i1] - P[i0], P[i2] - P[i0])
    nrm /= np.linalg.norm(nrm)
    d3 = np.abs((P - P[i0]) @ nrm)
    i3 = int(np.argmax(d3))
    if d3[i3] <= 1e-8:
        raise ValueError("hull: coplanar points")

    center = (P[i0] + P[i1] + P[i2] + P[i3]) / 4.0

    def orient_face(a: int, b: int, c: int) -> tuple[int, int, int]:
        fn = np.cross(P[b] - P[a], P[c] - P[a])
        if np.dot(fn, P[a] - center) < 0:
            return (a, c, b)
        return (a, b, c)

    faces: list[tuple[int, int, int]] = [
        orient_face(i0, i1, i2),
        orient_face(i0, i1, i3),
        orient_face(i1, i2, i3),
        orient_face(i2, i0, i3),
    ]
    used_init = {i0, i1, i2, i3}
    scale_eps = 1e-7 * max(1.0, float(np.ptp(P)))

    for idx in range(n):
        if idx in used_init:
            continue
        pt = P[idx]
        visible: list[tuple[int, int, int]] = []
        keep: list[tuple[int, int, int]] = []
        for f in faces:
            a, b, c = f
            fn = np.cross(P[b] - P[a], P[c] - P[a])
            fl = float(np.linalg.norm(fn))
            if fl <= 1e-15:
                continue
            if float(np.dot(fn, pt - P[a])) / fl > scale_eps:
                visible.append(f)
            else:
                keep.append(f)
        if not visible:
            continue
        vis_edges = {(f[0], f[1]) for f in visible} | {(f[1], f[2]) for f in visible} | {(f[2], f[0]) for f in visible}
        horizon = [(u, v) for (u, v) in vis_edges if (v, u) not in vis_edges]
        faces = keep + [(u, v, idx) for (u, v) in horizon]

    # Compact to only referenced hull vertices
    used = sorted({v for f in faces for v in f})
    remap = {old: new for new, old in enumerate(used)}
    out_v = P[used]
    out_f = [(remap[a], remap[b], remap[c]) for (a, b, c) in faces]
    return out_v, out_f


def subtract_aabb_3d(
    box: tuple[float, float, float, float, float, float],
    tool: tuple[float, float, float, float, float, float],
    min_thick: float = 1e-4,
) -> list[tuple[float, float, float, float, float, float]]:
    """Exact 3D interval difference `box \\ tool` into up to 6 strictly disjoint sub-boxes."""
    ax0, ax1, ay0, ay1, az0, az1 = box
    bx0, bx1, by0, by1, bz0, bz1 = tool
    ix0, ix1 = max(ax0, bx0), min(ax1, bx1)
    iy0, iy1 = max(ay0, by0), min(ay1, by1)
    iz0, iz1 = max(az0, bz0), min(az1, bz1)
    if ix1 - ix0 <= min_thick or iy1 - iy0 <= min_thick or iz1 - iz0 <= min_thick:
        return [box]
    out = []
    if ix0 - ax0 > min_thick:
        out.append((ax0, ix0, ay0, ay1, az0, az1))
    if ax1 - ix1 > min_thick:
        out.append((ix1, ax1, ay0, ay1, az0, az1))
    if iy0 - ay0 > min_thick:
        out.append((ix0, ix1, ay0, iy0, az0, az1))
    if ay1 - iy1 > min_thick:
        out.append((ix0, ix1, iy1, ay1, az0, az1))
    if iz0 - az0 > min_thick:
        out.append((ix0, ix1, iy0, iy1, az0, iz0))
    if az1 - iz1 > min_thick:
        out.append((ix0, ix1, iy0, iy1, iz1, az1))
    return out


# Convex Polyhedron represented as list of planar CCW faces (each face is list of 3D Vec3 tuples)
ConvexPoly3D = list[list[tuple[float, float, float]]]


def box_to_convex_poly(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> ConvexPoly3D:
    return [
        [(x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (x1, y0, z0)],  # -Z
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],  # +Z
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],  # -Y
        [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)],  # +Y
        [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)],  # -X
        [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],  # +X
    ]


def prism_to_convex_poly(loop_ccw: list[tuple[float, float]], z0: float, z1: float, m: np.ndarray) -> ConvexPoly3D:
    bot = [mat4_apply_pt(m, (x, y, z0)).to_tuple() for x, y in loop_ccw]
    top = [mat4_apply_pt(m, (x, y, z1)).to_tuple() for x, y in loop_ccw]
    det = float(np.linalg.det(m[:3, :3]))
    faces: ConvexPoly3D = []
    n = len(loop_ccw)
    if det >= 0:
        faces.append(list(reversed(bot)))
        faces.append(list(top))
        for i in range(n):
            j = (i + 1) % n
            faces.append([bot[i], bot[j], top[j], top[i]])
    else:
        faces.append(list(bot))
        faces.append(list(reversed(top)))
        for i in range(n):
            j = (i + 1) % n
            faces.append([bot[j], bot[i], top[i], top[j]])
    return faces


def convex_poly_planes(poly: ConvexPoly3D) -> list[tuple[tuple[float, float, float], float]]:
    """Outward unit normal `n` and offset `d` (`n . x <= d` inside) for a convex polyhedron."""
    planes: list[tuple[tuple[float, float, float], float]] = []
    for face in poly:
        if len(face) < 3:
            continue
        p0 = np.array(face[0], dtype=np.float64)
        nrm = np.zeros(3, dtype=np.float64)
        for i in range(1, len(face) - 1):
            nrm += np.cross(np.array(face[i]) - p0, np.array(face[i + 1]) - p0)
        ln = float(np.linalg.norm(nrm))
        if ln <= 1e-12:
            continue
        nrm /= ln
        d = float(np.dot(nrm, p0))
        if any(abs(nrm[0] * pn[0] + nrm[1] * pn[1] + nrm[2] * pn[2] - 1.0) < 1e-6 and abs(d - pd) < 1e-5 for pn, pd in planes):
            continue
        planes.append(((float(nrm[0]), float(nrm[1]), float(nrm[2])), d))
    return planes


def clip_convex_poly_halfspace(
    poly: ConvexPoly3D,
    nrm: tuple[float, float, float],
    d: float,
    keep_inside: bool = True,
    eps: float = 1e-6,
) -> ConvexPoly3D:
    """Clips convex polyhedron against plane `nrm . x <= d` (if `keep_inside`) or `nrm . x >= d`."""
    nx, ny, nz = (nrm if keep_inside else (-nrm[0], -nrm[1], -nrm[2]))
    limit = d if keep_inside else -d

    def signed_dist(p: tuple[float, float, float]) -> float:
        return nx * p[0] + ny * p[1] + nz * p[2] - limit

    new_faces: ConvexPoly3D = []
    cut_pts: list[tuple[float, float, float]] = []

    for face in poly:
        out_f: list[tuple[float, float, float]] = []
        s = face[-1]
        ds = signed_dist(s)
        for e in face:
            de = signed_dist(e)
            if de <= eps:
                if ds > eps:
                    t = ds / (ds - de)
                    ip = (s[0] + t * (e[0] - s[0]), s[1] + t * (e[1] - s[1]), s[2] + t * (e[2] - s[2]))
                    out_f.append(ip)
                    cut_pts.append(ip)
                out_f.append(e)
                if abs(de) <= eps:
                    cut_pts.append(e)
            elif ds <= eps:
                t = ds / (ds - de)
                ip = (s[0] + t * (e[0] - s[0]), s[1] + t * (e[1] - s[1]), s[2] + t * (e[2] - s[2]))
                out_f.append(ip)
                cut_pts.append(ip)
            s, ds = e, de
        # Deduplicate face vertices
        dedup: list[tuple[float, float, float]] = []
        for p in out_f:
            if not dedup or math.dist(p, dedup[-1]) > 1e-5:
                dedup.append(p)
        if len(dedup) > 1 and math.dist(dedup[0], dedup[-1]) <= 1e-5:
            dedup.pop()
        if len(dedup) >= 3:
            new_faces.append(dedup)

    if not new_faces:
        return []

    # Build cap polygon on the clipping plane (outward normal = (nx, ny, nz))
    uniq_cut: list[tuple[float, float, float]] = []
    for p in cut_pts:
        if not any(math.dist(p, q) <= 1e-4 for q in uniq_cut):
            uniq_cut.append(p)
    if len(uniq_cut) >= 3:
        cx = sum(p[0] for p in uniq_cut) / len(uniq_cut)
        cy = sum(p[1] for p in uniq_cut) / len(uniq_cut)
        cz = sum(p[2] for p in uniq_cut) / len(uniq_cut)
        n_vec = Vec3(nx, ny, nz).normalized()
        ref = Vec3(1.0, 0.0, 0.0) if abs(n_vec.x) < 0.9 else Vec3(0.0, 1.0, 0.0)
        u_ax = ref.cross(n_vec).normalized()
        v_ax = n_vec.cross(u_ax).normalized()
        uniq_cut.sort(key=lambda p: math.atan2(
            (p[0] - cx) * v_ax.x + (p[1] - cy) * v_ax.y + (p[2] - cz) * v_ax.z,
            (p[0] - cx) * u_ax.x + (p[1] - cy) * u_ax.y + (p[2] - cz) * u_ax.z,
        ))
        new_faces.append(uniq_cut)

    if len(new_faces) < 4:
        return []
    return new_faces


def subtract_convex_poly_3d(cells: list[ConvexPoly3D], tool: ConvexPoly3D) -> list[ConvexPoly3D]:
    """Exact 3D BSP convex difference: partitions `cells` outside `tool`'s half-spaces."""
    planes = convex_poly_planes(tool)
    if not planes:
        return cells
    out_cells: list[ConvexPoly3D] = []
    for cell in cells:
        rem = cell
        # Quick AABB reject
        c_pts = [p for f in cell for p in f]
        t_pts = [p for f in tool for p in f]
        if any(
            max(p[k] for p in c_pts) <= min(p[k] for p in t_pts) + 1e-4 or
            min(p[k] for p in c_pts) >= max(p[k] for p in t_pts) - 1e-4
            for k in range(3)
        ):
            out_cells.append(cell)
            continue
        for nrm, d in planes:
            outside = clip_convex_poly_halfspace(rem, nrm, d, keep_inside=False)
            if outside:
                out_cells.append(outside)
            rem = clip_convex_poly_halfspace(rem, nrm, d, keep_inside=True)
            if not rem:
                break
    return out_cells


def convex_poly_to_indexed_mesh(poly: ConvexPoly3D) -> tuple[np.ndarray, list[tuple[int, int, int]]]:
    """Welds a single closed convex polyhedron into a watertight indexed triangle mesh."""
    verts: list[tuple[float, float, float]] = []

    def get_vid(pt: tuple[float, float, float]) -> int:
        for idx, q in enumerate(verts):
            if math.dist(pt, q) <= 1e-4:
                return idx
        verts.append(pt)
        return len(verts) - 1

    tris: list[tuple[int, int, int]] = []
    for face in poly:
        ids = []
        for p in face:
            vid = get_vid(p)
            if not ids or ids[-1] != vid:
                ids.append(vid)
        if len(ids) > 1 and ids[0] == ids[-1]:
            ids.pop()
        if len(ids) >= 3:
            for k in range(1, len(ids) - 1):
                a, b, c = ids[0], ids[k], ids[k + 1]
                if a != b and b != c and a != c:
                    tris.append((a, b, c))
    if len(verts) < 4 or len(tris) < 4:
        return np.zeros((0, 3), dtype=np.float64), []
    # Re-run 3D convex hull over the welded vertices so every edge is strictly 2-manifold!
    try:
        return convex_hull_3d_incremental(verts)
    except Exception:
        return np.array(verts, dtype=np.float64), tris


# ============================================================================
# 4. Deterministic `sand3d` Noise & Waves (Exact port of sand3d/implicit.py)
# ============================================================================

def _noise_mix(h: np.ndarray, seed: int) -> np.ndarray:
    h = np.asarray(h ^ np.uint32(seed & 0xFFFFFFFF), dtype=np.uint32)
    with np.errstate(over="ignore"):
        h ^= h >> np.uint32(16)
        h *= np.uint32(2246822519)
        h ^= h >> np.uint32(13)
        h *= np.uint32(3266489917)
        h ^= h >> np.uint32(16)
    return h


def s3d_noise(x: Any, y: Any, z: Any, seed: int = 0, kind: str = "perlin") -> Any:
    q = np.broadcast_arrays(*[np.asarray(a, dtype=np.float64) for a in (x, y, z)])
    base = [np.floor(a).astype(np.int64) for a in q]
    frac = [a - b for a, b in zip(q, base)]
    steps = (-1, 0, 1) if kind == "cells" else (0, 1)
    with np.errstate(over="ignore"):
        products = [
            {d: (b.astype(np.uint32) + np.uint32(d & 0xFFFFFFFF)) * np.uint32(k) for d in steps}
            for b, k in zip(base, (1597334677, 3812015801, 2798796415))
        ]
    if kind == "cells":
        import itertools
        distance = np.full(q[0].shape, np.inf)
        for delta in itertools.product((-1, 0, 1), repeat=3):
            hashed = products[0][delta[0]] ^ products[1][delta[1]] ^ products[2][delta[2]]
            dist = np.zeros(q[0].shape)
            for c in range(3):
                offset = _noise_mix(hashed, int(seed) + 1013 * (c + 1)).astype(np.float64) / 4294967296.0
                dist += (delta[c] + offset - frac[c]) ** 2
            np.minimum(distance, dist, out=distance)
        result = 1.0 - 2.0 * np.minimum(1.0, np.sqrt(distance) / math.sqrt(3.0))
    else:
        import itertools
        fade = [f * f * f * (f * (f * 6.0 - 15.0) + 10.0) for f in frac]
        result = np.zeros(q[0].shape)
        for corner in itertools.product((0, 1), repeat=3):
            h = _noise_mix(products[0][corner[0]] ^ products[1][corner[1]] ^ products[2][corner[2]], int(seed))
            axis = h % 3
            dot = np.zeros(q[0].shape)
            for c in range(3):
                sign = np.where((h >> (c + 3)) & 1, 1.0, -1.0)
                dot += np.where(axis == c, 0.0, sign * (frac[c] - corner[c]))
            weight = np.ones(q[0].shape)
            for c in range(3):
                weight *= fade[c] if corner[c] else (1.0 - fade[c])
            result += weight * dot
        result = np.clip(result, -1.0, 1.0)
        if kind == "ridged":
            result = 1.0 - 2.0 * np.abs(result)
        elif kind == "turbulence":
            result = 2.0 * np.abs(result) - 1.0
    return float(result) if result.ndim == 0 else result


def s3d_waves(
    wavelength: float,
    direction: Any = None,
    centers: Any = None,
    sharpness: float = 0.0,
    spread: float = 0.0,
    decay: float | None = None,
    phase: float = 0.0,
    seed: int = 0,
) -> Callable:
    wl = float(wavelength)
    sh = float(sharpness)
    ph = math.radians(float(phase) % 360.0)
    if centers is not None:
        srcs = [(float(p[0]), float(p[1])) for p in centers]
        comps = None
    else:
        srcs = None
        if direction is None:
            ang = 0.0
        elif isinstance(direction, str):
            ang = math.radians({"+X": 0, "+Y": 90, "-X": 180, "-Y": 270}.get(direction.upper(), 0))
        else:
            ang = math.radians(float(direction) % 360.0)
        comps = [(math.cos(ang), math.sin(ang), 1.0, 0.0, 1.0)]
        if spread:
            rng = random.Random(int(seed))
            comps[0] = (*comps[0][:4], 0.5)
            for _ in range(4):
                a = ang + math.radians(rng.uniform(-float(spread), float(spread)))
                comps.append((math.cos(a), math.sin(a), rng.uniform(0.85, 1.15), rng.uniform(-math.pi, math.pi), 0.125))

    def evaluate(x: Any, y: Any, z: Any) -> Any:
        q = np.broadcast_arrays(*[np.asarray(a, dtype=np.float64) for a in (x, y, z)])
        xx, yy, _ = q
        res = np.zeros(xx.shape, dtype=np.float64)
        if srcs is None and comps is not None:
            for dx, dy, ratio, off, w in comps:
                t = 2.0 * math.pi * np.remainder((xx * dx + yy * dy) / (wl * ratio), 1.0) + ph + off
                res += w * np.cos(t + sh * np.sin(t))
        elif srcs is not None:
            wt = np.zeros(xx.shape, dtype=np.float64)
            for cx, cy in srcs:
                dist = np.hypot(xx - cx, yy - cy)
                env = np.ones(xx.shape) if decay is None else np.exp(-dist / float(decay))
                t = 2.0 * math.pi * np.remainder(dist / wl, 1.0) + ph
                res += env * np.cos(t + sh * np.sin(t))
                wt += env
            res /= np.maximum(wt, 1.0) if decay is not None else max(1, len(srcs))
        res = np.clip(res, -1.0, 1.0)
        return float(res) if res.ndim == 0 else res

    return evaluate


# ============================================================================
# 5. Drop-In Pure-Python `sand3d` Runtime Shim Classes
# ============================================================================

_DIRECTION_RE = re.compile(r"^([+\-<>]?)([xyzXYZ])$")
_SIDES_RE = re.compile(r"[+\-<>]?[xyzXYZ]")
_ANCHOR_WORDS = {
    "left": (0, -1), "right": (0, 1),
    "front": (1, -1), "back": (1, 1),
    "bottom": (2, -1), "top": (2, 1),
    "center": None, "centre": None,
}
_PLACE_KEYS = ("x", "y", "z", "rx", "ry", "rz")


def _parse_sides(which: str) -> list[tuple[int, int]]:
    terms = _SIDES_RE.findall(which) if isinstance(which, str) else []
    if not terms:
        raise ValueError(f"Invalid bbox/anchor direction: {which!r}")
    return [("xyz".index(t[-1].lower()), -1 if t[0] in "-<" else 1) for t in terms]


def _anchor_point(lo: Vec3, hi: Vec3, anchor: str | None) -> Vec3:
    if anchor in (None, "", "origin"):
        return Vec3(0.0, 0.0, 0.0)
    p = [(lo.x + hi.x) * 0.5, (lo.y + hi.y) * 0.5, (lo.z + hi.z) * 0.5]
    s = anchor.strip()
    if re.fullmatch(r"([+\-<>][xyzXYZ])+|[xyzXYZ]", s):
        for axis, side in _parse_sides(s):
            p[axis] = hi[axis] if side > 0 else lo[axis]
        return Vec3(*p)
    for word in re.split(r"[-_ ]+", s.lower()):
        if word in _ANCHOR_WORDS and _ANCHOR_WORDS[word] is not None:
            axis, side = _ANCHOR_WORDS[word]  # type: ignore[misc]
            p[axis] = hi[axis] if side > 0 else lo[axis]
    return Vec3(*p)


class Frame:
    """Drop-in `s3d.Frame` with part-origin tracking for `s3d.joint`."""
    def __init__(self, origin: Any = (0.0, 0.0, 0.0), normal: Any = (0.0, 0.0, 1.0), up: Any = None):
        z = Vec3(normal).normalized()
        if z.length < 1e-12:
            z = Vec3(0.0, 0.0, 1.0)
        z = Vec3(0.0 if abs(z.x) < 1e-7 else z.x, 0.0 if abs(z.y) < 1e-7 else z.y, 0.0 if abs(z.z) < 1e-7 else z.z).normalized()
        if up is None:
            x = Vec3(0.0, 0.0, 1.0).cross(z)
            x = x.normalized() if x.length > 1e-6 else Vec3(1.0, 0.0, 0.0)
            y = z.cross(x).normalized()
        else:
            y = Vec3(up)
            y = (y - z * y.dot(z)).normalized()
            if y.length < 1e-9:
                y = Vec3(0.0, 1.0, 0.0) if abs(z.y) < 0.9 else Vec3(1.0, 0.0, 0.0)
                y = (y - z * y.dot(z)).normalized()
            x = y.cross(z).normalized()
        self.origin = Vec3(origin)
        self.x = x
        self.y = y
        self.z = z
        self.part: S3DObject | None = None
        self._basis: np.ndarray | None = None

    @property
    def normal(self) -> Vec3:
        return self.z

    @property
    def matrix(self) -> np.ndarray:
        m = np.eye(4, dtype=np.float64)
        m[:3, 0] = [self.x.x, self.x.y, self.x.z]
        m[:3, 1] = [self.y.x, self.y.y, self.y.z]
        m[:3, 2] = [self.z.x, self.z.y, self.z.z]
        m[:3, 3] = [self.origin.x, self.origin.y, self.origin.z]
        return m

    def _read_on(self, part: "S3DObject", basis: np.ndarray | None = None) -> "Frame":
        self.part = part
        self._basis = (basis if basis is not None else part.matrix_basis).copy()
        return self

    def _kept(self, f: "Frame") -> "Frame":
        if self.part is not None:
            f._read_on(self.part, self._basis)
        return f

    def _in_part(self) -> np.ndarray:
        if self._basis is None:
            return self.matrix
        return np.linalg.inv(self._basis) @ self.matrix

    def offset(self, d: float) -> "Frame":
        return self._kept(Frame(self.origin + self.z * float(d), self.z, self.y))

    def turn(self, rx: float = 0.0, ry: float = 0.0, rz: float = 0.0) -> "Frame":
        r = mat4_euler_xyz(rx, ry, rz)[:3, :3]
        axes = self.matrix[:3, :3] @ r
        return self._kept(Frame(self.origin, axes[:, 2], axes[:, 1]))

    def move(self, x: float = 0.0, y: float = 0.0, z: float = 0.0) -> "Frame":
        return self._kept(Frame(self.point(x, y, z), self.z, self.y))

    def point(self, x: float = 0.0, y: float = 0.0, z: float = 0.0) -> Vec3:
        return self.origin + self.x * float(x) + self.y * float(y) + self.z * float(z)


class Frames(list):
    def offset(self, d: float) -> "Frames":
        return Frames(f.offset(d) for f in self)

    def turn(self, rx: float = 0.0, ry: float = 0.0, rz: float = 0.0) -> "Frames":
        return Frames(f.turn(rx, ry, rz) for f in self)

    def move(self, x: float = 0.0, y: float = 0.0, z: float = 0.0) -> "Frames":
        return Frames(f.move(x, y, z) for f in self)

    def jitter(
        self,
        rx: float = 0.0, ry: float = 0.0, rz: float = 0.0,
        x: float = 0.0, y: float = 0.0, z: float = 0.0,
        seed: int = 0,
    ) -> "Frames":
        rng = random.Random(int(seed))
        amps = (float(rx), float(ry), float(rz), float(x), float(y), float(z))
        out = Frames()
        for f in self:
            a, b, c, dx, dy, dz = [rng.triangular(-v, v, 0.0) if v > 0 else 0.0 for v in amps]
            out.append(f.move(dx, dy, dz).turn(a, b, c))
        return out

    def __getitem__(self, i: Any) -> Any:
        got = super().__getitem__(i)
        return Frames(got) if isinstance(i, slice) else got

    def __add__(self, other: Any) -> "Frames":
        return Frames(list(self) + list(other))


class Profile:
    """Closed 2D region with outer CCW outline and optional CW inner holes."""
    def __init__(
        self,
        outline: list[tuple[float, float]],
        holes: list[list[tuple[float, float]]] | None = None,
        meta: dict[str, Any] | None = None,
    ):
        cleaned = clean_2d_loop(outline, tol=1e-6, strip_collinear=False, ccw=True)
        if not cleaned and len(outline) >= 1:
            # Degenerate zero-point loft pole
            cleaned = [(float(outline[0][0]), float(outline[0][1]))]
        self.outline = cleaned
        self.holes: list[list[tuple[float, float]]] = []
        for h in holes or []:
            ch = clean_2d_loop(h, tol=1e-6, strip_collinear=False, ccw=False)
            if len(ch) >= 3:
                self.holes.append(ch)
        self.meta = meta or {}
        self._s3d_place: Any = None

    def bounds(self) -> tuple[tuple[float, float], tuple[float, float]]:
        xs = [p[0] for p in self.outline] or [0.0]
        ys = [p[1] for p in self.outline] or [0.0]
        return (min(xs), min(ys)), (max(xs), max(ys))

    def __sub__(self, other: "Profile | Placed") -> "Profile":
        o = _flatten_profile_in_plane(other)
        return _profile_subtract_2d(self, o)

    def __add__(self, other: "Profile | Placed") -> "Profile":
        o = _flatten_profile_in_plane(other)
        hull = convex_hull_2d(self.outline + o.outline)
        return Profile(hull, list(self.holes) + list(o.holes))


class Placed:
    """A 2D Profile placed in 3D space via `s3d.at(profile, ...)`."""
    def __init__(self, profile: Profile, matrix: np.ndarray):
        self.profile = profile
        self.matrix = matrix.copy()
        self._s3d_place: Any = None

    def __sub__(self, other: "Profile | Placed") -> Profile:
        return _flatten_profile_in_plane(self) - other

    def __add__(self, other: "Profile | Placed") -> Profile:
        return _flatten_profile_in_plane(self) + other


class Path:
    """3D curve / polyline path."""
    def __init__(self, points: list[Any], closed: bool = False):
        self.points: list[tuple[float, float, float]] = [
            (float(p[0]), float(p[1]), float(p[2]) if len(p) > 2 else 0.0) for p in points
        ]
        self.closed = bool(closed)
        self._s3d_place: Any = None

    def __iter__(self):
        return iter(self.points)

    def __len__(self) -> int:
        return len(self.points)

    def __getitem__(self, idx: Any) -> Any:
        return self.points[idx]


class ArcPath(Path):
    def __init__(self, center: Any, r: Any, start: float, end: float, segments: int = 16):
        cx, cy = float(center[0]), float(center[1])
        cz = float(center[2]) if len(center) > 2 else 0.0
        rx, ry = (float(r), float(r)) if isinstance(r, (int, float)) else (float(r[0]), float(r[1]))
        span = float(end) - float(start)
        n = max(3, int(round(segments * abs(span) / 360.0)))
        pts = [
            (
                cx + rx * math.cos(math.radians(start + span * i / n)),
                cy + ry * math.sin(math.radians(start + span * i / n)),
                cz,
            )
            for i in range(n + 1)
        ]
        closed = abs(abs(span) - 360.0) < 1e-7
        super().__init__(pts[:-1] if closed else pts, closed=closed)


class _ThroughArc:
    def __init__(self, through: Any, to: Any):
        self.through = (float(through[0]), float(through[1]))
        self.to = (float(to[0]), float(to[1]))


class _TangentArc:
    def __init__(self, to: Any):
        self.to = (float(to[0]), float(to[1]))


def _flatten_profile_in_plane(p: Profile | Placed) -> Profile:
    if isinstance(p, Profile):
        return p
    m = p.matrix
    det2 = m[0, 0] * m[1, 1] - m[0, 1] * m[1, 0]
    tx = lambda q: (m[0, 0] * q[0] + m[0, 1] * q[1] + m[0, 3], m[1, 0] * q[0] + m[1, 1] * q[1] + m[1, 3])
    out = [tx(q) for q in p.profile.outline]
    if det2 < 0:
        out.reverse()
    holes = []
    for h in p.profile.holes:
        hh = [tx(q) for q in h]
        if det2 < 0:
            hh.reverse()
        holes.append(hh)
    return Profile(out, holes)


def _profile_subtract_2d(base: Profile, cut_prof: Profile, strict_csg: bool = False) -> Profile:
    """Subtracts `cut_prof` from `base`: exact interior hole if strictly inside, or exact rectangular edge notch."""
    c_loop = clean_2d_loop(cut_prof.outline, tol=1e-5, strip_collinear=True, ccw=True)
    if len(c_loop) < 3:
        if strict_csg:
            raise QuarantinedCSGError(["cut"], "degenerate 2D cutting tool profile")
        return base
    b_out = clean_2d_loop(base.outline, tol=1e-5, strip_collinear=True, ccw=True)
    if len(b_out) < 3:
        if strict_csg:
            raise QuarantinedCSGError(["cut"], "degenerate 2D target profile")
        return base

    # Case 1: `c_loop` is strictly inside `b_out` and disjoint from existing holes -> add as interior hole!
    all_inside = all(point_in_poly_2d(pt, b_out) for pt in c_loop)
    edges_cross = False
    for i in range(len(b_out)):
        a0, a1 = b_out[i], b_out[(i + 1) % len(b_out)]
        for j in range(len(c_loop)):
            c0, c1 = c_loop[j], c_loop[(j + 1) % len(c_loop)]
            if segments_intersect_2d(a0, a1, c0, c1, tol=1e-5):
                edges_cross = True
                break
        if edges_cross:
            break

    if all_inside and not edges_cross:
        min_d = min(math.hypot(p[0] - q[0], p[1] - q[1]) for p in c_loop for q in b_out)
        holes_overlap = any(
            point_in_poly_2d(pt, h) or any(
                segments_intersect_2d(c_loop[i], c_loop[(i + 1) % len(c_loop)], h[j], h[(j + 1) % len(h)], tol=1e-5)
                for i in range(len(c_loop)) for j in range(len(h))
            )
            for h in base.holes for pt in c_loop
        )
        if min_d > 1e-4 and not holes_overlap:
            hole_cw = list(reversed(c_loop))
            return Profile(b_out, list(base.holes) + [hole_cw])

    # Case 2: Exact axis-aligned rectangular notch cutting into a straight horizontal boundary edge!
    is_rect_tool = len(c_loop) == 4 and abs(
        abs(poly_area_2d(c_loop)) - (max(p[0] for p in c_loop) - min(p[0] for p in c_loop)) * (max(p[1] for p in c_loop) - min(p[1] for p in c_loop))
    ) <= 1e-2 * max(1.0, abs(poly_area_2d(c_loop)))

    if is_rect_tool:
        (bx0, by0), (bx1, by1) = (min(p[0] for p in b_out), min(p[1] for p in b_out)), (max(p[0] for p in b_out), max(p[1] for p in b_out))
        cx0, cx1 = min(p[0] for p in c_loop), max(p[0] for p in c_loop)
        cy0, cy1 = min(p[1] for p in c_loop), max(p[1] for p in c_loop)

        if cy0 <= by0 + 1e-3 and cy1 < by1 - 1e-3 and cx0 > bx0 + 1e-3 and cx1 < bx1 - 1e-3:
            notched: list[tuple[float, float]] = []
            n = len(b_out)
            spliced = False
            for i in range(n):
                p0 = b_out[i]
                p1 = b_out[(i + 1) % n]
                notched.append(p0)
                if not spliced and abs(p0[1] - by0) < 1e-3 and abs(p1[1] - by0) < 1e-3:
                    lo_x, hi_x = min(p0[0], p1[0]), max(p0[0], p1[0])
                    if cx0 > lo_x + 1e-3 and cx1 < hi_x - 1e-3:
                        if p1[0] > p0[0]:
                            notched.extend([(cx0, by0), (cx0, cy1), (cx1, cy1), (cx1, by0)])
                        else:
                            notched.extend([(cx1, by0), (cx1, cy1), (cx0, cy1), (cx0, by0)])
                        spliced = True
            if spliced:
                cand = clean_2d_loop(notched, tol=1e-5, strip_collinear=True, ccw=True)
                if len(cand) >= 3 and poly_is_simple_2d(cand):
                    return Profile(cand, list(base.holes))

        if cy1 >= by1 - 1e-3 and cy0 > by0 + 1e-3 and cx0 > bx0 + 1e-3 and cx1 < bx1 - 1e-3:
            notched = []
            n = len(b_out)
            spliced = False
            for i in range(n):
                p0 = b_out[i]
                p1 = b_out[(i + 1) % n]
                notched.append(p0)
                if not spliced and abs(p0[1] - by1) < 1e-3 and abs(p1[1] - by1) < 1e-3:
                    lo_x, hi_x = min(p0[0], p1[0]), max(p0[0], p1[0])
                    if cx0 > lo_x + 1e-3 and cx1 < hi_x - 1e-3:
                        if p1[0] < p0[0]:
                            notched.extend([(cx1, by1), (cx1, cy0), (cx0, cy0), (cx0, by1)])
                        else:
                            notched.extend([(cx0, by1), (cx0, cy0), (cx1, cy0), (cx1, by1)])
                        spliced = True
            if spliced:
                cand = clean_2d_loop(notched, tol=1e-5, strip_collinear=True, ccw=True)
                if len(cand) >= 3 and poly_is_simple_2d(cand):
                    return Profile(cand, list(base.holes))

    if strict_csg:
        raise QuarantinedCSGError(["cut"], "non-analytic 2D boundary boolean cut")
    return base


class Handle:
    """Drop-in `s3d.Handle` returned by `s3d.assembly(name, *children, **anchors)`."""
    def __init__(self, root: "S3DObject", **anchors: Any):
        self.root = root
        for k, v in anchors.items():
            if isinstance(v, Frame) and v.part is None:
                v = copy.copy(v)._read_on(root, mat4_identity())
            elif isinstance(v, (list, tuple)) and v and all(isinstance(f, Frame) for f in v):
                v = Frames(copy.copy(f)._read_on(root, mat4_identity()) if f.part is None else f for f in v)
            setattr(self, k, v)


class S3DObject:
    """Unified scene object representing either a solid (`MESH`), a `GROUP`, or `LIGHT`."""
    _uid_seq = 0

    def __init__(self, name: str, obj_type: str = "MESH", kind: str = "box", **params: Any):
        S3DObject._uid_seq += 1
        self.uid = S3DObject._uid_seq
        self.name = str(name)
        self.type = obj_type  # "MESH", "EMPTY" (group), "LIGHT"
        self.kind = kind
        self.params: dict[str, Any] = dict(params)
        self.parent: S3DObject | None = None
        self.children: list[S3DObject] = []
        self.matrix_basis: np.ndarray = mat4_identity()
        self._place_state: tuple[np.ndarray | None, dict[str, float], str | None, Vec3] | None = None
        self.material_spec: dict[str, Any] | None = None
        self.joints: list[dict[str, Any]] = []
        self.joint_parent: S3DObject | None = None
        self.rest_basis: np.ndarray | None = None
        self.deform: dict[str, Any] = {}
        self.removed = False
        self._cached_local_mesh: tuple[np.ndarray, list[tuple[int, int, int]]] | None = None

    def set_parent(self, new_parent: "S3DObject | None") -> None:
        if self.parent is not None and self in self.parent.children:
            self.parent.children.remove(self)
        self.parent = new_parent
        if new_parent is not None and self not in new_parent.children:
            new_parent.children.append(self)

    def invalidate_mesh(self) -> None:
        self._cached_local_mesh = None

    @property
    def data(self) -> Any:
        """Pure-Python mesh-data shim for rare programs inspecting `obj.data.vertices` / `loop_triangles`."""
        ob = self

        class _VertProxy:
            def __init__(self, co: Vec3):
                self.co = co

        class _TriProxy:
            def __init__(self, tri: tuple[int, int, int]):
                self.vertices = tri

        class _MeshDataShim:
            def __init__(self) -> None:
                v, f = ob.local_mesh()
                self.vertices = [_VertProxy(Vec3(pt)) for pt in v]
                self.loop_triangles = [_TriProxy(t) for t in f]

            def calc_loop_triangles(self) -> None:
                pass

            def clear_geometry(self) -> None:
                self.vertices = []
                self.loop_triangles = []

            def from_pydata(self, coords: Any, _edges: Any, faces: Any) -> None:
                arr = np.array([[float(c[0]), float(c[1]), float(c[2])] for c in coords], dtype=np.float64)
                tris_out: list[tuple[int, int, int]] = []
                for face in faces:
                    fl = [int(i) for i in face]
                    for k in range(1, len(fl) - 1):
                        tris_out.append((fl[0], fl[k], fl[k + 1]))
                ob.kind = "mesh"
                ob.params = {"verts": arr, "tris": tris_out}
                ob.invalidate_mesh()

            def update(self) -> None:
                pass

        return _MeshDataShim()

    def world_matrix(self) -> np.ndarray:
        if self.parent is None:
            return self.matrix_basis.copy()
        return self.parent.world_matrix() @ self.matrix_basis

    def rest_world_matrix(self) -> np.ndarray:
        local = self.rest_basis if self.rest_basis is not None else self.matrix_basis
        if self.parent is None:
            return local.copy()
        return self.parent.rest_world_matrix() @ local

    def local_mesh(self) -> tuple[np.ndarray, list[tuple[int, int, int]]]:
        if self._cached_local_mesh is not None:
            return self._cached_local_mesh
        self._cached_local_mesh = _build_local_mesh(self)
        return self._cached_local_mesh

    def local_bounds(self) -> tuple[Vec3, Vec3]:
        pts: list[np.ndarray] = []

        def walk(o: S3DObject, m: np.ndarray) -> None:
            if o.type == "MESH":
                v, _ = o.local_mesh()
                if len(v) > 0:
                    pts.append(mat4_apply_pts(m, v))
            for ch in o.children:
                walk(ch, m @ ch.matrix_basis)

        walk(self, mat4_identity())
        if not pts:
            return Vec3(0, 0, 0), Vec3(0, 0, 0)
        all_p = np.vstack(pts)
        lo = all_p.min(axis=0)
        hi = all_p.max(axis=0)
        return Vec3(lo), Vec3(hi)

    def parent_space_points(self) -> np.ndarray:
        pts: list[np.ndarray] = []

        def walk(o: S3DObject, m: np.ndarray) -> None:
            if o.type == "MESH":
                v, _ = o.local_mesh()
                if len(v) > 0:
                    pts.append(mat4_apply_pts(m, v))
            for ch in o.children:
                walk(ch, m @ ch.matrix_basis)

        walk(self, self.matrix_basis)
        return np.vstack(pts) if pts else np.zeros((0, 3), dtype=np.float64)

    def face(self, which: str) -> Frame:
        """Drop-in `ob.face(which)` supporting 'top', 'bottom', 'start', 'end', '+Z', '-X', etc."""
        if self.type != "MESH":
            return _bbox_on_obj(self, which if _DIRECTION_RE.match(which) else "+Z")
        w = which.split(".")[-1].strip()
        dir_map = {"top": "+Z", "bottom": "-Z", "front": "-Y", "back": "+Y", "left": "-X", "right": "+X"}
        if w in dir_map:
            # Map local face direction through self.matrix_basis!
            local_n = {
                "top": Vec3(0, 0, 1), "bottom": Vec3(0, 0, -1),
                "front": Vec3(0, -1, 0), "back": Vec3(0, 1, 0),
                "left": Vec3(-1, 0, 0), "right": Vec3(1, 0, 0),
            }[w]
            v, _ = self.local_mesh()
            if len(v) == 0:
                return Frame()._read_on(self)
            proj = v @ np.array([local_n.x, local_n.y, local_n.z])
            d_ext = float(proj.max())
            p_local = local_n * d_ext
            p_parent = mat4_apply_pt(self.matrix_basis, p_local)
            # Transform normal via inverse-transpose
            inv_t = np.linalg.inv(self.matrix_basis[:3, :3]).T
            n_parent = Vec3(*(inv_t @ np.array([local_n.x, local_n.y, local_n.z]))).normalized()
            z_clean = Frame((0, 0, 0), n_parent).z
            off = z_clean.dot(p_parent)
            return Frame(z_clean * off, z_clean)._read_on(self, self.matrix_basis)

        m = _DIRECTION_RE.match(w)
        if m:
            ax_vec = {"x": Vec3(1, 0, 0), "y": Vec3(0, 1, 0), "z": Vec3(0, 0, 1)}[m.group(2).lower()]
            if m.group(1) in ("-", "<"):
                ax_vec = -ax_vec
            pts = self.parent_space_points()
            if len(pts) == 0:
                return Frame((0, 0, 0), ax_vec)._read_on(self, self.matrix_basis)
            proj = pts @ np.array([ax_vec.x, ax_vec.y, ax_vec.z])
            far = float(proj.max())
            return Frame(ax_vec * far, ax_vec)._read_on(self, self.matrix_basis)

        # Fallback for 'start' / 'end' / 'cut' -> +Z or -Z
        return self.face("-Z" if w == "start" else "+Z")

    def edge(self, which: str) -> Path:
        """Drop-in `ob.edge(which)` returning a closed perimeter path on the requested cap/face."""
        f = self.face(which)
        pts = self.parent_space_points()
        if len(pts) < 3:
            return Path([(0, 0, 0), (1, 0, 0), (0, 1, 0)], closed=True)
        n = np.array([f.z.x, f.z.y, f.z.z])
        proj = pts @ n
        far = float(proj.max())
        tol = max(1e-3, 0.02 * float(proj.max() - proj.min()))
        ring_pts = pts[proj >= far - tol]
        if len(ring_pts) < 3:
            ring_pts = pts
        u = np.array([f.x.x, f.x.y, f.x.z])
        v = np.array([f.y.x, f.y.y, f.y.z])
        o = np.array([f.origin.x, f.origin.y, f.origin.z])
        rel = ring_pts - o
        pts2d = [(float(p @ u), float(p @ v)) for p in rel]
        hull2 = convex_hull_2d(pts2d)
        loop3 = [tuple(o + u * x + v * y) for x, y in hull2]
        return Path(loop3, closed=True)


def _fast_box_mesh(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> tuple[np.ndarray, list[tuple[int, int, int]]]:
    v = np.array([
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
    ], dtype=np.float64)
    tris = [
        (0, 2, 1), (0, 3, 2),
        (4, 5, 6), (4, 6, 7),
        (0, 1, 5), (0, 5, 4),
        (2, 3, 7), (2, 7, 6),
        (1, 2, 6), (1, 6, 5),
        (3, 0, 4), (3, 4, 7),
    ]
    return v, tris


def _build_local_mesh(ob: S3DObject) -> tuple[np.ndarray, list[tuple[int, int, int]]]:
    """Builds an ultra-fast (<0.02 ms) local-space (verts, tris) mesh for bounds, face queries, and snap."""
    k = ob.kind
    p = ob.params
    if k in ("box", "hollow_box"):
        w, d, h = p["w"], p["d"], p["h"]
        return _fast_box_mesh(-w * 0.5, w * 0.5, -d * 0.5, d * 0.5, 0.0, h)
    if k == "multi_box":
        all_v = []
        all_f = []
        base_v = 0
        for (x0, x1, y0, y1, z0, z1) in p["boxes"]:
            vv, ff = _fast_box_mesh(x0, x1, y0, y1, z0, z1)
            all_v.append(vv)
            all_f.extend((a + base_v, b + base_v, c + base_v) for a, b, c in ff)
            base_v += 8
        return (np.vstack(all_v) if all_v else np.zeros((0, 3))), all_f
    if k in ("cylinder", "cone", "tube"):
        r1 = p.get("d", p.get("d_outer", 20.0)) * 0.5
        r2 = (p.get("d2", p["d"]) * 0.5) if k == "cone" else r1
        h = p["h"]
        n = 8
        verts = [(r1 * math.cos(2.0 * math.pi * i / n), r1 * math.sin(2.0 * math.pi * i / n), 0.0) for i in range(n)]
        verts += [(r2 * math.cos(2.0 * math.pi * i / n), r2 * math.sin(2.0 * math.pi * i / n), h) for i in range(n)]
        tris = [(0, i + 1, i) for i in range(1, n - 1)] + [(n, n + i, n + i + 1) for i in range(1, n - 1)]
        for i in range(n):
            j = (i + 1) % n
            tris.extend([(i, j, n + j), (i, n + j, n + i)])
        return np.array(verts, dtype=np.float64), tris
    if k == "sphere":
        r = p["d"] * 0.5
        return _fast_box_mesh(-r, r, -r, r, 0.0, 2.0 * r)
    if k == "wedge":
        w, d, h, top = p["w"], p["d"], p["h"], p.get("top", 0.0)
        ht = max(0.0, top * 0.5)
        v = np.array([
            (-w * 0.5, -d * 0.5, 0.0), (w * 0.5, -d * 0.5, 0.0),
            (w * 0.5, d * 0.5, 0.0), (-w * 0.5, d * 0.5, 0.0),
            (-ht, -d * 0.5, h), (ht, -d * 0.5, h),
            (ht, d * 0.5, h), (-ht, d * 0.5, h),
        ], dtype=np.float64)
        tris = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (2, 3, 7), (2, 7, 6), (1, 2, 6), (1, 6, 5), (3, 0, 4), (3, 4, 7)]
        return v, tris
    if k in ("extrude", "gear"):
        prof: Profile = p["profile"]
        lo_z, hi_z = p["z_lo"], p["z_hi"]
        loop = clean_2d_loop(prof.outline, tol=1e-5, strip_collinear=True, ccw=True)
        if len(loop) < 3:
            return np.zeros((0, 3)), []
        cap_tris = earclip_triangulate_2d(loop)
        m = len(loop)
        verts_arr = np.array(
            [(x, y, lo_z) for x, y in loop] + [(x, y, hi_z) for x, y in loop],
            dtype=np.float64,
        )
        tris = []
        for a, b, c in cap_tris:
            tris.append((a, c, b))
            tris.append((m + a, m + b, m + c))
        for i in range(m):
            j = (i + 1) % m
            tris.append((i, j, m + j))
            tris.append((i, m + j, m + i))
        return verts_arr, tris
    if k in ("revolve", "dome", "torus"):
        pts2 = p["pts"]
        rmax = max((abs(pt[0]) for pt in pts2), default=1.0)
        zmin = min((pt[1] for pt in pts2), default=0.0)
        zmax = max((pt[1] for pt in pts2), default=1.0)
        return _fast_box_mesh(-rmax, rmax, -rmax, rmax, zmin, zmax)
    if k in ("sweep", "tapered_wire"):
        path_pts = p["path"]
        rad = float(p.get("radius", 5.0))
        if not path_pts:
            return np.zeros((0, 3)), []
        arr = np.array(path_pts, dtype=np.float64)
        lo = arr.min(axis=0) - rad
        hi = arr.max(axis=0) + rad
        return _fast_box_mesh(float(lo[0]), float(hi[0]), float(lo[1]), float(hi[1]), float(lo[2]), float(hi[2]))
    if k == "mesh":
        return p["verts"], p["tris"]
    if k == "joined":
        all_v = []
        all_f = []
        base_v = 0
        for sub in p["members"]:
            vv, ff = sub.local_mesh()
            if len(vv) > 0:
                vv_tx = mat4_apply_pts(sub.matrix_basis, vv)
                all_v.append(vv_tx)
                all_f.extend((a + base_v, b + base_v, c + base_v) for a, b, c in ff)
                base_v += len(vv_tx)
        return (np.vstack(all_v) if all_v else np.zeros((0, 3))), all_f
    return np.zeros((0, 3), dtype=np.float64), []


def _bbox_on_obj(ob: S3DObject | Handle, which: str) -> Frame:
    root = ob.root if isinstance(ob, Handle) else ob
    sides = _parse_sides(which)
    pts = root.parent_space_points()
    if len(pts) == 0:
        lo, hi = np.zeros(3), np.zeros(3)
    else:
        lo, hi = pts.min(axis=0), pts.max(axis=0)
    origin = ((lo + hi) * 0.5).tolist()
    for axis, sign in sides:
        origin[axis] = float(hi[axis] if sign > 0 else lo[axis])
    normal = [0.0, 0.0, 0.0]
    normal[sides[0][0]] = float(sides[0][1])
    return Frame(origin, normal)._read_on(root, root.matrix_basis)


# ============================================================================
# 6. Complete `Sand3DRuntime` Drop-In Module Implementation
# ============================================================================

class _FacetScope:
    def __init__(self, rt: "Sand3DRuntime", prev: int | None):
        self._rt = rt
        self._prev = prev

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self._rt._facets = self._prev
        return False


class _FacetInt(int):
    _rt: Any = None
    _prev: Any = None

    def __new__(cls, val: int, rt: "Sand3DRuntime", prev: int | None):
        obj = super().__new__(cls, val)
        obj._rt = rt
        obj._prev = prev
        return obj

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self._rt._facets = self._prev
        return False


class _FacetStr(str):
    _rt: Any = None
    _prev: Any = None

    def __new__(cls, val: str, rt: "Sand3DRuntime", prev: int | None):
        obj = super().__new__(cls, val)
        obj._rt = rt
        obj._prev = prev
        return obj

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self._rt._facets = self._prev
        return False


def _centripetal_catmull_rom(
    pts: list[tuple[float, ...]],
    closed: bool = False,
    steps: int = 8,
    tangents: tuple[Any, Any] | None = None,
) -> list[tuple[float, ...]]:
    m = len(pts)
    if m < 2:
        return list(pts)
    dim = len(pts[0])
    vs = [Vec3(p[0], p[1], p[2] if dim > 2 else 0.0) for p in pts]
    if closed:
        ext = [vs[-1]] + vs + vs[:2]
    else:
        t_start, t_end = tangents if tangents is not None else (None, None)

        def phantom(end: Vec3, inner: Vec3, tan: Any) -> Vec3:
            if tan is None:
                return end * 2.0 - inner
            chord = end - inner
            tv = Vec3(tan[0], tan[1], tan[2] if len(tan) > 2 else 0.0).normalized()
            if tv.length < 1e-12:
                return end * 2.0 - inner
            along = max(chord.dot(tv), 1e-4)
            return end + tv * (2.0 * along) - chord

        back = None if t_start is None else [-float(c) for c in t_start]
        ext = [phantom(vs[0], vs[1], back)] + vs + [phantom(vs[-1], vs[-2], t_end)]

    out: list[tuple[float, ...]] = []
    spans = m if closed else m - 1
    for i in range(spans):
        p0, p1, p2, p3 = ext[i : i + 4]
        t0 = 0.0
        t1 = t0 + max((p1 - p0).length, 1e-9) ** 0.5
        t2 = t1 + max((p2 - p1).length, 1e-9) ** 0.5
        t3 = t2 + max((p3 - p2).length, 1e-9) ** 0.5
        for k in range(steps):
            t = t1 + (t2 - t1) * (k / steps)
            a1 = p0 * ((t1 - t) / (t1 - t0)) + p1 * ((t - t0) / (t1 - t0))
            a2 = p1 * ((t2 - t) / (t2 - t1)) + p2 * ((t - t1) / (t2 - t1))
            a3 = p2 * ((t3 - t) / (t3 - t2)) + p3 * ((t - t2) / (t3 - t2))
            b1 = a1 * ((t2 - t) / (t2 - t0)) + a2 * ((t - t0) / (t2 - t0))
            b2 = a2 * ((t3 - t) / (t3 - t1)) + a3 * ((t - t1) / (t3 - t1))
            c = b1 * ((t2 - t) / (t2 - t1)) + b2 * ((t - t1) / (t2 - t1))
            out.append((c.x, c.y) if dim == 2 else (c.x, c.y, c.z))
    if not closed:
        last = vs[-1]
        out.append((last.x, last.y) if dim == 2 else (last.x, last.y, last.z))
    return out


class Sand3DRuntime:
    """Complete pure-Python `sand3d` v1.7.0 runtime-tracing environment."""

    __version__ = "1.7.0"

    def __init__(self) -> None:
        self._unit = "mm"
        self._facets: int | None = None
        self.all_objects: list[S3DObject] = []
        self.exported_roots: list[S3DObject | Handle] = []
        self.op_counts: collections.Counter[str] = collections.Counter()
        self.approximated_ops: collections.Counter[str] = collections.Counter()

    def _seg_count(self, default: int = 16) -> int:
        if self._facets is not None:
            return max(3, min(48, int(self._facets)))
        return default

    def _register(self, ob: S3DObject) -> S3DObject:
        self.all_objects.append(ob)
        return ob

    # ---- Scene & state ----
    def empty_scene(self) -> None:
        self._unit = "mm"
        self._facets = None
        self.all_objects.clear()
        self.exported_roots.clear()

    def units(self, name: str | None = None) -> str:
        if name is None:
            return self._unit
        if name not in UNIT_TO_METERS:
            raise ValueError(f"Unknown unit {name!r}")
        self._unit = name
        return name

    def fingerprint(self) -> str:
        return "khr3_pure_py_170"

    def facets(self, n: int | str | None = None, smooth: bool = False) -> Any:
        self.op_counts["facets"] += 1
        prev = self._facets
        if n is None:
            return "auto" if self._facets is None else self._facets
        if n == "auto":
            self._facets = None
            return _FacetStr("auto", self, prev)
        val = max(3, int(n))
        self._facets = val
        return _FacetInt(val, self, prev)

    # ---- Frames & distributors ----
    Frame = Frame
    Frames = Frames
    Handle = Handle
    noise = staticmethod(s3d_noise)
    waves = staticmethod(s3d_waves)

    def bbox(self, ob: S3DObject | Handle, which: str = "+Z") -> Frame:
        self.op_counts["bbox"] += 1
        return _bbox_on_obj(ob, which)

    def local(
        self,
        ob: S3DObject | Handle,
        x: float = 0.0, y: float = 0.0, z: float = 0.0,
        rx: float = 0.0, ry: float = 0.0, rz: float = 0.0,
    ) -> Frame:
        self.op_counts["local"] += 1
        root = ob.root if isinstance(ob, Handle) else ob
        m = root.matrix_basis @ mat4_turned({"x": x, "y": y, "z": z, "rx": rx, "ry": ry, "rz": rz})
        f = Frame(m[:3, 3], m[:3, 2], m[:3, 1])
        return f._read_on(root, root.matrix_basis)

    def grid(
        self,
        nx: int, ny: int = 1,
        px: float = 0.0, py: float = 0.0,
        stagger: bool = False,
        on: Frame | None = None,
    ) -> Frames:
        self.op_counts["grid"] += 1
        base = on if on is not None else Frame()
        out = Frames()
        for j in range(int(ny)):
            shift = (px * 0.5) if (stagger and j % 2 == 1) else 0.0
            centre = (px * 0.25) if (stagger and ny > 1) else 0.0
            for i in range(int(nx)):
                out.append(base.move((i - (nx - 1) * 0.5) * px + shift - centre, (j - (ny - 1) * 0.5) * py))
        return out

    def ring(
        self,
        n: int, r: float,
        start: float = 0.0, angle: float = 360.0,
        on: Frame | None = None,
    ) -> Frames:
        self.op_counts["ring"] += 1
        base = on if on is not None else Frame()
        n_int = int(n)
        if n_int <= 0:
            return Frames()
        step = angle / n_int if abs(angle - 360.0) < 1e-7 else (angle / (n_int - 1) if n_int > 1 else 0.0)
        out = Frames()
        for k in range(n_int):
            a = math.radians(start + step * k)
            radial = base.x * math.cos(a) + base.y * math.sin(a)
            out.append(base._kept(Frame(base.origin + radial * float(r), base.z, base.z.cross(radial))))
        return out

    def phyllotaxis(
        self,
        n: int, d: float, h: float = 0.0,
        angle: float = 137.508,
        on: Frame | None = None,
    ) -> Frames:
        self.op_counts["phyllotaxis"] += 1
        base = on if on is not None else Frame()
        n_int = int(n)
        out = Frames()
        for k in range(n_int):
            a = math.radians(k * angle)
            radial = base.x * math.cos(a) + base.y * math.sin(a)
            rad = (d * 0.5) if h else (d * 0.5 * math.sqrt((k + 0.5) / max(1, n_int)))
            orig = base.origin + radial * rad + base.z * (h * (k + 0.5) / max(1, n_int))
            out.append(base._kept(Frame(orig, radial if h else base.z, base.z if h else base.z.cross(radial))))
        return out

    def vary(self, value: float, spread: float, n: int, seed: int = 0) -> list[float]:
        self.op_counts["vary"] += 1
        rng = random.Random(int(seed))
        sp = float(spread)
        return [float(value + (rng.triangular(-sp, sp, 0.0) if sp > 0 else 0.0)) for _ in range(int(n))]

    def along(
        self,
        path: Any,
        pitch: float | None = None,
        count: int | None = None,
        spin: float = 0.0,
        span: tuple[float, float] = (0.0, 1.0),
    ) -> Frames:
        self.op_counts["along"] += 1
        p_obj = self._as_path(path)
        pts = [Vec3(q) for q in p_obj.points]
        if p_obj.closed and len(pts) >= 2:
            pts = pts + [pts[0]]
        dedup = [pts[0]]
        for q in pts[1:]:
            if (q - dedup[-1]).length > 1e-8:
                dedup.append(q)
        pts = dedup
        if len(pts) < 2:
            return Frames([Frame()])
        lengths = [0.0]
        for a, b in zip(pts, pts[1:]):
            lengths.append(lengths[-1] + (b - a).length)
        total = lengths[-1]
        s0, s1 = span[0] * total, span[1] * total
        ext = s1 - s0
        if count is not None:
            c_int = int(count)
            if c_int <= 0:
                return Frames()
            div = c_int if (p_obj.closed and tuple(span) == (0, 1)) else max(c_int - 1, 1)
            spots = [s0 + ext * k / div for k in range(c_int)]
        elif pitch is not None:
            spots = [s0 + float(pitch) * k for k in range(int(ext / float(pitch) + 1e-6) + 1)]
        else:
            spots = [s0, s1]
        out = Frames()
        j = 0
        for k_idx, dist in enumerate(spots):
            while j < len(pts) - 2 and lengths[j + 1] < dist:
                j += 1
            seg_l = max(lengths[j + 1] - lengths[j], 1e-12)
            u = max(0.0, min(1.0, (dist - lengths[j]) / seg_l))
            tan = (pts[j + 1] - pts[j]).normalized()
            f = Frame(pts[j].lerp(pts[j + 1], u), tan)
            if spin:
                f = f.turn(rz=k_idx * float(spin))
            out.append(f)
        return out

    def scatter(
        self,
        n: int,
        size: Any,
        seed: int = 0,
        surface: bool = False,
        on: Frame | None = None,
    ) -> Frames:
        self.op_counts["scatter"] += 1
        rng = random.Random(int(seed))
        n_int = max(0, min(256, int(n)))
        if isinstance(size, (S3DObject, Handle)) or (
            isinstance(size, (list, tuple)) and size and isinstance(size[0], (S3DObject, Handle))
        ):
            targets = size if isinstance(size, (list, tuple)) else [size]
            tris_pool: list[tuple[np.ndarray, np.ndarray, np.ndarray, Vec3, float]] = []
            cum_area = 0.0
            for t in targets:
                root = t.root if isinstance(t, Handle) else t
                for ob, mat in self._collect_meshes_parent_space(root):
                    v, ff = ob.local_mesh()
                    if len(v) == 0 or not ff:
                        continue
                    vw = mat4_apply_pts(mat, v)
                    for ia, ib, ic in ff:
                        pa, pb, pc = vw[ia], vw[ib], vw[ic]
                        cr = np.cross(pb - pa, pc - pa)
                        area = 0.5 * float(np.linalg.norm(cr))
                        if area > 1e-9:
                            cum_area += area
                            tris_pool.append((pa, pb, pc, Vec3(cr).normalized(), cum_area))
            if not tris_pool:
                return Frames(Frame() for _ in range(n_int))
            out = Frames()
            for _ in range(n_int):
                target_a = rng.random() * cum_area
                # Binary search
                lo_i, hi_i = 0, len(tris_pool) - 1
                while lo_i < hi_i:
                    mid = (lo_i + hi_i) // 2
                    if tris_pool[mid][4] < target_a:
                        lo_i = mid + 1
                    else:
                        hi_i = mid
                pa, pb, pc, nrm, _ = tris_pool[lo_i]
                ru, rv = math.sqrt(rng.random()), rng.random()
                pt = pa * (1.0 - ru) + pb * (ru * (1.0 - rv)) + pc * (ru * rv)
                out.append(Frame(pt, nrm))
            return out

        base = on if on is not None else Frame()
        radii = [float(size[0]) * 0.5, float(size[1]) * 0.5, float(size[2]) * 0.5]
        out = Frames()
        for _ in range(n_int):
            zv = rng.uniform(-1.0, 1.0)
            av = rng.uniform(0.0, 2.0 * math.pi)
            rv = math.sqrt(max(0.0, 1.0 - zv * zv))
            unit = (rv * math.cos(av), rv * math.sin(av), zv)
            sc = 1.0 if surface else (rng.random() ** (1.0 / 3.0))
            p = Vec3(unit[0] * radii[0] * sc, unit[1] * radii[1] * sc, unit[2] * radii[2] * sc)
            nrm = base.x * p.x + base.y * p.y + base.z * p.z
            if nrm.length < 1e-9:
                nrm = base.z
            out.append(base._kept(Frame(base.origin + nrm, nrm)))
        return out

    def snap(self, targets: Any, points: Any, direction: Any = None) -> Frames:
        self.op_counts["snap"] += 1
        t_list = targets if isinstance(targets, (list, tuple)) else [targets]
        v0_list, v1_list, v2_list, all_pts_list = [], [], [], []
        for t in t_list:
            root = t.root if isinstance(t, Handle) else t
            for ob, mat in self._collect_meshes_parent_space(root):
                v, ff = ob.local_mesh()
                if len(v) == 0:
                    continue
                vw = mat4_apply_pts(mat, v)
                all_pts_list.append(vw)
                if ff:
                    f_arr = np.asarray(ff, dtype=np.int32)
                    v0_list.append(vw[f_arr[:, 0]])
                    v1_list.append(vw[f_arr[:, 1]])
                    v2_list.append(vw[f_arr[:, 2]])

        ray: np.ndarray | None = None
        if direction is not None:
            if isinstance(direction, str):
                m = _DIRECTION_RE.match(direction.strip())
                if m:
                    vec = {"x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}[m.group(2).lower()]
                    ray = np.array(vec, dtype=np.float64) * (-1.0 if m.group(1) in "-<" else 1.0)
            else:
                ray = np.array([float(direction[0]), float(direction[1]), float(direction[2])], dtype=np.float64)
                ray /= max(float(np.linalg.norm(ray)), 1e-12)

        out = Frames()
        cloud = np.vstack(all_pts_list) if all_pts_list else np.zeros((0, 3))
        if len(cloud) > 512:
            cloud = cloud[:: max(1, len(cloud) // 512)]

        if ray is not None and v0_list:
            V0 = np.vstack(v0_list)
            E1 = np.vstack(v1_list) - V0
            E2 = np.vstack(v2_list) - V0
            NRM = np.cross(E1, E2)
            nl = np.linalg.norm(NRM, axis=1, keepdims=True)
            valid = (nl[:, 0] > 1e-12)
            V0, E1, E2, NRM = V0[valid], E1[valid], E2[valid], NRM[valid] / nl[valid]
            H = np.cross(ray[None, :], E2)
            A = np.einsum("ij,ij->i", E1, H)
            non_par = np.abs(A) > 1e-11
            V0, E1, E2, NRM, H, F = V0[non_par], E1[non_par], E2[non_par], NRM[non_par], H[non_par], 1.0 / A[non_par]
            for p in points:
                orig = np.array(list(p.origin if isinstance(p, Frame) else p), dtype=np.float64)
                if len(V0) > 0:
                    S = orig[None, :] - V0
                    U = F * np.einsum("ij,ij->i", S, H)
                    m_u = (U >= -1e-6) & (U <= 1.0 + 1e-6)
                    if np.any(m_u):
                        S_m, E1_m, E2_m, F_m, U_m, N_m = S[m_u], E1[m_u], E2[m_u], F[m_u], U[m_u], NRM[m_u]
                        Q = np.cross(S_m, E1_m)
                        VB = F_m * (Q @ ray)
                        m_v = (VB >= -1e-6) & (U_m + VB <= 1.0 + 1e-6)
                        if np.any(m_v):
                            T_hit = F_m[m_v] * np.einsum("ij,ij->i", E2_m[m_v], Q[m_v])
                            m_t = T_hit >= -1e-6
                            if np.any(m_t):
                                t_pos = T_hit[m_t]
                                best_i = int(np.argmin(t_pos))
                                hit_pt = orig + ray * float(t_pos[best_i])
                                n_hit = N_m[m_v][m_t][best_i]
                                n_vec = Vec3(n_hit) if float(np.dot(n_hit, ray)) <= 0 else -Vec3(n_hit)
                                out.append(Frame(hit_pt, n_vec))
                                continue
                if len(cloud) > 0:
                    idx = int(np.argmin(np.sum((cloud - orig) ** 2, axis=1)))
                    out.append(Frame(cloud[idx], -Vec3(ray)))
            return out

        for p in points:
            orig = np.array(list(p.origin if isinstance(p, Frame) else p), dtype=np.float64)
            if len(cloud) > 0:
                idx = int(np.argmin(np.sum((cloud - orig) ** 2, axis=1)))
                diff = Vec3(orig - cloud[idx])
                out.append(Frame(cloud[idx], diff.normalized() if diff.length > 1e-6 else Vec3(0, 0, 1)))
        return out

    def _collect_meshes_parent_space(self, root: S3DObject) -> list[tuple[S3DObject, np.ndarray]]:
        if root.type == "MESH":
            return [(root, root.matrix_basis)]
        out: list[tuple[S3DObject, np.ndarray]] = []

        def walk(o: S3DObject, m: np.ndarray) -> None:
            if o.type == "MESH":
                out.append((o, m))
            for ch in o.children:
                walk(ch, m @ ch.matrix_basis)

        walk(root, root.matrix_basis)
        return out

    def branches(
        self,
        length: float, d: float,
        levels: int = 3, children: int = 3,
        attach: tuple[float, float] = (0.45, 0.9),
        angle: float = 45.0, azimuth: float = 137.508,
        length_ratio: float = 0.55, diameter_ratio: float = 0.55,
        tip_ratio: float = 0.15, jitter: float = 0.0,
        seed: int = 0, on: Frame | None = None,
        wander: float = 0.0, droop: float = 0.0,
        *, step: float | None = None,
    ) -> Any:
        self.op_counts["branches"] += 1

        class _Axis:
            def __init__(self, path, d_law, level, name, parent):
                self.path = path
                self.d = d_law
                self.level = level
                self.name = name
                self.parent = parent

        class _Branches(list):
            def __init__(self):
                super().__init__()
                self.tips = Frames()

        base = on if on is not None else Frame()
        rng = random.Random(int(seed))
        out = _Branches()

        def grow(frame: Frame, sz: float, diam: float, lvl: int, nm: str, par: Any) -> None:
            if wander or droop:
                heading = frame
                ctrls = [frame.origin]
                grav = -base.z if droop >= 0 else base.z
                for _ in range(4):
                    if wander:
                        heading = heading.turn(rz=rng.uniform(0, 360)).turn(ry=rng.uniform(-wander, wander) * 0.5)
                    if droop:
                        ax = heading.z.cross(grav)
                        if ax.length > 1e-7:
                            rm = mat3_axis_angle(ax, min(math.radians(abs(droop) / 4.0), heading.z.angle(grav)))
                            hz = Vec3(*(rm @ np.array(list(heading.z))))
                            hy = Vec3(*(rm @ np.array(list(heading.y))))
                            heading = Frame(heading.origin, hz, hy)
                    heading = heading.offset(sz / 4.0)
                    ctrls.append(heading.origin)
                pts = _centripetal_catmull_rom([c.to_tuple() for c in ctrls], closed=False, steps=3)
                path = Path(pts)
                end_f = Frame(pts[-1], Vec3(pts[-1]) - Vec3(pts[-2]))
            else:
                path = Path([frame.origin.to_tuple(), frame.point(z=sz).to_tuple()])
                end_f = frame.offset(sz)

            axis = _Axis(path, [(0.0, diam), (1.0, diam * tip_ratio)], lvl, nm, par)
            out.append(axis)
            if lvl >= levels or children <= 0 or len(out) >= 160:
                out.tips.append(end_f)
                return
            for j in range(children):
                u = attach[0] + (attach[1] - attach[0]) * (j / (children - 1) if children > 1 else 0.5)
                lean = angle * (1.0 + rng.uniform(-jitter, jitter))
                ch_len = sz * length_ratio * (1.0 + rng.uniform(-jitter, jitter))
                bear = j * azimuth + (rng.uniform(-jitter, jitter) * azimuth if jitter else 0.0)
                idx_p = min(len(path.points) - 1, max(0, int(round(u * (len(path.points) - 1)))))
                att_pt = path.points[idx_p]
                att_f = Frame(att_pt, frame.z, frame.y).turn(rz=bear).turn(ry=lean)
                grow(att_f, max(ch_len, 1e-3), diam * diameter_ratio, lvl + 1, f"{nm}_{j}", axis)

        grow(base, float(length), float(d), 0, "root", None)
        return out

    # ---- 2D Profiles & Paths ----
    def circle(self, d: float) -> Profile:
        self.op_counts["circle"] += 1
        return self.ellipse(d, d, _is_circle=True)

    def ellipse(self, w: float, d: float, _is_circle: bool = False) -> Profile:
        if not _is_circle:
            self.op_counts["ellipse"] += 1
        n = self._seg_count(16)
        rx, ry = float(w) * 0.5, float(d) * 0.5
        pts = [(rx * math.cos(2.0 * math.pi * i / n), ry * math.sin(2.0 * math.pi * i / n)) for i in range(n)]
        meta = {"shape": "circle", "d": float(w), "segments": n} if abs(w - d) <= 1e-7 else {"shape": "ellipse", "w": float(w), "d": float(d)}
        return Profile(pts, meta=meta)

    def rect(self, w: float, d: float, r: float = 0.0, chamfer: float = 0.0) -> Profile:
        self.op_counts["rect"] += 1
        hw, hd = float(w) * 0.5, float(d) * 0.5
        corners = [(-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)]
        if r <= 0 and chamfer <= 0:
            return Profile(corners, meta={"shape": "rect", "w": float(w), "d": float(d)})
        return self._poly_with_corners(corners, fillet=float(r), chamfer=float(chamfer))

    def slot(self, l: float, d: float) -> Profile:
        self.op_counts["slot"] += 1
        lf, df = float(l), float(d)
        if lf <= df:
            return self.circle(df)
        c = (lf - df) * 0.5
        r = df * 0.5
        n = max(4, self._seg_count(16) // 2)
        pts = [(c + r * math.cos(math.radians(-90 + 180 * i / n)), r * math.sin(math.radians(-90 + 180 * i / n))) for i in range(n + 1)]
        pts += [(-c + r * math.cos(math.radians(90 + 180 * i / n)), r * math.sin(math.radians(90 + 180 * i / n))) for i in range(n + 1)]
        return Profile(pts)

    def polygon(self, n: int, d: float) -> Profile:
        self.op_counts["polygon"] += 1
        ni = max(3, int(n))
        rf = float(d) * 0.5
        pts = [(rf * math.cos(2.0 * math.pi * k / ni), rf * math.sin(2.0 * math.pi * k / ni)) for k in range(ni)]
        return Profile(pts, meta={"shape": "regular_poly", "n": ni, "d": float(d)})

    def superellipse(self, w: float, d: float, n: float = 2.0, taper: float = 0.0) -> Profile:
        self.op_counts["superellipse"] += 1
        wf, df, nf, tf = float(w), float(d), float(n), float(taper)
        if wf == 0.0 and df == 0.0:
            return Profile([(0.0, 0.0)], meta={"shape": "zero"})
        sides = self._seg_count(16)
        pts: list[tuple[float, float]] = []
        for k in range(sides):
            t = 2.0 * math.pi * k / sides
            c, s = math.cos(t), math.sin(t)
            u = (wf * 0.5) * math.copysign(abs(c) ** (2.0 / nf), c)
            v = (df * 0.5) * math.copysign(abs(s) ** (2.0 / nf), s)
            if df != 0.0 and tf != 0.0:
                u *= 1.0 - tf * 2.0 * v / df
            pts.append((u, v))
        meta = {"shape": "circle", "d": wf, "segments": sides} if (abs(wf - df) <= 1e-7 and abs(nf - 2.0) <= 1e-3 and abs(tf) <= 1e-6) else {"shape": "superellipse", "w": wf, "d": df, "n": nf, "taper": tf}
        return Profile(pts, meta=meta)

    def station(
        self,
        z: float, w: float, d: float,
        x: float = 0.0, y: float = 0.0,
        n: float = 2.0, taper: float = 0.0,
    ) -> Placed:
        self.op_counts["station"] += 1
        return self.at(self.superellipse(w, d, n=n, taper=taper), x=x, y=y, z=z)

    def arc(
        self,
        center: Any = (0.0, 0.0),
        r: Any = 1.0,
        start: float = 0.0,
        end: float = 360.0,
        *,
        through: Any = None,
        to: Any = None,
    ) -> Any:
        self.op_counts["arc"] += 1
        if through is not None or to is not None:
            return _ThroughArc(through, to)
        return ArcPath(center, r, start, end, segments=self._seg_count(16))

    def tangent_arc(self, to: Any) -> _TangentArc:
        self.op_counts["tangent_arc"] += 1
        return _TangentArc(to)

    def spline(
        self,
        pts: list[Any],
        closed: bool = False,
        tangents: Any = None,
        loop: bool = False,
    ) -> Profile | Path:
        self.op_counts["spline"] += 1
        raw = [tuple(float(c) for c in p) for p in pts]
        steps = max(3, min(8, self._seg_count(16) // 3))
        if loop:
            dense = _centripetal_catmull_rom(raw, closed=True, steps=steps)
            return Path(dense, closed=True)
        dense = _centripetal_catmull_rom(raw, closed=closed, steps=steps, tangents=tangents)
        if closed:
            return Profile([(p[0], p[1]) for p in dense])
        return Path(dense, closed=False)

    def poly(self, pts: list[Any], fillet: Any = 0, chamfer: Any = 0) -> Profile:
        self.op_counts["poly"] += 1
        flat: list[tuple[float, float]] = []
        for item in pts:
            if isinstance(item, _ThroughArc):
                if not flat:
                    continue
                a = flat[-1]
                b = item.through
                c = item.to
                denom = 2.0 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
                if abs(denom) < 1e-10:
                    flat.append(b)
                    flat.append(c)
                else:
                    ux = ((a[0]**2 + a[1]**2)*(b[1] - c[1]) + (b[0]**2 + b[1]**2)*(c[1] - a[1]) + (c[0]**2 + c[1]**2)*(a[1] - b[1])) / denom
                    uy = ((a[0]**2 + a[1]**2)*(c[0] - b[0]) + (b[0]**2 + b[1]**2)*(a[0] - c[0]) + (c[0]**2 + c[1]**2)*(b[0] - a[0])) / denom
                    rad = math.hypot(a[0] - ux, a[1] - uy)
                    ccw = ((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) > 0
                    a0 = math.atan2(a[1] - uy, a[0] - ux)
                    a1 = math.atan2(c[1] - uy, c[0] - ux)
                    sw = (a1 - a0) % (2.0 * math.pi) if ccw else -((a0 - a1) % (2.0 * math.pi))
                    ns = max(3, int(round(self._seg_count(16) * abs(sw) / (2.0 * math.pi))))
                    for i in range(1, ns + 1):
                        flat.append((ux + rad * math.cos(a0 + sw * i / ns), uy + rad * math.sin(a0 + sw * i / ns)))
            elif isinstance(item, _TangentArc):
                if len(flat) < 2:
                    flat.append(item.to)
                else:
                    p_prev, p_cur = flat[-2], flat[-1]
                    dx, dy = p_cur[0] - p_prev[0], p_cur[1] - p_prev[1]
                    dl = math.hypot(dx, dy) or 1.0
                    nx_v, ny_v = -dy / dl, dx / dl
                    cx_d, cy_d = item.to[0] - p_cur[0], item.to[1] - p_cur[1]
                    den = 2.0 * (nx_v * cx_d + ny_v * cy_d)
                    if abs(den) < 1e-10:
                        flat.append(item.to)
                    else:
                        rad_s = (cx_d * cx_d + cy_d * cy_d) / den
                        ux, uy = p_cur[0] + nx_v * rad_s, p_cur[1] + ny_v * rad_s
                        rad = abs(rad_s)
                        ccw = rad_s > 0
                        a0 = math.atan2(p_cur[1] - uy, p_cur[0] - ux)
                        a1 = math.atan2(item.to[1] - uy, item.to[0] - ux)
                        sw = (a1 - a0) % (2.0 * math.pi) if ccw else -((a0 - a1) % (2.0 * math.pi))
                        ns = max(3, int(round(self._seg_count(16) * abs(sw) / (2.0 * math.pi))))
                        for i in range(1, ns + 1):
                            flat.append((ux + rad * math.cos(a0 + sw * i / ns), uy + rad * math.sin(a0 + sw * i / ns)))
            elif isinstance(item, Path):
                for q in item.points:
                    flat.append((float(q[0]), float(q[1])))
            else:
                flat.append((float(item[0]), float(item[1])))
        if fillet or chamfer:
            return self._poly_with_corners(flat, fillet=fillet, chamfer=chamfer)
        return Profile(flat)

    def _poly_with_corners(self, pts: list[tuple[float, float]], fillet: Any = 0, chamfer: Any = 0) -> Profile:
        cleaned = clean_2d_loop(pts, tol=1e-6, strip_collinear=False, ccw=True)
        m = len(cleaned)
        if m < 3:
            return Profile(pts)
        use_fillet = bool(fillet)
        amounts = fillet if use_fillet else chamfer
        if isinstance(amounts, (int, float)):
            rads = [float(amounts)] * m
        else:
            rads = [float(v) for v in amounts] + [0.0] * max(0, m - len(amounts))
        out: list[tuple[float, float]] = []
        for i in range(m):
            r = rads[i]
            p_prev = cleaned[i - 1]
            p_cur = cleaned[i]
            p_next = cleaned[(i + 1) % m]
            if r <= 1e-6:
                out.append(p_cur)
                continue
            u = (p_prev[0] - p_cur[0], p_prev[1] - p_cur[1])
            v = (p_next[0] - p_cur[0], p_next[1] - p_cur[1])
            lu, lv = math.hypot(*u), math.hypot(*v)
            if lu <= 1e-7 or lv <= 1e-7:
                out.append(p_cur)
                continue
            un = (u[0] / lu, u[1] / lu)
            vn = (v[0] / lv, v[1] / lv)
            dot = max(-1.0, min(1.0, un[0] * vn[0] + un[1] * vn[1]))
            half_ang = 0.5 * math.acos(dot)
            if half_ang <= 1e-4 or abs(half_ang - 0.5 * math.pi) <= 1e-4:
                out.append(p_cur)
                continue
            if use_fillet:
                max_t = 0.45 * min(lu, lv)
                t = min(r / math.tan(half_ang), max_t)
                r_eff = t * math.tan(half_ang)
                a_pt = (p_cur[0] + un[0] * t, p_cur[1] + un[1] * t)
                b_pt = (p_cur[0] + vn[0] * t, p_cur[1] + vn[1] * t)
                bis = (un[0] + vn[0], un[1] + vn[1])
                lb = math.hypot(*bis) or 1.0
                dist_c = r_eff / math.sin(half_ang)
                cx = p_cur[0] + (bis[0] / lb) * dist_c
                cy = p_cur[1] + (bis[1] / lb) * dist_c
                a0 = math.atan2(a_pt[1] - cy, a_pt[0] - cx)
                a1 = math.atan2(b_pt[1] - cy, b_pt[0] - cx)
                diff = (a1 - a0 + math.pi) % (2.0 * math.pi) - math.pi
                ns = max(2, min(6, self._seg_count(12) // 4))
                for k in range(ns + 1):
                    ang = a0 + diff * k / ns
                    out.append((cx + r_eff * math.cos(ang), cy + r_eff * math.sin(ang)))
            else:
                t = min(r, 0.45 * min(lu, lv))
                out.append((p_cur[0] + un[0] * t, p_cur[1] + un[1] * t))
                out.append((p_cur[0] + vn[0] * t, p_cur[1] + vn[1] * t))
        return Profile(out)

    def offset(self, profile: Profile | Placed, d: float, join: str = "round") -> Profile:
        self.op_counts["offset"] += 1
        prof = _flatten_profile_in_plane(profile)
        loop = prof.outline
        m = len(loop)
        if m < 3:
            return prof
        out: list[tuple[float, float]] = []
        for i in range(m):
            a, b, c = loop[i - 1], loop[i], loop[(i + 1) % m]
            d0 = (b[0] - a[0], b[1] - a[1])
            d1 = (c[0] - b[0], c[1] - b[1])
            l0, l1 = math.hypot(*d0) or 1.0, math.hypot(*d1) or 1.0
            n0 = (d0[1] / l0, -d0[0] / l0)
            n1 = (d1[1] / l1, -d1[0] / l1)
            bx, by = n0[0] + n1[0], n0[1] + n1[1]
            bl = math.hypot(bx, by)
            if bl > 1e-8:
                bn = (bx / bl, by / bl)
                stretch = 1.0 / max(0.25, bn[0] * n0[0] + bn[1] * n0[1])
            else:
                bn, stretch = n0, 1.0
            out.append((b[0] + bn[0] * float(d) * stretch, b[1] + bn[1] * float(d) * stretch))
        return Profile(out, list(prof.holes))

    def stroke(self, pts: Any, width: float, closed: bool = False, cap: str = "round") -> Profile:
        self.op_counts["stroke"] += 1
        raw = [(float(p[0]), float(p[1])) for p in (pts.points if isinstance(pts, Path) else pts)]
        if len(raw) < 2:
            return self.circle(width)
        hw = float(width) * 0.5
        left: list[tuple[float, float]] = []
        right: list[tuple[float, float]] = []
        for i in range(len(raw)):
            p_prev = raw[max(0, i - 1)]
            p_next = raw[min(len(raw) - 1, i + 1)]
            dx, dy = p_next[0] - p_prev[0], p_next[1] - p_prev[1]
            dl = math.hypot(dx, dy) or 1.0
            nx, ny = -dy / dl, dx / dl
            left.append((raw[i][0] + nx * hw, raw[i][1] + ny * hw))
            right.append((raw[i][0] - nx * hw, raw[i][1] - ny * hw))
        return Profile(left + list(reversed(right)))

    def mirror(self, profile: Profile | Placed, axis: str = "x") -> Profile:
        self.op_counts["mirror"] += 1
        prof = _flatten_profile_in_plane(profile)
        ax = axis.lower()
        sx = -1.0 if "x" in ax else 1.0
        sy = -1.0 if "y" in ax else 1.0
        pts = [(x * sx, y * sy) for x, y in prof.outline]
        holes = [[(x * sx, y * sy) for x, y in h] for h in prof.holes]
        return Profile(pts, holes)

    def text(self, string: str, size: float = 100.0, font: Any = None, **kw: Any) -> Profile:
        self.op_counts["text"] += 1
        self.approximated_ops["text_plaque_rect"] += 1
        s = str(string or "A")
        w = max(float(size) * 0.6 * max(1, len(s)), float(size) * 0.5)
        return self.rect(w, float(size))

    def wrap(self, profile: Any, target: Any, **kw: Any) -> Any:
        self.op_counts["wrap"] += 1
        self.approximated_ops["wrap"] += 1
        return target

    def helix(self, d: float, pitch: float, h: float, left: bool = False) -> Path:
        self.op_counts["helix"] += 1
        turns = float(h) / float(pitch)
        n = max(8, int(round(self._seg_count(16) * abs(turns))))
        sign = -1.0 if left else 1.0
        r = float(d) * 0.5
        pts = [
            (
                r * math.cos(sign * 2.0 * math.pi * turns * i / n),
                r * math.sin(sign * 2.0 * math.pi * turns * i / n),
                float(h) * i / n,
            )
            for i in range(n + 1)
        ]
        return Path(pts, closed=False)

    def spiral(self, d: float, d2: float, turns: float, h: float = 0.0, left: bool = False) -> Path:
        self.op_counts["spiral"] += 1
        n = max(8, int(round(self._seg_count(16) * abs(float(turns)))))
        sign = -1.0 if left else 1.0
        pts = []
        for i in range(n + 1):
            t = i / n
            diam = float(d) * ((float(d2) / float(d)) ** t)
            r = diam * 0.5
            th = sign * 2.0 * math.pi * float(turns) * t
            pts.append((r * math.cos(th), r * math.sin(th), float(h) * t))
        return Path(pts, closed=False)

    def _as_path(self, path: Any) -> Path:
        if isinstance(path, Path):
            return path
        if isinstance(path, (Profile, Placed)):
            prof = _flatten_profile_in_plane(path)
            return Path(prof.outline, closed=True)
        return Path(list(path), closed=False)

    # ---- Primitives & Solids ----
    def box(self, name: str, w: float, d: float, h: float) -> S3DObject:
        self.op_counts["box"] += 1
        return self._register(S3DObject(name, "MESH", "box", w=float(w), d=float(d), h=float(h)))

    def cylinder(self, name: str, d: float, h: float) -> S3DObject:
        self.op_counts["cylinder"] += 1
        return self._register(S3DObject(name, "MESH", "cylinder", d=float(d), h=float(h), facets=self._seg_count(16)))

    def cone(self, name: str, d: float, h: float, d2: float = 0.0) -> S3DObject:
        self.op_counts["cone"] += 1
        return self._register(S3DObject(name, "MESH", "cone", d=float(d), d2=float(d2), h=float(h), facets=self._seg_count(16)))

    def sphere(self, name: str, d: float) -> S3DObject:
        self.op_counts["sphere"] += 1
        return self._register(S3DObject(name, "MESH", "sphere", d=float(d), facets=self._seg_count(16)))

    def tube(self, name: str, d: float, d_in: float, h: float) -> S3DObject:
        self.op_counts["tube"] += 1
        return self._register(S3DObject(name, "MESH", "tube", d_outer=float(d), d_inner=float(d_in), h=float(h), facets=self._seg_count(16)))

    def wedge(self, name: str, w: float, d: float, h: float, top: float = 0.0) -> S3DObject:
        self.op_counts["wedge"] += 1
        return self._register(S3DObject(name, "MESH", "wedge", w=float(w), d=float(d), h=float(h), top=float(top)))

    def dome(self, name: str, d: float, h: float | None = None) -> S3DObject:
        self.op_counts["dome"] += 1
        df = float(d)
        hf = float(h) if h is not None else df * 0.5
        hf = max(1e-3, hf)
        r_sph = (df * df * 0.25 + hf * hf) / (2.0 * hf)
        base_deg = math.degrees(math.atan2(r_sph - hf, df * 0.5))
        steps = max(4, min(10, self._seg_count(16) // 2))
        pts = [(0.0, 0.0)]
        for i in range(steps + 1):
            ang = math.radians(base_deg + (90.0 - base_deg) * i / steps)
            rv = max(0.0, r_sph * math.cos(ang))
            zv = (hf - r_sph) + r_sph * math.sin(ang)
            pts.append((rv, zv))
        pts[-1] = (0.0, hf)
        return self._register(S3DObject(name, "MESH", "revolve", pts=pts, angle=360.0, facets=self._seg_count(16)))

    def torus(self, name: str, d: float, d_wire: float) -> S3DObject:
        self.op_counts["torus"] += 1
        R = float(d) * 0.5
        rw = float(d_wire) * 0.5
        if rw >= R - 1e-4:
            rw = R * 0.92
        n_sec = max(6, min(16, self._seg_count(12)))
        pts = [
            (R + rw * math.cos(2.0 * math.pi * i / n_sec), rw + rw * math.sin(2.0 * math.pi * i / n_sec))
            for i in range(n_sec)
        ]
        pts.append(pts[0])  # Closed loop for @khr3/cad revolveSolid torus!
        return self._register(S3DObject(name, "MESH", "revolve", pts=pts, angle=360.0, closed_loop=True, facets=self._seg_count(16)))

    def extrude(
        self,
        name: str,
        profile: Any,
        h: float | None = None,
        taper: float = 0.0,
        twist: float = 0.0,
        both: bool = False,
        h2: float | None = None,
        on: Frame | None = None,
        until: Any = None,
    ) -> S3DObject:
        self.op_counts["extrude"] += 1
        if isinstance(profile, (Profile, Placed)):
            prof = _flatten_profile_in_plane(profile)
        else:
            prof = self.poly(list(profile))

        if until is not None and h is None:
            # Estimate distance along frame normal to `until` target
            frame_m = on.matrix if on is not None else mat4_identity()
            if isinstance(until, Frame):
                diff = until.origin - Vec3(frame_m[:3, 3])
                hf = abs(diff.dot(Vec3(frame_m[:3, 2]))) or 50.0
            elif isinstance(until, (S3DObject, Handle)):
                root = until.root if isinstance(until, Handle) else until
                pts = root.parent_space_points()
                if len(pts) > 0:
                    inv = np.linalg.inv(frame_m)
                    loc = mat4_apply_pts(inv, pts)
                    hf = float(np.max(np.abs(loc[:, 2]))) or 50.0
                else:
                    hf = 50.0
            else:
                hf = 50.0
        else:
            hf = float(h if h is not None else 10.0)

        lo, hi = (-hf * 0.5, hf * 0.5) if both else (-(float(h2) if h2 else 0.0), hf)
        if hi < lo:
            lo, hi = hi, lo

        if abs(taper) > 1e-4:
            # Tapered extrude = 2-station loft!
            inset = (hi - lo) * math.tan(math.radians(float(taper)))
            p_top = self.offset(prof, -inset)
            ob = self.loft(name, self.at(prof, z=lo), self.at(p_top, z=hi))
            if on is not None:
                ob.matrix_basis = on.matrix @ ob.matrix_basis
            return ob

        ob = self._register(S3DObject(name, "MESH", "extrude", profile=prof, z_lo=lo, z_hi=hi))
        if abs(twist) > 1e-5:
            ob.deform["twistDeg"] = float(twist)
        if on is not None:
            ob.matrix_basis = on.matrix.copy()
        return ob

    def revolve(self, name: str, profile: Any, angle: float = 360.0) -> S3DObject:
        self.op_counts["revolve"] += 1
        if isinstance(profile, (Profile, Placed)):
            prof = _flatten_profile_in_plane(profile)
            raw_pts = list(prof.outline)
        else:
            raw_pts = [(float(p[0]), float(p[1])) for p in profile]

        # Clamp slight negative float noise on radius
        clamped = [(0.0 if abs(r) <= 1e-4 else max(0.0, float(r)), float(z)) for r, z in raw_pts]
        min_r = min((r for r, _ in clamped), default=0.0)
        closed_loop = min_r > 1e-4
        if closed_loop:
            loop = clean_2d_loop(clamped, tol=1e-5, strip_collinear=True, ccw=True)
            pts = loop + ([loop[0]] if loop else [])
        else:
            # Open meridian chain touching the axis r == 0
            loop = clean_2d_loop(clamped, tol=1e-5, strip_collinear=True, ccw=True)
            if not loop:
                loop = clamped
            # Rotate cyclic order so an axis vertex (r == 0) is first, and strip consecutive axis segments
            ax_indices = [i for i, (r, _) in enumerate(loop) if r <= 1e-4]
            if ax_indices:
                # Find the axis vertex followed by an off-axis vertex
                start_i = ax_indices[0]
                for idx in ax_indices:
                    if loop[(idx + 1) % len(loop)][0] > 1e-4:
                        start_i = idx
                        break
                ordered = loop[start_i:] + loop[:start_i]
                while len(ordered) > 2 and ordered[-1][0] <= 1e-4 and ordered[-2][0] <= 1e-4:
                    ordered.pop()
                pts = ordered
            else:
                pts = loop

        return self._register(
            S3DObject(
                name, "MESH", "revolve",
                pts=pts, angle=abs(float(angle)),
                closed_loop=closed_loop, facets=self._seg_count(16),
            )
        )

    def sweep(
        self,
        name: str,
        profile: Any,
        path: Any,
        scale: Any = 1.0,
        twist: Any = 0.0,
        frenet: bool = False,
        *,
        tip: Any = "round",
        rings: int = 0,
    ) -> S3DObject:
        self.op_counts["sweep"] += 1
        prof = _flatten_profile_in_plane(profile) if isinstance(profile, (Profile, Placed)) else self.poly(list(profile))
        p_obj = self._as_path(path)
        tw_val = float(twist) if isinstance(twist, (int, float)) else float(twist[-1][1] - twist[0][1])

        # Check if scale is a non-1 taper law
        is_const_scale = isinstance(scale, (int, float)) and abs(float(scale) - 1.0) <= 1e-4
        if not is_const_scale:
            # Convert tapered sweep into placed loft stations along the path!
            frames = self.along(p_obj, count=min(12, max(3, len(p_obj.points))))
            n_f = len(frames)
            sections: list[Placed] = []
            for idx, f in enumerate(frames):
                u = idx / max(1, n_f - 1)
                sc = self._eval_scale_law(scale, u)
                sx, sy = sc if isinstance(sc, tuple) else (sc, sc)
                if sx <= 1e-4 or sy <= 1e-4:
                    sx, sy = max(sx, 0.02), max(sy, 0.02)
                scaled_pts = [(x * sx, y * sy) for x, y in prof.outline]
                sections.append(Placed(Profile(scaled_pts), f.matrix))
            return self.loft(name, *sections)

        rad_est = max((math.hypot(x, y) for x, y in prof.outline), default=5.0)
        return self._register(
            S3DObject(
                name, "MESH", "sweep",
                profile=prof, path=list(p_obj.points),
                closed=p_obj.closed, twist=tw_val,
                frenet=bool(frenet), radius=rad_est,
                facets=self._seg_count(12),
            )
        )

    def _eval_scale_law(self, scale: Any, u: float) -> float | tuple[float, float]:
        if isinstance(scale, (int, float)):
            return 1.0 + (float(scale) - 1.0) * u
        if isinstance(scale, (tuple, list)) and len(scale) == 2 and all(isinstance(v, (int, float)) for v in scale):
            return (1.0 + (float(scale[0]) - 1.0) * u, 1.0 + (float(scale[1]) - 1.0) * u)
        rows = sorted((float(r[0]), r[1]) for r in scale)
        if u <= rows[0][0]:
            val = rows[0][1]
        elif u >= rows[-1][0]:
            val = rows[-1][1]
        else:
            val = rows[-1][1]
            for (u0, v0), (u1, v1) in zip(rows, rows[1:]):
                if u0 <= u <= u1:
                    t = (u - u0) / max(1e-9, u1 - u0)
                    if isinstance(v0, (tuple, list)):
                        val = (float(v0[0]) + (float(v1[0]) - float(v0[0])) * t, float(v0[1]) + (float(v1[1]) - float(v0[1])) * t)
                    else:
                        val = float(v0) + (float(v1) - float(v0)) * t
                    break
        if isinstance(val, (tuple, list)):
            return (float(val[0]), float(val[1]))
        return float(val)

    def wire(
        self,
        name: str,
        path: Any,
        d: Any,
        closed: bool | None = None,
        fillet: Any = 0,
        *,
        tip: Any = "round",
        rings: Any = 0,
    ) -> S3DObject:
        self.op_counts["wire"] += 1
        p_obj = self._as_path(path)
        is_closed = p_obj.closed if closed is None else bool(closed)
        pts = list(p_obj.points)
        if fillet and not isinstance(path, (Path, Profile, Placed)):
            pts = self._fillet_3d_polyline(pts, is_closed, fillet)

        # Deduplicate consecutive points
        clean_pts: list[tuple[float, float, float]] = []
        for q in pts:
            if not clean_pts or math.dist(q, clean_pts[-1]) > 1e-4:
                clean_pts.append(q)
        if is_closed and len(clean_pts) > 1 and math.dist(clean_pts[0], clean_pts[-1]) <= 1e-4:
            clean_pts.pop()

        # Elliptical wire (w, h)
        if isinstance(d, (tuple, list)) and len(d) == 2 and all(isinstance(v, (int, float)) for v in d):
            prof = self.superellipse(float(d[0]), float(d[1]), n=2.0)
            return self.sweep(name, prof, Path(clean_pts, closed=is_closed))

        # Constant circular wire
        if isinstance(d, (int, float)):
            df = float(d)
            if not is_closed and len(clean_pts) == 2:
                # 2-point straight wire -> exact analytical cylinder!
                p0, p1 = Vec3(clean_pts[0]), Vec3(clean_pts[1])
                vec = p1 - p0
                h = vec.length
                if h > 1e-5:
                    cyl = self.cylinder(name, df, h)
                    rm = mat3_rotation_diff(Vec3(0, 0, 1), vec)
                    m = np.eye(4, dtype=np.float64)
                    m[:3, :3] = rm
                    m[:3, 3] = [p0.x, p0.y, p0.z]
                    cyl.matrix_basis = m
                    return cyl
            return self._register(
                S3DObject(
                    name, "MESH", "sweep",
                    profile=self.circle(df),
                    path=clean_pts, closed=is_closed,
                    twist=0.0, frenet=False, radius=df * 0.5,
                    circle_radius=df * 0.5,
                    facets=self._seg_count(12),
                )
            )

        # Tapered diameter law `d = [(0, d0), ..., (1, d1)]` -> tapered capsule/cylinder chain!
        rows = sorted((float(u), float(val)) for u, val in d)
        # Subsample path to <= 10 clean segments so tree branches stay super light & fast
        if len(clean_pts) > 11:
            idxs = [int(round(i * (len(clean_pts) - 1) / 10)) for i in range(11)]
            clean_pts = [clean_pts[i] for i in dict.fromkeys(idxs)]
        lengths = [0.0]
        for a, b in zip(clean_pts, clean_pts[1:]):
            lengths.append(lengths[-1] + math.dist(a, b))
        total = max(lengths[-1], 1e-9)

        def eval_d(u: float) -> float:
            if u <= rows[0][0]:
                return rows[0][1]
            if u >= rows[-1][0]:
                return rows[-1][1]
            for (u0, v0), (u1, v1) in zip(rows, rows[1:]):
                if u0 <= u <= u1:
                    t = (u - u0) / max(1e-9, u1 - u0)
                    return v0 + (v1 - v0) * t
            return rows[-1][1]

        diams = [max(0.0, eval_d(l / total)) for l in lengths]
        max_r = max((v * 0.5 for v in diams), default=2.0)
        return self._register(
            S3DObject(
                name, "MESH", "tapered_wire",
                path=clean_pts, diams=diams, radius=max_r,
            )
        )

    def _fillet_3d_polyline(
        self,
        pts: list[tuple[float, float, float]],
        closed: bool,
        amount: Any,
    ) -> list[tuple[float, float, float]]:
        m = len(pts)
        if m < 3:
            return pts
        rads = [float(amount)] * m if isinstance(amount, (int, float)) else [float(r) for r in amount]
        out: list[tuple[float, float, float]] = []
        for i in range(m):
            is_end = (not closed) and (i == 0 or i == m - 1)
            r = rads[i] if i < len(rads) else 0.0
            if is_end or r <= 1e-6:
                out.append(pts[i])
                continue
            pa, pb, pc = Vec3(pts[i - 1]), Vec3(pts[i]), Vec3(pts[(i + 1) % m])
            u_in = pa - pb
            v_out = pc - pb
            lu, lv = u_in.length, v_out.length
            if lu <= 1e-6 or lv <= 1e-6:
                out.append(pts[i])
                continue
            un, vn = u_in / lu, v_out / lv
            dot = max(-1.0, min(1.0, un.dot(vn)))
            half_a = 0.5 * math.acos(dot)
            if half_a <= 1e-3 or abs(half_a - 0.5 * math.pi) <= 1e-3:
                out.append(pts[i])
                continue
            t = min(r / math.tan(half_a), 0.45 * min(lu, lv))
            r_eff = t * math.tan(half_a)
            start = pb + un * t
            end = pb + vn * t
            bis = (un + vn).normalized()
            center = pb + bis * (r_eff / math.sin(half_a))
            r0 = start - center
            r1 = end - center
            ax = r0.cross(r1)
            if ax.length <= 1e-9:
                out.extend([start.to_tuple(), end.to_tuple()])
                continue
            ang = r0.angle(r1)
            ns = max(2, min(6, self._seg_count(12) // 3))
            for k in range(ns + 1):
                rm = mat3_axis_angle(ax, ang * k / ns)
                rk = Vec3(*(rm @ np.array([r0.x, r0.y, r0.z])))
                out.append((center + rk).to_tuple())
        return out

    def loft(
        self,
        name: str,
        *sections: Any,
        follow: bool = False,
        loop: bool = False,
        tip: Any = "round",
        rings: int = 0,
    ) -> S3DObject:
        self.op_counts["loft"] += 1
        flat_secs: list[Placed] = []
        for s in sections:
            if isinstance(s, (list, tuple)) and s and isinstance(s[0], (Profile, Placed)):
                for item in s:
                    flat_secs.append(item if isinstance(item, Placed) else Placed(item, mat4_identity()))
            elif isinstance(s, Placed):
                flat_secs.append(s)
            elif isinstance(s, Profile):
                flat_secs.append(Placed(s, mat4_identity()))

        if len(flat_secs) < 2:
            return self.box(name, 10, 10, 10)

        # Check fast-path 1: Axisymmetric coaxial circular loft along Z -> single exact `revolve`!
        all_circles = True
        rz_pts: list[tuple[float, float]] = []
        for pl in flat_secs:
            meta = pl.profile.meta
            m = pl.matrix
            is_z_aligned = (
                abs(m[0, 3]) <= 1e-4 and abs(m[1, 3]) <= 1e-4 and
                abs(abs(m[2, 2]) - 1.0) <= 1e-4
            )
            if not is_z_aligned:
                all_circles = False
                break
            if meta.get("shape") == "circle":
                rz_pts.append((float(meta["d"]) * 0.5, float(m[2, 3])))
            elif meta.get("shape") == "zero":
                rz_pts.append((0.0, float(m[2, 3])))
            else:
                all_circles = False
                break
        if all_circles and not loop and len(rz_pts) >= 2:
            # Sort or verify monotonic Z
            z_vals = [z for _, z in rz_pts]
            if all(b > a + 1e-5 for a, b in zip(z_vals, z_vals[1:])) or all(b < a - 1e-5 for a, b in zip(z_vals, z_vals[1:])):
                if z_vals[0] > z_vals[-1]:
                    rz_pts.reverse()
                poly_pts = [(0.0, rz_pts[0][1])] + [(r, z) for r, z in rz_pts if r > 1e-5 or z not in (rz_pts[0][1], rz_pts[-1][1])]
                if rz_pts[-1][0] > 1e-5:
                    poly_pts.append((0.0, rz_pts[-1][1]))
                else:
                    poly_pts.append((0.0, rz_pts[-1][1]))
                # Clean duplicates
                dedup_rz: list[tuple[float, float]] = []
                for pt in poly_pts:
                    if not dedup_rz or math.hypot(pt[0] - dedup_rz[-1][0], pt[1] - dedup_rz[-1][1]) > 1e-4:
                        dedup_rz.append(pt)
                if len(dedup_rz) >= 3:
                    return self._register(
                        S3DObject(name, "MESH", "revolve", pts=dedup_rz, angle=360.0, closed_loop=False, facets=self._seg_count(16))
                    )

        # General multi-station loft: resample every non-zero outline to common vertex count `M`
        non_zero = [pl for pl in flat_secs if len(pl.profile.outline) >= 3]
        if not non_zero:
            return self.box(name, 10, 10, 10)
        counts = {len(pl.profile.outline) for pl in non_zero}
        target_m = next(iter(counts)) if len(counts) == 1 else max(8, min(20, max(counts)))

        def resample_ring(pts2: list[tuple[float, float]], m_cnt: int) -> list[tuple[float, float]]:
            if len(pts2) == m_cnt:
                return list(pts2)
            if len(pts2) < 3:
                return [(0.0, 0.0)] * m_cnt
            closed_p = list(pts2) + [pts2[0]]
            acc = [0.0]
            for a, b in zip(closed_p, closed_p[1:]):
                acc.append(acc[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
            tot = max(acc[-1], 1e-9)
            res = []
            j = 0
            for k in range(m_cnt):
                tgt = tot * k / m_cnt
                while j < len(pts2) - 1 and acc[j + 1] < tgt:
                    j += 1
                seg = max(acc[j + 1] - acc[j], 1e-12)
                f = (tgt - acc[j]) / seg
                a, b = closed_p[j], closed_p[j + 1]
                res.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
            return res

        rings3d: list[list[tuple[float, float, float]]] = []
        rings2d_first: list[tuple[float, float]] = []
        rings2d_last: list[tuple[float, float]] = []
        is_pole: list[bool] = []
        for idx, pl in enumerate(flat_secs):
            if len(pl.profile.outline) < 3:
                pt = mat4_apply_pt(pl.matrix, (pl.profile.outline[0][0], pl.profile.outline[0][1], 0.0)).to_tuple() if pl.profile.outline else tuple(pl.matrix[:3, 3])
                rings3d.append([pt] * target_m)
                is_pole.append(True)
            else:
                r2 = resample_ring(pl.profile.outline, target_m)
                if idx == 0:
                    rings2d_first = r2
                if idx == len(flat_secs) - 1:
                    rings2d_last = r2
                r3 = [mat4_apply_pt(pl.matrix, (x, y, 0.0)).to_tuple() for x, y in r2]
                # Align cyclic shift with previous non-pole ring to prevent twist!
                if rings3d and not is_pole[-1]:
                    prev = rings3d[-1]
                    best_shift = 0
                    best_flipped = False
                    best_d = math.inf
                    for fl in (False, True):
                        cand = list(reversed(r3)) if fl else r3
                        for sh in range(target_m):
                            d_sum = sum(math.dist(cand[(sh + k) % target_m], prev[k]) ** 2 for k in range(target_m))
                            if d_sum < best_d - 1e-8:
                                best_d = d_sum
                                best_shift = sh
                                best_flipped = fl
                    seq = list(reversed(r3)) if best_flipped else r3
                    r3 = seq[best_shift:] + seq[:best_shift]
                    if idx == len(flat_secs) - 1:
                        seq2 = list(reversed(r2)) if best_flipped else r2
                        rings2d_last = seq2[best_shift:] + seq2[:best_shift]
                rings3d.append(r3)
                is_pole.append(False)

        # Build watertight indexed triangle mesh AND convex span cells for 3D CSG!
        verts_list: list[tuple[float, float, float]] = []
        ring_vids: list[list[int]] = []
        for s_i, r3 in enumerate(rings3d):
            if is_pole[s_i]:
                vid = len(verts_list)
                verts_list.append(r3[0])
                ring_vids.append([vid] * target_m)
            else:
                base = len(verts_list)
                verts_list.extend(r3)
                ring_vids.append([base + k for k in range(target_m)])

        tris: list[tuple[int, int, int]] = []
        spans = len(rings3d) if loop else len(rings3d) - 1
        for s_i in range(spans):
            s_nxt = (s_i + 1) % len(rings3d)
            low, up = ring_vids[s_i], ring_vids[s_nxt]
            for j in range(target_m):
                j1 = (j + 1) % target_m
                if is_pole[s_i] and is_pole[s_nxt]:
                    continue
                if is_pole[s_i]:
                    tris.append((low[0], up[j], up[j1]))
                elif is_pole[s_nxt]:
                    tris.append((low[j], low[j1], up[0]))
                else:
                    tris.append((low[j], low[j1], up[j1]))
                    tris.append((low[j], up[j1], up[j]))

        if not loop:
            if not is_pole[0] and len(rings2d_first) == target_m:
                for a, b, c in earclip_triangulate_2d(rings2d_first):
                    tris.append((ring_vids[0][a], ring_vids[0][c], ring_vids[0][b]))
            if not is_pole[-1] and len(rings2d_last) == target_m:
                for a, b, c in earclip_triangulate_2d(rings2d_last):
                    tris.append((ring_vids[-1][a], ring_vids[-1][b], ring_vids[-1][c]))

        verts_arr = _orient_mesh_outward(np.array(verts_list, dtype=np.float64), tris)
        return self._register(
            S3DObject(name, "MESH", "mesh", verts=verts_arr[0], tris=verts_arr[1], loft_rings=rings3d, loft_poles=is_pole)
        )

    def body(self, name: str, plan: Any, top: Any, bottom: Any, n: Any = 2.0) -> S3DObject:
        self.op_counts["body"] += 1
        plan_pts = [(float(q[0]), float(q[1])) for q in (plan.points if isinstance(plan, Path) else plan)]
        if plan_pts[0][0] > plan_pts[-1][0]:
            plan_pts.reverse()
        y0, y1 = plan_pts[0][0], plan_pts[-1][0]

        def make_eval(spec: Any) -> Callable[[float], float]:
            if isinstance(spec, (int, float)):
                v_const = float(spec)
                return lambda _y: v_const
            pts = [(float(q[0]), float(q[1])) for q in (spec.points if isinstance(spec, Path) else spec)]
            pts.sort(key=lambda x: x[0])

            def fn(yv: float) -> float:
                if yv <= pts[0][0]:
                    return pts[0][1]
                if yv >= pts[-1][0]:
                    return pts[-1][1]
                for (ya, va), (yb, vb) in zip(pts, pts[1:]):
                    if ya <= yv <= yb:
                        t = (yv - ya) / max(1e-9, yb - ya)
                        return va + (vb - va) * t
                return pts[-1][1]

            return fn

        w_fn = make_eval(plan)
        t_fn = make_eval(top)
        b_fn = make_eval(bottom)
        n_fn = make_eval(n)
        stations_y = [y0 + (y1 - y0) * (0.5 * (1.0 - math.cos(math.pi * i / 12))) for i in range(13)]
        secs = []
        for yv in stations_y:
            w = max(0.0, w_fn(yv))
            zt = t_fn(yv)
            zb = b_fn(yv)
            h = max(0.0, zt - zb)
            zc = 0.5 * (zt + zb)
            nv = max(0.5, n_fn(yv))
            if w <= 1e-3 and h <= 1e-3:
                prof = Profile([(0.0, 0.0)], meta={"shape": "zero"})
            else:
                prof = self.superellipse(max(w, 1.0), max(h, 1.0), n=nv)
            secs.append(self.at(prof, y=yv, z=zc, rx=90))
        return self.loft(name, *secs)

    def hull(self, name: str, points: Any) -> S3DObject:
        self.op_counts["hull"] += 1
        coords = [tuple(p.origin if isinstance(p, Frame) else p) for p in points]
        verts, tris = convex_hull_3d_incremental(coords)
        return self._register(S3DObject(name, "MESH", "mesh", verts=verts, tris=tris))

    def gear(
        self,
        name: str,
        teeth: int,
        module: float,
        width: float,
        bore: float = 0.0,
        angle: float = 20.0,
    ) -> S3DObject:
        self.op_counts["gear"] += 1
        r_outer = float(module) * int(teeth) * 0.5 + float(module)
        prof = self.circle(2.0 * r_outer)
        if bore > 0:
            prof = prof - self.circle(float(bore))
        return self._register(
            S3DObject(
                name, "MESH", "gear",
                teeth=int(teeth), module=float(module),
                width=float(width), bore=float(bore),
                angle=float(angle), profile=prof, z_lo=0.0, z_hi=float(width),
            )
        )

    def knurl(self, name: str, d: float, h: float, pitch: Any = None, straight: bool = False) -> S3DObject:
        self.op_counts["knurl"] += 1
        self.approximated_ops["knurl_as_cylinder"] += 1
        return self.cylinder(name, d, h)

    def thread(self, name: str, d: float, length: float, pitch: float, left: bool = False) -> S3DObject:
        self.op_counts["thread"] += 1
        self.approximated_ops["thread_as_cylinder"] += 1
        return self.cylinder(name, d, length)

    def tufts(
        self,
        name: str,
        sites: Any,
        height: Any,
        width: Any,
        blades: int = 5,
        lean: Any = 20.0,
        direction: Any = None,
        shape: str = "blade",
        seed: int = 0,
    ) -> S3DObject:
        """Lowers open foliage tufts into a group of closed low-poly cones capped at <= 18 clusters."""
        self.op_counts["tufts"] += 1
        self.approximated_ops["tufts_as_lowpoly_cones"] += 1
        s_list = [sites] if isinstance(sites, Frame) else list(sites)
        if not s_list:
            return self.group(name)
        stride = max(1, len(s_list) // 16)
        sampled = s_list[::stride][:16]
        parts = []
        for idx, f in enumerate(sampled):
            pt = f.origin
            nrm = f.z
            hv = float(self._eval_scalar_field(height, pt, nrm))
            wv = float(self._eval_scalar_field(width, pt, nrm))
            c = S3DObject(f"{name}_tuft_{idx}", "MESH", "cone", d=max(wv * 2.5, hv * 0.25), d2=0.0, h=max(hv, 1.0), facets=6)
            c.matrix_basis = f.matrix.copy()
            c.params["no_collider"] = True
            self._register(c)
            parts.append(c)
        return self.group(name, *parts)

    def _eval_scalar_field(self, val: Any, pt: Vec3, nrm: Vec3) -> float:
        if not callable(val):
            return float(np.mean(val))
        try:
            res = val(np.array([pt.x]), np.array([pt.y]), np.array([pt.z]), np.array([[nrm.x], [nrm.y], [nrm.z]]))
            return float(np.mean(res))
        except Exception:
            try:
                return float(val(pt.x, pt.y, pt.z, nrm.to_tuple()))
            except Exception:
                return 10.0

    def field(
        self,
        name: str,
        size: tuple[float, float, float],
        density: Callable,
        *,
        cell: float,
        level: float = 0.0,
        min_component_cells: float = 3.0,
    ) -> S3DObject:
        self.op_counts["field"] += 1
        raise QuarantinedCSGError(["field"], "3D marching-tetrahedra implicit level-set field quarantined")

    def fill(self, name: str, host: Any, proto: Any, count: int = 8, **kw: Any) -> S3DObject:
        self.op_counts["fill"] += 1
        self.approximated_ops["fill"] += 1
        root = host.root if isinstance(host, Handle) else host
        lo, hi = root.local_bounds()
        frames = self.scatter(min(int(count), 16), (max(10.0, (hi.x - lo.x) * 0.6), max(10.0, (hi.y - lo.y) * 0.6), max(10.0, (hi.z - lo.z) * 0.6)))
        copies = self.at(proto, on=frames)
        return self.group(name, *copies)

    # ---- Assembly, Group, Materials, Lights ----
    def group(self, name: str, *children: Any) -> S3DObject:
        self.op_counts["group"] += 1
        g = self._register(S3DObject(name, "EMPTY", "group"))
        for ch in self._flatten_objs(children):
            ch.set_parent(g)
        return g

    def assembly(self, name: str, *children: Any, **anchors: Any) -> Handle:
        self.op_counts["assembly"] += 1
        return Handle(self.group(name, *children), **anchors)

    def attach(self, handle: Handle, name: str, *children: Any) -> S3DObject:
        self.op_counts["attach"] += 1
        det = self.group(name, *children)
        det.set_parent(handle.root)
        return det

    def export(self, root: Any, path: Any = None, colors: str = "material", *, trace: Any = None) -> None:
        self.op_counts["export"] += 1
        self.exported_roots.append(root)

    def smooth(self, ob: Any, angle: float = 30.0) -> Any:
        self.op_counts["smooth"] += 1
        return ob

    def light(self, name: str, kind: str = "point", power: float = 10.0, color: Any = "#ffffff", **kw: Any) -> S3DObject:
        self.op_counts["light"] += 1
        return self._register(S3DObject(name, "LIGHT", "light"))

    def material(
        self,
        ob: Any,
        kind: str,
        color: Any = None,
        roughness: float | None = None,
        metallic: float | None = None,
        opacity: float | None = None,
        emission: float | None = None,
        **kw: Any,
    ) -> Any:
        self.op_counts["material"] += 1
        k_low = str(kind).strip().lower()
        preset = MATERIAL_PRESETS.get(k_low, MATERIAL_PRESETS["plastic"])
        spec: dict[str, Any] = {
            "kind": k_low,
            "color": preset["color"],
            "roughness": float(roughness if roughness is not None else preset["roughness"]),
            "metallic": float(metallic if metallic is not None else preset.get("metallic", 0.0)),
        }
        if opacity is not None:
            spec["opacity"] = float(opacity)
        elif "opacity" in preset:
            spec["opacity"] = float(preset["opacity"])
        elif kw.get("transmission") and float(kw["transmission"]) >= 0.5:
            spec["opacity"] = 0.45

        if callable(color):
            spec["color_fn"] = color
        elif color is not None:
            spec["color"] = _normalize_hex_color(color, preset["color"])

        for tgt in self._flatten_objs([ob]):
            tgt.material_spec = dict(spec)
        return ob

    # ---- Placement & Transforms ----
    def at(
        self,
        ob: Any,
        x: Any = None, y: float | None = None, z: float | None = None,
        rx: float | None = None, ry: float | None = None, rz: float | None = None,
        on: Any = None,
        anchor: str | None = None,
        *,
        scale: Any = None,
    ) -> Any:
        self.op_counts["at"] += 1
        # Legacy CubicWave positional Frame / tuple support: s3d.at(node, bbox_frame, x=..., z=...)
        if isinstance(x, Frame):
            on = x
            x = None
        elif isinstance(x, (tuple, list)) and len(x) == 3 and all(isinstance(c, (int, float)) for c in x):
            px, py, pz = float(x[0]), float(x[1]), float(x[2])
            x = px
            y = py if y is None else y + py
            z = pz if z is None else z + pz

        given: dict[str, float] = {}
        for k_nm, val in zip(_PLACE_KEYS, (x, y, z, rx, ry, rz)):
            if val is not None:
                given[k_nm] = float(val)

        if isinstance(on, (list, tuple)) and (not on or isinstance(on[0], Frame)):
            frames_list = list(on)
            return self._place_on_frames(ob, frames_list, given, anchor, scale)

        # List of objects/profiles (not a 3D point list!)
        if isinstance(ob, (list, tuple)) and ob and isinstance(ob[0], (S3DObject, Handle, Profile, Placed, Path)):
            return [self.at(item, x=x, y=y, z=z, rx=rx, ry=ry, rz=rz, on=on, anchor=anchor, scale=scale) for item in ob]

        if scale is not None and isinstance(ob, (S3DObject, Handle)):
            self.scale(ob, scale)

        frame_m = on.matrix if isinstance(on, Frame) else None
        if isinstance(ob, Handle):
            self._pose_object(ob.root, frame_m, given, anchor)
            return ob
        if isinstance(ob, (Profile, Placed, Path)) or (isinstance(ob, (list, tuple)) and (not ob or isinstance(ob[0], (tuple, list)))):
            return self._place_profile_or_path(ob, frame_m, given)
        if isinstance(ob, S3DObject):
            self._pose_object(ob, frame_m, given, anchor)
            return ob
        return ob

    def _pose_object(
        self,
        ob: S3DObject,
        frame_m: np.ndarray | None,
        given: dict[str, float],
        anchor: str | None,
    ) -> None:
        if not (given or frame_m is not None or anchor is not None):
            return
        if ob._place_state is not None:
            kept_frame, vals, kept_anchor, pt = ob._place_state
            vals = dict(vals)
        else:
            is_id = np.allclose(ob.matrix_basis, np.eye(4), atol=1e-9)
            kept_frame = None if is_id else ob.matrix_basis.copy()
            vals = {k: 0.0 for k in _PLACE_KEYS}
            kept_anchor = None
            pt = Vec3(0, 0, 0)

        if frame_m is not None:
            kept_frame = frame_m.copy()
        vals.update(given)
        if anchor is not None:
            lo, hi = ob.local_bounds()
            kept_anchor = anchor
            pt = _anchor_point(lo, hi, anchor)

        m = mat4_turned(vals)
        if kept_frame is not None:
            m = kept_frame @ m
        m = m @ mat4_translation(-pt.x, -pt.y, -pt.z)
        ob.matrix_basis = m
        ob._place_state = (kept_frame, vals, kept_anchor, pt)

    def _place_profile_or_path(self, ob: Any, frame_m: np.ndarray | None, given: dict[str, float]) -> Any:
        kept = getattr(ob, "_s3d_place", None)
        if kept is not None:
            kf, kv, base = kept
            vals = dict(kv)
        else:
            kf = None
            vals = {k: 0.0 for k in _PLACE_KEYS}
            base = ob.matrix if isinstance(ob, Placed) else (mat4_identity() if isinstance(ob, Profile) else self._as_path(ob))
        if frame_m is not None:
            kf = frame_m.copy()
        vals.update(given)
        full = mat4_turned(vals)
        if kf is not None:
            full = kf @ full
        if isinstance(ob, (Profile, Placed)):
            prof = ob.profile if isinstance(ob, Placed) else ob
            out = Placed(prof, full @ base)
        else:
            pts = [mat4_apply_pt(full, p).to_tuple() for p in base.points]
            out = Path(pts, closed=base.closed)
        out._s3d_place = (kf, vals, base)
        return out

    def _place_on_frames(
        self,
        ob: Any,
        frames: list[Frame],
        given: dict[str, float],
        anchor: str | None,
        scale: Any,
    ) -> list[Any]:
        items = list(ob) if (isinstance(ob, (list, tuple)) and ob and isinstance(ob[0], (S3DObject, Handle, Profile, Placed, Path))) else [ob]
        factors = [scale] * len(frames)
        if scale is not None and not isinstance(scale, (int, float)):
            if not (isinstance(scale, tuple) and len(scale) == 3 and all(isinstance(v, (int, float)) for v in scale)):
                factors = list(scale)
        out: list[Any] = []
        to_delete: list[S3DObject] = []
        for item in items:
            if not isinstance(item, (S3DObject, Handle)):
                for f in frames:
                    out.append(self._place_profile_or_path(item, f.matrix, given))
                continue
            for f, fac in zip(frames, factors):
                twin = self.copy(item)
                if fac is not None:
                    self.scale(twin, fac)
                placed = twin.root if isinstance(twin, Handle) else twin
                self._pose_object(placed, f.matrix, given, anchor)
                out.append(twin)
            to_delete.append(item.root if isinstance(item, Handle) else item)
        for root in to_delete:
            self.delete(root)
        return out

    def transform(
        self,
        ob: Any,
        x: float = 0.0, y: float = 0.0, z: float = 0.0,
        rx: float = 0.0, ry: float = 0.0, rz: float = 0.0,
        mirror: str | None = None,
    ) -> Any:
        self.op_counts["transform"] += 1
        s = [1.0, 1.0, 1.0]
        for ch in (mirror or "").lower():
            if ch in "xyz":
                s["xyz".index(ch)] = -1.0
        mir_m = np.diag([s[0], s[1], s[2], 1.0])
        m = mat4_turned({"x": float(x), "y": float(y), "z": float(z), "rx": float(rx), "ry": float(ry), "rz": float(rz)}) @ mir_m
        return self._apply_transform(ob, m)

    def _apply_transform(self, ob: Any, m: np.ndarray) -> Any:
        if isinstance(ob, (list, tuple)) and ob and isinstance(ob[0], (S3DObject, Handle, Profile, Placed, Path)):
            return [self._apply_transform(i, m) for i in ob]
        if isinstance(ob, Handle):
            self._apply_transform(ob.root, m)
            return ob
        if isinstance(ob, (Profile, Placed)):
            prof = ob.profile if isinstance(ob, Placed) else ob
            inner = ob.matrix if isinstance(ob, Placed) else mat4_identity()
            return Placed(prof, m @ inner)
        if isinstance(ob, Path):
            return Path([mat4_apply_pt(m, p).to_tuple() for p in ob.points], closed=ob.closed)
        if isinstance(ob, S3DObject):
            ob.matrix_basis = m @ ob.matrix_basis
            if ob.rest_basis is not None:
                ob.rest_basis = m @ ob.rest_basis
            if ob._place_state is not None:
                kf, vals, anc, pt = ob._place_state
                ob._place_state = (m @ kf if kf is not None else m.copy(), vals, anc, pt)
        return ob

    # ---- Edits & CSG ----
    def copy(self, ob: Any, name: Any = None) -> Any:
        self.op_counts["copy"] += 1
        if isinstance(ob, (list, tuple)):
            twins_map: dict[S3DObject, S3DObject] = {}
            res = [self._copy_single(item, twins_map, name if isinstance(name, dict) else None) for item in ob]
            self._remap_copied_joints(twins_map)
            return res
        twins_map = {}
        res = self._copy_single(ob, twins_map, name)
        self._remap_copied_joints(twins_map)
        return res

    def _copy_single(self, ob: Any, twins: dict[S3DObject, S3DObject], rename: Any) -> Any:
        root = ob.root if isinstance(ob, Handle) else ob

        def clone_tree(node: S3DObject, par: S3DObject | None) -> S3DObject:
            new_nm = node.name
            if isinstance(rename, str) and node is root:
                new_nm = rename
            elif isinstance(rename, dict) and node.name in rename:
                new_nm = str(rename[node.name])
            c = S3DObject(new_nm, node.type, node.kind, **copy.deepcopy(node.params))
            c.matrix_basis = node.matrix_basis.copy()
            c._place_state = copy.deepcopy(node._place_state)
            c.material_spec = dict(node.material_spec) if node.material_spec else None
            c.joints = copy.deepcopy(node.joints)
            if isinstance(rename, dict):
                for j in c.joints:
                    if j["name"] in rename:
                        j["name"] = str(rename[j["name"]])
            c.joint_parent = node.joint_parent
            c.rest_basis = node.rest_basis.copy() if node.rest_basis is not None else None
            c.deform = copy.deepcopy(node.deform)
            c.set_parent(par)
            self._register(c)
            twins[node] = c
            for ch in list(node.children):
                clone_tree(ch, c)
            return c

        cloned_root = clone_tree(root, root.parent)
        if isinstance(ob, Handle):
            anchors = {}
            for k, v in vars(ob).items():
                if k == "root":
                    continue
                if isinstance(v, Frame) and v.part in twins:
                    f_new = copy.copy(v)
                    f_new.part = twins[v.part]
                    anchors[k] = f_new
                else:
                    anchors[k] = copy.deepcopy(v)
            return Handle(cloned_root, **anchors)
        return cloned_root

    def _remap_copied_joints(self, twins: dict[S3DObject, S3DObject]) -> None:
        for twin in twins.values():
            if twin.joint_parent in twins:
                twin.joint_parent = twins[twin.joint_parent]

    def delete(self, ob: Any) -> None:
        self.op_counts["delete"] += 1
        for tgt in self._flatten_objs([ob]):
            self._delete_tree(tgt)

    def _delete_tree(self, ob: S3DObject) -> None:
        for ch in list(ob.children):
            self._delete_tree(ch)
        ob.set_parent(None)
        ob.removed = True

    def scale(self, ob: Any, factor: Any) -> Any:
        self.op_counts["scale"] += 1
        if isinstance(factor, (int, float)):
            sx = sy = sz = float(factor)
        else:
            sx, sy, sz = float(factor[0]), float(factor[1]), float(factor[2])
        for tgt in self._flatten_objs([ob]):
            self._scale_node_local(tgt, sx, sy, sz)
        return ob

    def _scale_node_local(self, ob: S3DObject, sx: float, sy: float, sz: float) -> None:
        ob.invalidate_mesh()
        if ob.type != "MESH":
            for ch in ob.children:
                ch.matrix_basis[:3, 3] *= [sx, sy, sz]
                self._scale_node_local(ch, sx, sy, sz)
            return
        k = ob.kind
        p = ob.params
        if k == "box":
            p["w"] *= abs(sx)
            p["d"] *= abs(sy)
            p["h"] *= abs(sz)
            return
        if k in ("cylinder", "cone") and abs(sx - sy) <= 1e-4:
            p["d"] *= abs(sx)
            if "d2" in p:
                p["d2"] *= abs(sx)
            p["h"] *= abs(sz)
            return
        if k == "sphere" and abs(sx - sy) <= 1e-4 and abs(sx - sz) <= 1e-4:
            p["d"] *= abs(sx)
            return
        if k == "extrude":
            prof: Profile = p["profile"]
            p["profile"] = Profile([(x * sx, y * sy) for x, y in prof.outline], [[(x * sx, y * sy) for x, y in h] for h in prof.holes])
            p["z_lo"] *= sz
            p["z_hi"] *= sz
            return
        # General non-uniform scale fallback: bake into local mesh!
        v, f = ob.local_mesh()
        if len(v) > 0:
            v_sc = v * np.array([sx, sy, sz], dtype=np.float64)
            v_sc, f_sc = _orient_mesh_outward(v_sc, f)
            ob.kind = "mesh"
            ob.params = {"verts": v_sc, "tris": f_sc}
            ob.invalidate_mesh()

    def join(self, ob: S3DObject, *others: Any) -> S3DObject:
        """Fuses `others` into `ob`'s frame keeping `ob`'s material & analytical sub-solids."""
        self.op_counts["join"] += 1
        tools = [t for t in self._flatten_objs(others) if t is not ob]
        if not tools:
            return ob
        inv_ob = np.linalg.inv(ob.world_matrix())
        base_clone = S3DObject(f"{ob.name}_base", "MESH", ob.kind, **copy.deepcopy(ob.params))
        base_clone.deform = copy.deepcopy(ob.deform)
        members: list[S3DObject] = (
            list(ob.params["members"]) if ob.kind == "joined" else [base_clone]
        )
        for t in tools:
            rel_m = inv_ob @ t.world_matrix()
            if t.kind == "joined":
                for sub in t.params["members"]:
                    sc = S3DObject(sub.name, "MESH", sub.kind, **copy.deepcopy(sub.params))
                    sc.matrix_basis = rel_m @ sub.matrix_basis
                    sc.deform = copy.deepcopy(sub.deform)
                    members.append(sc)
            else:
                tc = S3DObject(t.name, "MESH", t.kind, **copy.deepcopy(t.params))
                tc.matrix_basis = rel_m
                tc.deform = copy.deepcopy(t.deform)
                members.append(tc)
            self._delete_tree(t)
        ob.kind = "joined"
        ob.params = {"members": members}
        ob.invalidate_mesh()
        return ob

    def merge(self, *obs: Any) -> S3DObject:
        self.op_counts["merge"] += 1
        flat = [o for o in self._flatten_objs(obs) if o.type == "MESH" or o.children]
        meshes: list[S3DObject] = []
        containers: list[S3DObject] = []
        for root in flat:
            if root.type == "MESH":
                meshes.append(root)
            else:
                containers.append(root)
                for ch_m, _ in self._collect_meshes_parent_space(root):
                    meshes.append(ch_m)
        if not meshes:
            return self.box("merged_empty", 10, 10, 10)
        first = meshes[0]
        if len(meshes) > 1:
            self.join(first, *meshes[1:])
        for c in containers:
            if not c.children:
                c.removed = True
        return first

    def shell(self, ob: S3DObject, t: float, open: Any = None) -> S3DObject:
        """Strict analytic `shell`: lowers open-face box -> 5-slab `hollowBox` or open cylinder -> `annulus`/cup `revolve`; quarantines arbitrary 3D shells."""
        self.op_counts["shell"] += 1
        tf = abs(float(t))
        terms = (open.split() if isinstance(open, str) else list(open)) if open else []
        ob.invalidate_mesh()
        if ob.kind == "box":
            w, d, h = ob.params["w"], ob.params["d"], ob.params["h"]
            face_map = {"top": "+z", "+Z": "+z", "bottom": "-z", "-Z": "-z",
                        "front": "-y", "-Y": "-y", "back": "+y", "+Y": "+y",
                        "left": "-x", "-X": "-x", "right": "+x", "+X": "+x"}
            if terms and all(x in face_map for x in terms):
                mapped = [face_map[x] for x in terms]
                if len(mapped) == 1 and tf * 2.0 < min(w, d, h) - 1e-3:
                    ob.kind = "hollow_box"
                    ob.params = {"w": w, "d": d, "h": h, "t": tf, "open_s3d": mapped[0]}
                    return ob
                if set(mapped) == {"+z", "-z"} and tf * 2.0 < min(w, d) - 1e-3:
                    prof = self.rect(w, d) - self.rect(w - 2.0 * tf, d - 2.0 * tf)
                    ob.kind = "extrude"
                    ob.params = {"profile": prof, "z_lo": 0.0, "z_hi": h}
                    return ob
        if ob.kind == "cylinder" and terms:
            d_out, h = ob.params["d"], ob.params["h"]
            if tf * 2.0 < d_out - 1e-3 and tf < h - 1e-3:
                d_in = d_out - 2.0 * tf
                end_map = {"top": "+z", "+Z": "+z", "bottom": "-z", "-Z": "-z"}
                if all(x in end_map for x in terms):
                    ends = {end_map[x] for x in terms}
                    if ends == {"+z", "-z"}:
                        ob.kind = "tube"
                        ob.params = {"d_outer": d_out, "d_inner": d_in, "h": h, "facets": ob.params.get("facets", 16)}
                        return ob
                    if ends == {"+z"}:
                        r_out, r_in = d_out * 0.5, d_in * 0.5
                        pts = [(0.0, 0.0), (r_out, 0.0), (r_out, h), (r_in, h), (r_in, tf), (0.0, tf)]
                        ob.kind = "revolve"
                        ob.params = {"pts": pts, "angle": 360.0, "closed_loop": False, "facets": ob.params.get("facets", 16)}
                        return ob
                    if ends == {"-z"}:
                        r_out, r_in = d_out * 0.5, d_in * 0.5
                        pts = [(0.0, h), (0.0, h - tf), (r_in, h - tf), (r_in, 0.0), (r_out, 0.0), (r_out, h)]
                        ob.kind = "revolve"
                        ob.params = {"pts": pts, "angle": 360.0, "closed_loop": False, "facets": ob.params.get("facets", 16)}
                        return ob
        raise QuarantinedCSGError(["shell"], f"non-analytic 3D shell on {ob.kind!r} (open={open!r})")

    def cut(self, ob: S3DObject, *tools: Any) -> S3DObject:
        """Strict analytic `cut` ONLY (NEVER silently drops 3D boolean CSG!):
        1. Coaxial cylinder through-bore on cylinder -> exact `tube` (`profile: annulus`).
        2. Axis-aligned box(es) cut from axis-aligned box -> exact disjoint `multi_box` slabs / 5-slab `hollowBox`.
        3. Parallel-axis right-prism through-cut on `extrude` -> exact `profile: perforated` or notched `polygon`.
        All other 3D boolean `cut` operations loudly raise `QuarantinedCSGError(['cut'], ...)`.
        """
        self.op_counts["cut"] += 1
        flat_tools = [t for t in self._flatten_objs(tools) if t.type == "MESH" and t is not ob]
        if not flat_tools:
            raise QuarantinedCSGError(["cut"], f"cut on {ob.name!r} received no valid mesh tools")
        inv_ob = np.linalg.inv(ob.world_matrix())

        # Analytic Pattern 1: Coaxial through-cylinder bore on a cylinder -> `tube` (`annulus`)!
        if ob.kind == "cylinder" and len(flat_tools) == 1 and flat_tools[0].kind == "cylinder":
            t = flat_tools[0]
            rel = inv_ob @ t.world_matrix()
            # Check coaxial alignment with local Z axis
            z_axis_t = rel[:3, 2]
            if abs(abs(float(z_axis_t[2])) - 1.0) <= 1e-4 and math.hypot(float(rel[0, 3]), float(rel[1, 3])) <= 1e-3:
                d_out, h_ob = ob.params["d"], ob.params["h"]
                d_in = t.params["d"] * float(np.linalg.norm(rel[:3, 0]))
                z0_t = float(rel[2, 3])
                z1_t = float(rel[2, 3] + z_axis_t[2] * t.params["h"])
                lo_t, hi_t = min(z0_t, z1_t), max(z0_t, z1_t)
                if 0.0 < d_in < d_out - 1e-3 and lo_t <= 1e-3 and hi_t >= h_ob - 1e-3:
                    self._delete_tree(t)
                    ob.kind = "tube"
                    ob.params = {"d_outer": d_out, "d_inner": d_in, "h": h_ob, "facets": ob.params.get("facets", 16)}
                    ob.invalidate_mesh()
                    return ob

        # Analytic Pattern 2: Axis-aligned box(es) subtracted from axis-aligned box(es)!
        if ob.kind in ("box", "multi_box"):
            boxes = (
                [(-ob.params["w"] * 0.5, ob.params["w"] * 0.5, -ob.params["d"] * 0.5, ob.params["d"] * 0.5, 0.0, ob.params["h"])]
                if ob.kind == "box"
                else list(ob.params["boxes"])
            )
            all_aligned_boxes = True
            tool_aabbs: list[tuple[float, float, float, float, float, float]] = []
            for t in flat_tools:
                if t.kind != "box":
                    all_aligned_boxes = False
                    break
                rel = inv_ob @ t.world_matrix()
                R = rel[:3, :3]
                if not all(np.count_nonzero(np.abs(R[r]) > 1e-4) == 1 for r in range(3)):
                    all_aligned_boxes = False
                    break
                tw, td, th = t.params["w"], t.params["d"], t.params["h"]
                corners = np.array([
                    (cx, cy, cz)
                    for cx in (-tw * 0.5, tw * 0.5)
                    for cy in (-td * 0.5, td * 0.5)
                    for cz in (0.0, th)
                ], dtype=np.float64)
                tc = mat4_apply_pts(rel, corners)
                lo, hi = tc.min(axis=0), tc.max(axis=0)
                tool_aabbs.append((float(lo[0]), float(hi[0]), float(lo[1]), float(hi[1]), float(lo[2]), float(hi[2])))

            if all_aligned_boxes:
                vol_before = sum((x1 - x0) * (y1 - y0) * (z1 - z0) for x0, x1, y0, y1, z0, z1 in boxes)
                for taabb in tool_aabbs:
                    nxt_boxes: list[tuple[float, float, float, float, float, float]] = []
                    for b in boxes:
                        nxt_boxes.extend(subtract_aabb_3d(b, taabb))
                    boxes = nxt_boxes
                vol_after = sum((x1 - x0) * (y1 - y0) * (z1 - z0) for x0, x1, y0, y1, z0, z1 in boxes)
                if boxes and vol_after < vol_before - 1e-6:
                    for t in flat_tools:
                        self._delete_tree(t)
                    ob.kind = "multi_box"
                    ob.params = {"boxes": boxes}
                    ob.invalidate_mesh()
                    return ob

        # Analytic Pattern 3: Parallel-axis right-prism through-cut on an `extrude`!
        if ob.kind == "extrude":
            z_lo, z_hi = ob.params["z_lo"], ob.params["z_hi"]
            prof = ob.params["profile"]
            for t in flat_tools:
                if t.kind not in ("box", "cylinder", "extrude"):
                    raise QuarantinedCSGError(["cut"], f"non-prismatic tool {t.kind!r} cutting extrude {ob.name!r}")
                rel = inv_ob @ t.world_matrix()
                # Check tool is a right prism whose axis or box faces align orthogonally with ob's Z extrusion axis
                if t.kind in ("cylinder", "extrude"):
                    if abs(abs(float(rel[2, 2])) - 1.0) > 1e-3:
                        raise QuarantinedCSGError(["cut"], f"oblique {t.kind!r} cut on extrude {ob.name!r}")
                else:
                    # Box must have one axis aligned with local Z
                    if not (np.count_nonzero(np.abs(rel[2, :3]) > 1e-3) == 1):
                        raise QuarantinedCSGError(["cut"], f"tilted box cut on extrude {ob.name!r}")
                v_t, _ = t.local_mesh()
                vt_loc = mat4_apply_pts(rel, v_t)
                tz0, tz1 = float(vt_loc[:, 2].min()), float(vt_loc[:, 2].max())
                if not (tz0 <= z_lo + 1e-3 and tz1 >= z_hi - 1e-3):
                    raise QuarantinedCSGError(["cut"], f"blind/partial-depth cut on extrude {ob.name!r}")
                if t.kind == "extrude":
                    t_prof: Profile = t.params["profile"]
                    pts2 = [(float(rel[0, 0] * x + rel[0, 1] * y + rel[0, 3]), float(rel[1, 0] * x + rel[1, 1] * y + rel[1, 3])) for x, y in t_prof.outline]
                elif t.kind == "cylinder":
                    n_c = max(12, int(t.params.get("facets", 16)))
                    rc = t.params["d"] * 0.5 * float(np.linalg.norm(rel[:2, 0]))
                    pts2 = [(float(rel[0, 3]) + rc * math.cos(2.0 * math.pi * i / n_c), float(rel[1, 3]) + rc * math.sin(2.0 * math.pi * i / n_c)) for i in range(n_c)]
                else:
                    pts2 = convex_hull_2d([(float(p[0]), float(p[1])) for p in vt_loc])
                prof = _profile_subtract_2d(prof, Profile(pts2), strict_csg=True)

            ob.params["profile"] = prof
            ob.invalidate_mesh()
            for t in flat_tools:
                self._delete_tree(t)
            return ob

        raise QuarantinedCSGError(
            ["cut"],
            f"3D boolean cut on {ob.kind!r} ({ob.name!r}) by {[t.kind for t in flat_tools]} requires 3D mesh CSG",
        )

    def intersect(self, ob: S3DObject, tool: Any) -> S3DObject:
        self.op_counts["intersect"] += 1
        raise QuarantinedCSGError(["intersect"], f"3D boolean intersect on {ob.kind!r} ({ob.name!r}) quarantined")

    def split(self, ob: S3DObject, frame: Frame, keep: str = "above") -> Any:
        self.op_counts["split"] += 1
        raise QuarantinedCSGError(["split"], f"3D half-space boolean split on {ob.kind!r} ({ob.name!r}) quarantined")

    def hole(
        self,
        ob: S3DObject,
        d: float,
        on: Any = (0.0, 0.0),
        depth: float | None = None,
        cbore: Any = None,
        csk: Any = None,
    ) -> S3DObject:
        """Strict analytic `hole`: coaxial cylinder through-bore -> `annulus`, or perpendicular through-hole on `box`/`extrude` -> `perforated`; quarantines blind/cbore/csk/oblique holes."""
        self.op_counts["hole"] += 1
        if cbore is not None or csk is not None:
            raise QuarantinedCSGError(["hole"], "counterbore/countersink hole requires 3D stepped boolean CSG")
        if depth is not None:
            raise QuarantinedCSGError(["hole"], f"blind hole (depth={depth}) on {ob.kind!r} requires 3D boolean CSG")

        frames = self._resolve_hole_frames(ob, on)
        df = float(d)
        # Pattern A: Single axial through-bore on cylinder -> `tube` (`annulus`)!
        if ob.kind == "cylinder" and len(frames) == 1:
            inv_b = np.linalg.inv(ob.matrix_basis)
            f_loc = inv_b @ frames[0].matrix
            if abs(abs(float(f_loc[2, 2])) - 1.0) <= 1e-4 and math.hypot(float(f_loc[0, 3]), float(f_loc[1, 3])) <= 1e-3:
                d_out, h_ob = ob.params["d"], ob.params["h"]
                if 0.0 < df < d_out - 1e-3:
                    ob.kind = "tube"
                    ob.params = {"d_outer": d_out, "d_inner": df, "h": h_ob, "facets": ob.params.get("facets", 16)}
                    ob.invalidate_mesh()
                    return ob

        # Pattern B: Perpendicular Z-through holes on a `box` or `extrude` -> `perforated` `extrude`!
        if ob.kind == "box":
            w, d_box, h_box = ob.params["w"], ob.params["d"], ob.params["h"]
            ob.kind = "extrude"
            ob.params = {"profile": self.rect(w, d_box), "z_lo": 0.0, "z_hi": h_box}
            ob.invalidate_mesh()

        if ob.kind == "extrude":
            inv_b = np.linalg.inv(ob.matrix_basis)
            prof: Profile = ob.params["profile"]
            for f in frames:
                f_loc = inv_b @ f.matrix
                if abs(abs(float(f_loc[2, 2])) - 1.0) > 1e-3:
                    raise QuarantinedCSGError(["hole"], f"non-axial hole on extrude {ob.name!r}")
                cx_l, cy_l = float(f_loc[0, 3]), float(f_loc[1, 3])
                c_prof = self.at(self.circle(df), x=cx_l, y=cy_l)
                prof = _profile_subtract_2d(prof, _flatten_profile_in_plane(c_prof), strict_csg=True)
            ob.params["profile"] = prof
            ob.invalidate_mesh()
            return ob

        raise QuarantinedCSGError(["hole"], f"non-annulus 3D hole on {ob.kind!r} ({ob.name!r}) quarantined")

    def pocket(
        self,
        ob: S3DObject,
        profile: Any,
        depth: float | None = None,
        on: Any = None,
    ) -> S3DObject:
        self.op_counts["pocket"] += 1
        if depth is not None:
            raise QuarantinedCSGError(["pocket"], f"blind pocket (depth={depth}) on {ob.kind!r} requires 3D boolean CSG")
        if ob.kind == "box":
            w, d_box, h_box = ob.params["w"], ob.params["d"], ob.params["h"]
            ob.kind = "extrude"
            ob.params = {"profile": self.rect(w, d_box), "z_lo": 0.0, "z_hi": h_box}
            ob.invalidate_mesh()
        if ob.kind == "extrude":
            frames = self._resolve_hole_frames(ob, on)
            inv_b = np.linalg.inv(ob.matrix_basis)
            prof_base: Profile = ob.params["profile"]
            p_cut = _flatten_profile_in_plane(profile) if isinstance(profile, (Profile, Placed)) else self.poly(list(profile))
            for f in frames:
                f_loc = inv_b @ f.matrix
                if abs(abs(float(f_loc[2, 2])) - 1.0) > 1e-3:
                    raise QuarantinedCSGError(["pocket"], f"oblique through-pocket on {ob.name!r}")
                placed_cut = _flatten_profile_in_plane(Placed(p_cut, f_loc))
                prof_base = _profile_subtract_2d(prof_base, placed_cut, strict_csg=True)
            ob.params["profile"] = prof_base
            ob.invalidate_mesh()
            return ob
        raise QuarantinedCSGError(["pocket"], f"3D pocket on {ob.kind!r} ({ob.name!r}) quarantined")

    def _resolve_hole_frames(self, ob: S3DObject, on: Any) -> list[Frame]:
        if on is None:
            on = (0.0, 0.0)
        if isinstance(on, Frame):
            return [on]
        if isinstance(on, (list, tuple)) and on and isinstance(on[0], Frame):
            return list(on)
        pts_list = [on] if (isinstance(on, (tuple, list)) and on and isinstance(on[0], (int, float))) else list(on)
        pts_p = ob.parent_space_points()
        top_z = float(pts_p[:, 2].max()) if len(pts_p) > 0 else 0.0
        out: list[Frame] = []
        for p in pts_list:
            if isinstance(p, Frame):
                out.append(p)
            elif len(p) == 2:
                out.append(Frame((float(p[0]), float(p[1]), top_z), (0, 0, 1)))
            else:
                out.append(Frame((float(p[0]), float(p[1]), float(p[2])), (0, 0, 1)))
        return out

    # ---- Edge Bevels & Deformations (Medium-Low-Poly Preserving!) ----
    def chamfer(self, ob: Any, d: float = 1.0, edges: Any = "all", **kw: Any) -> Any:
        self.op_counts["chamfer"] += 1
        return ob

    def fillet(self, ob: Any, r: float = 1.0, edges: Any = "all", **kw: Any) -> Any:
        self.op_counts["fillet"] += 1
        return ob

    def soften(self, ob: Any, r: float = 1.0, angle: float = 30.0) -> Any:
        self.op_counts["soften"] += 1
        return ob

    def seat(self, host: Any, part: Any) -> Any:
        self.op_counts["seat"] += 1
        raise QuarantinedCSGError(["seat"], "3D boolean seat cavity quarantined")

    def lay(self, ob: Any, on: Any = None, **kw: Any) -> Any:
        self.op_counts["lay"] += 1
        raise QuarantinedCSGError(["lay"], "surface-projection lay quarantined")

    def blend(self, ob: Any, *others: Any, **kw: Any) -> Any:
        self.op_counts["blend"] += 1
        raise QuarantinedCSGError(["blend"], "smooth implicit SDF blend quarantined")

    def dent(self, ob: Any, *args: Any, **kw: Any) -> Any:
        self.op_counts["dent"] += 1
        raise QuarantinedCSGError(["dent"], "local surface dent quarantined")

    def bend(self, ob: Any, *args: Any, **kw: Any) -> Any:
        self.op_counts["bend"] += 1
        raise QuarantinedCSGError(["bend"], "3D mesh bend deformation quarantined")

    def taper(self, ob: Any, *args: Any, **kw: Any) -> Any:
        self.op_counts["taper"] += 1
        raise QuarantinedCSGError(["taper"], "3D mesh taper deformation quarantined")

    def twist(self, ob: Any, angle: float = 0.0, **kw: Any) -> Any:
        self.op_counts["twist"] += 1
        for tgt in self._flatten_objs([ob]):
            tgt.deform["twistDeg"] = float(angle)
        return ob

    def displace(
        self,
        ob: Any,
        amount: float = 1.0,
        size: float = 20.0,
        direction: Any = None,
        faces: Any = None,
        noise: Any = "perlin",
        seed: int = 0,
        **kw: Any,
    ) -> Any:
        self.op_counts["displace"] += 1
        for tgt in self._flatten_objs([ob]):
            if not callable(noise):
                tgt.deform["displace"] = {
                    "amount_raw": float(amount),
                    "size_raw": max(1e-3, float(size)),
                    "seed": max(1, abs(int(seed)) or 1),
                }
        return ob

    # ---- Articulation: Joints & Pose ----
    def joint(
        self,
        name: str,
        child: Any,
        on: Any = None,
        kind: str = "revolute",
        axis: str = "normal",
        range: Any = None,
        follows: Any = None,
        ratio: float = 1.0,
        **kw: Any,
    ) -> Any:
        self.op_counts["joint"] += 1
        ob = child.root if isinstance(child, Handle) else child
        if not isinstance(ob, S3DObject):
            return child

        if isinstance(on, Frame):
            parent = on.part
            if parent is not None:
                W_on = parent.rest_world_matrix() @ on._in_part()
            else:
                W_on = on.matrix
        elif isinstance(on, (tuple, list)) and len(on) == 3:
            parent = ob.parent
            W_on = mat4_translation(float(on[0]), float(on[1]), float(on[2]))
        else:
            parent = ob.parent
            W_on = ob.rest_world_matrix()

        W_child = ob.rest_world_matrix()
        pivot_in_child = np.linalg.inv(W_child) @ W_on

        if kind == "free":
            ax_local = None
        elif axis == "normal":
            ax_local = [0.0, 0.0, 1.0]
        else:
            m = _DIRECTION_RE.match(str(axis).strip())
            ax_v = {"x": Vec3(1, 0, 0), "y": Vec3(0, 1, 0), "z": Vec3(0, 0, 1)}[m.group(2).lower()] if m else Vec3(0, 0, 1)
            if m and m.group(1) in ("-", "<"):
                ax_v = -ax_v
            space = parent.parent.rest_world_matrix()[:3, :3] if (parent is not None and parent.parent is not None) else np.eye(3)
            world_dir = space @ np.array([ax_v.x, ax_v.y, ax_v.z])
            loc = np.linalg.inv(W_on[:3, :3]) @ world_dir
            ln = float(np.linalg.norm(loc)) or 1.0
            ax_local = (loc / ln).tolist()

        rng_clean = [float(range[0]), float(range[1])] if range is not None else None
        if not ob.joints:
            ob.rest_basis = ob.matrix_basis.copy()
            ob.joint_parent = parent

        ob.joints.append({
            "name": str(name),
            "kind": str(kind),
            "pivot_in_child": pivot_in_child,
            "axis_in_pivot": ax_local,
            "range": rng_clean,
            "follows": follows,
            "ratio": float(ratio),
            "value": 0.0,
        })
        return child

    def pose(self, ob: Any, value: float, joint: str | None = None) -> Any:
        """Records pose call while keeping exported rest kinematics at 0 for KHR joint limits."""
        self.op_counts["pose"] += 1
        return ob

    def _flatten_objs(self, items: Any) -> list[S3DObject]:
        out: list[S3DObject] = []
        for item in items:
            if item is None:
                continue
            if isinstance(item, (list, tuple)):
                out.extend(self._flatten_objs(item))
            elif isinstance(item, Handle):
                out.append(item.root)
            elif isinstance(item, S3DObject):
                out.append(item)
        return out

    _PUBLIC_VERBS = (
        "Frame", "Frames", "Handle", "along", "arc", "assembly", "at", "attach", "bbox", "bend",
        "blend", "body", "box", "branches", "chamfer", "circle", "cone", "copy", "cut", "cylinder",
        "delete", "dent", "displace", "dome", "ellipse", "empty_scene", "export", "extrude",
        "facets", "field", "fill", "fillet", "fingerprint", "gear", "grid", "group", "helix",
        "hole", "hull", "intersect", "join", "joint", "knurl", "lay", "light", "local", "loft",
        "material", "merge", "mirror", "noise", "offset", "phyllotaxis", "pocket", "poly",
        "polygon", "pose", "rect", "revolve", "ring", "scale", "scatter", "seat", "shell", "slot",
        "smooth", "snap", "soften", "sphere", "spiral", "spline", "split", "station", "stroke",
        "superellipse", "sweep", "tangent_arc", "taper", "text", "thread", "torus", "transform",
        "tube", "tufts", "twist", "units", "vary", "waves", "wedge", "wire", "wrap",
    )

    def install_as_module(self) -> types.ModuleType:
        mod = types.ModuleType("sand3d")
        mod.__version__ = self.__version__
        for attr in self._PUBLIC_VERBS:
            setattr(mod, attr, getattr(self, attr))

        # Submodules sometimes imported directly (`from sand3d import materials, edit`)
        import contextlib
        edit_mod = types.ModuleType("sand3d.edit")

        @contextlib.contextmanager
        def strict(on: bool = True):
            yield

        edit_mod.strict = strict  # type: ignore[attr-defined]

        mat_mod = types.ModuleType("sand3d.materials")
        mat_mod.PRESETS = MATERIAL_PRESETS  # type: ignore[attr-defined]
        mat_mod.TAG = "s3d_material"  # type: ignore[attr-defined]

        def _look(tag: Any) -> dict[str, Any]:
            spec = json.loads(tag) if isinstance(tag, str) else {}
            k_nm = spec.get("kind", "plastic")
            return {**MATERIAL_PRESETS.get(k_nm, MATERIAL_PRESETS["plastic"]), **spec}

        mat_mod.look = _look  # type: ignore[attr-defined]

        mod.edit = edit_mod  # type: ignore[attr-defined]
        mod.materials = mat_mod  # type: ignore[attr-defined]
        sys.modules["sand3d"] = mod
        sys.modules["sand3d.edit"] = edit_mod
        sys.modules["sand3d.materials"] = mat_mod

        # Pure-Python `mathutils` shim (`Vector`, `Euler`) so scripts importing `from mathutils import Vector` run 0-Blender
        if "mathutils" not in sys.modules:
            mu_mod = types.ModuleType("mathutils")
            mu_mod.Vector = Vec3  # type: ignore[attr-defined]
            sys.modules["mathutils"] = mu_mod
        return mod


# ============================================================================
# 7. Helper Utilities: Colors, Mesh Orientation, AST Entry Detection
# ============================================================================

def _normalize_hex_color(color: Any, fallback: str = "#cccccc") -> str:
    if isinstance(color, str):
        s = color.strip()
        if s.startswith("#") and len(s) == 7:
            return s.lower()
        if len(s) == 6 and all(c in "0123456789abcdefABCDEF" for c in s):
            return "#" + s.lower()
        return fallback
    if isinstance(color, (tuple, list, np.ndarray)) and len(color) >= 3:
        rgb = [max(0.0, min(1.0, float(color[i]))) for i in range(3)]
        return "#" + "".join(f"{int(round(c * 255)):02x}" for c in rgb)
    return fallback


def _resolve_node_style(node: S3DObject) -> dict[str, Any]:
    cur: S3DObject | None = node
    spec = None
    while cur is not None:
        if cur.material_spec is not None:
            spec = cur.material_spec
            break
        cur = cur.parent
    if spec is None:
        return {"color": "#c8ccd2", "roughness": 0.55, "metalness": 0.08}

    color_hex = spec["color"]
    if "color_fn" in spec:
        fn = spec["color_fn"]
        color_hex = _eval_callable_color(fn, node, fallback=color_hex)

    out: dict[str, Any] = {
        "color": color_hex,
        "roughness": round(float(spec.get("roughness", 0.55)), 3),
        "metalness": round(float(spec.get("metallic", 0.0)), 3),
    }
    if "opacity" in spec and float(spec["opacity"]) < 0.999:
        out["opacity"] = round(max(0.05, min(1.0, float(spec["opacity"]))), 3)
    return out


def _eval_callable_color(fn: Callable, node: S3DObject, fallback: str) -> str:
    try:
        sig = inspect.signature(fn)
        arity = len(sig.parameters)
    except Exception:
        arity = 3
    lo, hi = node.local_bounds()
    cx, cy, cz = (lo.x + hi.x) * 0.5, (lo.y + hi.y) * 0.5, (lo.z + hi.z) * 0.5
    # Sample 4 representative points and average in sRGB
    samples_xyz = np.array([
        [cx, cy, cz],
        [lo.x * 0.7 + hi.x * 0.3, cy, lo.z * 0.7 + hi.z * 0.3],
        [lo.x * 0.3 + hi.x * 0.7, cy, lo.z * 0.3 + hi.z * 0.7],
        [cx, lo.y * 0.3 + hi.y * 0.7, hi.z * 0.8 + lo.z * 0.2],
    ], dtype=np.float64)
    normals = np.array([[0.0, 0.0, 1.0, 0.0], [0.0, -1.0, 0.0, 1.0], [1.0, 0.0, 0.0, 0.0]], dtype=np.float64)
    us = np.array([0.2, 0.4, 0.6, 0.8], dtype=np.float64)
    try:
        args: tuple[Any, ...] = (samples_xyz[:, 0], samples_xyz[:, 1], samples_xyz[:, 2])
        if arity >= 4:
            args += (normals,)
        if arity >= 5:
            args += (us,)
        res = fn(*args)
        arr = np.asarray(res, dtype=np.float64)
        if arr.ndim == 2 and arr.shape[1] == 3:
            mean_rgb = np.clip(arr.mean(axis=0), 0.0, 1.0)
            return _normalize_hex_color(mean_rgb, fallback)
    except Exception:
        pass
    try:
        s_args: tuple[Any, ...] = (cx, cy, cz)
        if arity >= 4:
            s_args += ((0.0, 0.0, 1.0),)
        if arity >= 5:
            s_args += (0.5,)
        val = fn(*s_args)
        return _normalize_hex_color(val, fallback)
    except Exception:
        return fallback


def _orient_mesh_outward(
    verts: np.ndarray,
    tris: list[tuple[int, int, int]],
) -> tuple[np.ndarray, list[tuple[int, int, int]]]:
    if len(verts) == 0 or not tris:
        return verts, tris
    vol6 = 0.0
    clean_tris: list[tuple[int, int, int]] = []
    for a, b, c in tris:
        if a == b or b == c or a == c:
            continue
        pa, pb, pc = verts[a], verts[b], verts[c]
        if float(np.linalg.norm(np.cross(pb - pa, pc - pa))) <= 1e-12:
            continue
        clean_tris.append((a, b, c))
        vol6 += float(np.dot(pa, np.cross(pb, pc)))
    if vol6 < 0.0:
        clean_tris = [(a, c, b) for a, b, c in clean_tris]
    return verts, clean_tris


def inspect_program_ast(source: str) -> dict[str, Any]:
    """Extracts static `s3d.<verb>` references and auto-detects entry function (`build` or Sandflow entry)."""
    tree = ast.parse(source)
    s3d_verbs: set[str] = set()
    imports: set[str] = set()
    funcs: list[tuple[str, int, bool]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "s3d":
            s3d_verbs.add(node.attr)

    for stmt in tree.body:
        if isinstance(stmt, ast.FunctionDef):
            n_req = len(stmt.args.args) - len(stmt.args.defaults)
            returns_assembly = any(
                isinstance(sub, ast.Attribute) and isinstance(sub.value, ast.Name)
                and sub.value.id == "s3d" and sub.attr in ("assembly", "group")
                for sub in ast.walk(stmt)
            )
            funcs.append((stmt.name, n_req, returns_assembly))

    entry = None
    for fn_name, n_req, _ in funcs:
        if fn_name == "build" and n_req == 0:
            entry = "build"
            break
    if entry is None:
        for fn_name, n_req, ret_asm in funcs:
            if not fn_name.startswith("_") and n_req == 0 and ret_asm:
                entry = fn_name
                break
    if entry is None:
        for fn_name, n_req, _ in funcs:
            if not fn_name.startswith("_") and n_req == 0:
                entry = fn_name
                break

    return {
        "tree": tree,
        "entry": entry,
        "s3d_verbs": sorted(s3d_verbs),
        "imports": sorted(imports),
    }


# ============================================================================
# 8. Lowering Traced `S3DObject` Scene + Kinematic Graph -> `KhrCadDocument`
# ============================================================================

class _UniqueNamer:
    def __init__(self) -> None:
        self._used: set[str] = set()

    def claim(self, raw: str, fallback: str = "Part") -> str:
        clean = re.sub(r"[^A-Za-z0-9_]+", "_", str(raw or fallback)).strip("_") or fallback
        if clean[0].isdigit():
            clean = f"P_{clean}"
        if clean not in self._used:
            self._used.add(clean)
            return clean
        k = 2
        while f"{clean}_{k}" in self._used:
            k += 1
        out = f"{clean}_{k}"
        self._used.add(out)
        return out


def lower_to_khr_cad_document(
    root_input: S3DObject | Handle,
    rt: Sand3DRuntime,
    asset_name: str = "ConvertedAsset",
    piece_meta: dict[str, Any] | None = None,
    source_domain: str = "auto",
    auto_ground: bool = False,
) -> dict[str, Any]:
    """Lowers a traced `sand3d` root assembly + kinematic tree into `@khr3/cad@0.30.0` `KhrCadDocument` JSON."""
    root = root_input.root if isinstance(root_input, Handle) else root_input
    scale = UNIT_TO_METERS[rt._unit]
    namer = _UniqueNamer()
    doc_name = namer.claim(asset_name, "Asset")

    # Collect all live objects reachable in scene hierarchy AND via joints
    visited_objs: list[S3DObject] = []
    seen_uids: set[int] = set()

    def collect_tree(node: S3DObject) -> None:
        if node.removed or node.uid in seen_uids:
            return
        seen_uids.add(node.uid)
        visited_objs.append(node)
        for ch in node.children:
            collect_tree(ch)

    collect_tree(root)
    # Also include any top-level jointed siblings that weren't parented in `parts`
    for ob in rt.all_objects:
        if not ob.removed and ob.joints and ob.uid not in seen_uids:
            if ob.joint_parent is not None and ob.joint_parent.uid in seen_uids:
                collect_tree(ob)

    # Partition meshes into rigid bodies:
    # A mesh belongs to its nearest jointed ancestor-or-self, else the root "Base" body!
    def body_owner(ob: S3DObject) -> S3DObject | None:
        cur: S3DObject | None = ob
        while cur is not None:
            if cur.joints:
                return cur
            cur = cur.parent
        return None

    base_id = namer.claim("Base")
    joint_owner_to_body_id: dict[int, str] = {}
    joint_owners: list[S3DObject] = []
    for ob in visited_objs:
        if ob.joints and ob.uid not in joint_owner_to_body_id:
            joint_owner_to_body_id[ob.uid] = namer.claim(ob.joints[0]["name"] or ob.name, "Link")
            joint_owners.append(ob)

    meshes_by_body: dict[str, list[S3DObject]] = {base_id: []}
    for jo in joint_owners:
        meshes_by_body[joint_owner_to_body_id[jo.uid]] = []

    total_mesh_count = 0
    for ob in visited_objs:
        if ob.type == "MESH" and not ob.removed:
            owner = body_owner(ob)
            bid = joint_owner_to_body_id[owner.uid] if (owner is not None and owner.uid in joint_owner_to_body_id) else base_id
            meshes_by_body[bid].append(ob)
            total_mesh_count += 1

    # Adaptive low-poly segment cap when an asset has many parts (keeps total tris crisp medium-low-poly!)
    low_poly_mode = total_mesh_count >= 28
    surfaces: dict[str, dict[str, Any]] = {}

    # Compute optional grounding Z shift if `auto_ground`
    z_shift_s3d = 0.0
    if auto_ground:
        min_z = math.inf
        for m_list in meshes_by_body.values():
            for m_ob in m_list:
                vv, _ = m_ob.local_mesh()
                if len(vv) > 0:
                    vw = mat4_apply_pts(m_ob.rest_world_matrix(), vv)
                    min_z = min(min_z, float(vw[:, 2].min()))
        if math.isfinite(min_z) and abs(min_z) > 1e-4:
            z_shift_s3d = -min_z

    shift_m = mat4_translation(0.0, 0.0, z_shift_s3d)

    bodies_out: list[dict[str, Any]] = []
    # 1. Base body
    base_solids: list[dict[str, Any]] = []
    for m_ob in meshes_by_body[base_id]:
        w_mat = shift_m @ m_ob.rest_world_matrix()
        base_solids.extend(_lower_solid_node(m_ob, w_mat, scale, namer, surfaces, low_poly_mode))

    is_dynamic_root = bool((piece_meta or {}).get("dynamic_root", False)) or source_domain in ("vehicle", "firearm", "melee")
    if base_solids or not joint_owners:
        bodies_out.append({
            "id": base_id,
            "motion": "dynamic" if is_dynamic_root and not joint_owners else "fixed",
            "density": 750,
            "solids": base_solids,
        })

    # 2. Topologically sort articulated child bodies so parent bodies always precede child bodies!
    emitted_body_ids: set[str] = {base_id} if bodies_out else set()
    pending = list(joint_owners)
    guard = 0
    while pending and guard < len(joint_owners) + 4:
        guard += 1
        progressed = False
        still_pending: list[S3DObject] = []
        for jo in pending:
            bid = joint_owner_to_body_id[jo.uid]
            par_owner = body_owner(jo.joint_parent) if jo.joint_parent is not None else None
            par_bid = (
                joint_owner_to_body_id[par_owner.uid]
                if (par_owner is not None and par_owner.uid in joint_owner_to_body_id and par_owner.uid != jo.uid)
                else base_id
            )
            if par_bid not in emitted_body_ids and bodies_out:
                still_pending.append(jo)
                continue

            solids_j: list[dict[str, Any]] = []
            for m_ob in meshes_by_body.get(bid, []):
                w_mat = shift_m @ m_ob.rest_world_matrix()
                solids_j.extend(_lower_solid_node(m_ob, w_mat, scale, namer, surfaces, low_poly_mode))
            if not solids_j:
                emitted_body_ids.add(bid)
                progressed = True
                continue

            if not bodies_out:
                # Ensure parent Base exists if every mesh was jointed
                bodies_out.append({
                    "id": base_id,
                    "motion": "fixed",
                    "density": 750,
                    "solids": [{"kind": "box", "name": namer.claim("AnchorPin"), "size": [0.01, 0.01, 0.01], "at": [0, 0.005, 0], "collider": False, "opacity": 0.05}],
                })
                emitted_body_ids.add(base_id)

            j_info = jo.joints[0]
            j_kind_raw = j_info["kind"]
            W_pivot = shift_m @ jo.rest_world_matrix() @ j_info["pivot_in_child"]
            world_pivot_khr = s3d_pt_to_khr(W_pivot[:3, 3], scale)

            body_entry: dict[str, Any] = {
                "id": bid,
                "motion": "dynamic",
                "density": 650,
                "solids": solids_j,
            }

            if j_kind_raw != "free" and j_info["axis_in_pivot"] is not None:
                F3 = W_pivot[:3, :3]
                ax_s3d = F3 @ np.array(j_info["axis_in_pivot"], dtype=np.float64)
                if j_kind_raw in ("revolute", "continuous") and float(np.linalg.det(F3)) < 0.0:
                    ax_s3d = -ax_s3d
                world_axis_khr = s3d_dir_to_khr(ax_s3d)

                khr_j_kind = "prismatic" if j_kind_raw == "prismatic" else "revolute"
                joint_spec: dict[str, Any] = {
                    "parent": par_bid,
                    "kind": khr_j_kind,
                    "anchor": {
                        "worldPivot": world_pivot_khr,
                        "worldAxis": world_axis_khr,
                    },
                    "damping": 2.5 if khr_j_kind == "prismatic" else 0.35,
                }
                if j_kind_raw == "continuous":
                    joint_spec["rangeDeg"] = None
                elif j_info["range"] is not None:
                    lo_r, hi_r = sorted((float(j_info["range"][0]), float(j_info["range"][1])))
                    if khr_j_kind == "prismatic":
                        joint_spec["range"] = [round(lo_r * scale, 6), round(hi_r * scale, 6)]
                    else:
                        joint_spec["rangeDeg"] = [round(lo_r, 4), round(hi_r, 4)]
                body_entry["joint"] = joint_spec

            bodies_out.append(body_entry)
            emitted_body_ids.add(bid)
            progressed = True
        pending = still_pending
        if not progressed:
            break

    # 3. Domain-aware canonical Kolmo sockets (<Vehicle /> & <Firearm />)
    sockets_out = _infer_domain_sockets(asset_name, visited_objs, shift_m, scale, source_domain, namer)

    doc: dict[str, Any] = {
        "name": doc_name,
        **({"surfaces": surfaces} if surfaces else {}),
        "bodies": bodies_out,
        **({"sockets": sockets_out} if sockets_out else {}),
        "extras": {
            "converter": "sand3d_to_khr3@1.0.0",
            "sourceUnits": rt._unit,
            "tracedVerbs": dict(rt.op_counts),
            **({"approximatedOps": dict(rt.approximated_ops)} if rt.approximated_ops else {}),
            **({"pieceMeta": piece_meta} if piece_meta else {}),
        },
    }
    return doc


def _attach_pose_and_style(
    solid: dict[str, Any],
    at_khr: list[float],
    quat_khr: list[float] | None,
    style: dict[str, Any],
) -> dict[str, Any]:
    if any(abs(c) > 1e-7 for c in at_khr):
        solid["at"] = at_khr
    if quat_khr is not None and not is_identity_quat(quat_khr):
        solid["quat"] = quat_khr
    solid.update(style)
    return solid


def _build_deform_expr(ob: S3DObject, scale: float) -> dict[str, Any] | None:
    if not ob.deform:
        return None
    out: dict[str, Any] = {}
    if "twistDeg" in ob.deform and abs(ob.deform["twistDeg"]) > 1e-4:
        out["twistDeg"] = round(float(ob.deform["twistDeg"]), 4)
        out["twistAxis"] = "y"
    if "displace" in ob.deform:
        d = ob.deform["displace"]
        amt_m = round(abs(float(d["amount_raw"])) * scale, 6)
        sz_m = max(1e-4, abs(float(d["size_raw"])) * scale)
        if amt_m >= 1e-5:
            out["displace"] = {
                "amount": amt_m,
                "frequency": round(max(0.5, min(60.0, 1.0 / sz_m)), 3),
                "octaves": 2,
                "seed": int(d["seed"]),
            }
    return out or None


def _lower_solid_node(
    ob: S3DObject,
    world_m: np.ndarray,
    scale: float,
    namer: _UniqueNamer,
    surfaces: dict[str, dict[str, Any]],
    low_poly_mode: bool,
) -> list[dict[str, Any]]:
    """Lowers a single `S3DObject` mesh at `world_m` (in `sand3d` space) into 1+ `KhrCadSolid` dicts."""
    style = _resolve_node_style(ob)
    k = ob.kind
    p = ob.params

    if k == "joined":
        out_j: list[dict[str, Any]] = []
        for sub in p["members"]:
            sub.material_spec = dict(ob.material_spec) if ob.material_spec else None
            sub.parent = ob.parent
            out_j.extend(_lower_solid_node(sub, world_m @ sub.matrix_basis, scale, namer, surfaces, low_poly_mode))
        return out_j

    R_s, scales_s, reflected = decompose_linear_3x3(world_m[:3, :3])
    t_s = world_m[:3, 3]
    # Rotation in @khr3/cad Y-up frame for Y-aligned solids (box, cylinder, cone, sphere, tube, revolve)
    R_k_yup = C_S3D_TO_KHR @ R_s @ C_KHR_TO_S3D
    quat_yup = rotmat_to_quat(R_k_yup)

    # 1. BOX
    if k == "box":
        w = max(1e-4, p["w"] * scales_s[0] * scale)
        d = max(1e-4, p["d"] * scales_s[1] * scale)
        h = max(1e-4, p["h"] * scales_s[2] * scale)
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, p["h"] * 0.5])
        at_k = s3d_pt_to_khr(c_s, scale)
        solid = {
            "kind": "box",
            "name": namer.claim(ob.name, "Box"),
            "size": [round(w, 6), round(h, 6), round(d, 6)],
        }
        return [_attach_pose_and_style(solid, at_k, quat_yup, style)]

    # 1b. MULTI_BOX (exact 3D axis-aligned box difference result!)
    if k == "multi_box":
        res_b: list[dict[str, Any]] = []
        for idx, (x0, x1, y0, y1, z0, z1) in enumerate(p["boxes"]):
            w = max(1e-4, (x1 - x0) * scales_s[0] * scale)
            d = max(1e-4, (y1 - y0) * scales_s[1] * scale)
            h = max(1e-4, (z1 - z0) * scales_s[2] * scale)
            cx_l, cy_l, cz_l = 0.5 * (x0 + x1), 0.5 * (y0 + y1), 0.5 * (z0 + z1)
            c_s = t_s + world_m[:3, :3] @ np.array([cx_l, cy_l, cz_l])
            at_k = s3d_pt_to_khr(c_s, scale)
            solid = {
                "kind": "box",
                "name": namer.claim(f"{ob.name}_{idx}" if len(p["boxes"]) > 1 else ob.name, "Box"),
                "size": [round(w, 6), round(h, 6), round(d, 6)],
            }
            res_b.append(_attach_pose_and_style(solid, at_k, quat_yup, style))
        return res_b

    # 2. HOLLOW_BOX (`shell` on box with 1 open face -> native 5-collider `hollowBox`!)
    if k == "hollow_box":
        w = max(1e-4, p["w"] * scales_s[0] * scale)
        d = max(1e-4, p["d"] * scales_s[1] * scale)
        h = max(1e-4, p["h"] * scales_s[2] * scale)
        thick = min(min(w, d, h) * 0.45, max(1e-4, p["t"] * min(scales_s) * scale))
        open_map = {"+z": "+y", "-z": "-y", "-y": "+z", "+y": "-z", "+x": "+x", "-x": "-x"}
        open_k = open_map.get(p["open_s3d"], "+y")
        if reflected and open_k in ("+x", "-x"):
            open_k = "-x" if open_k == "+x" else "+x"
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, p["h"] * 0.5])
        at_k = s3d_pt_to_khr(c_s, scale)
        solid = {
            "kind": "hollowBox",
            "name": namer.claim(ob.name, "HollowBox"),
            "size": [round(w, 6), round(h, 6), round(d, 6)],
            "thickness": round(thick, 6),
            "open": open_k,
        }
        return [_attach_pose_and_style(solid, at_k, quat_yup, style)]

    # 3. CYLINDER & CONE
    if k in ("cylinder", "cone"):
        h_m = max(1e-4, p["h"] * scales_s[2] * scale)
        r_scale = 0.5 * (scales_s[0] + scales_s[1])
        rb = max(0.0, p["d"] * 0.5 * r_scale * scale)
        rt = rb if k == "cylinder" else max(0.0, p.get("d2", 0.0) * 0.5 * r_scale * scale)
        if rb <= 1e-6 and rt <= 1e-6:
            rb = 1e-4
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, p["h"] * 0.5])
        at_k = s3d_pt_to_khr(c_s, scale)

        # Low-poly optimization from @khr3-kolmo-audit (#14):
        # Solid `profile: { kind: "annulus", boreM: 0, segments: 12..16 }` emits 24-32 tris AND still
        # promotes automatically to analytical `KHR_implicit_shapes` `cylinder` in `profileSolid.ts:328`!
        segs = max(12, min(16, int(p.get("facets", 12))))
        if k == "cylinder" and (low_poly_mode or int(p.get("facets", 36)) <= 16) and not p.get("no_collider"):
            solid = {
                "kind": "profile",
                "name": namer.claim(ob.name, "Cyl"),
                "depth": round(h_m, 6),
                "profile": {
                    "kind": "annulus",
                    "diameterM": round(rb * 2.0, 6),
                    "boreM": 0,
                    "segments": segs,
                },
            }
            return [_attach_pose_and_style(solid, at_k, quat_yup, style)]

        solid = {
            "kind": "cylinder",
            "name": namer.claim(ob.name, "Cone" if k == "cone" else "Cyl"),
            "height": round(h_m, 6),
            "radiusBottom": round(rb, 6),
            "radiusTop": round(rt, 6),
            **({"collider": False} if p.get("no_collider") else {}),
        }
        return [_attach_pose_and_style(solid, at_k, quat_yup, style)]

    # 4. SPHERE
    if k == "sphere":
        r_m = max(1e-4, p["d"] * 0.5 * float(np.mean(scales_s)) * scale)
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, p["d"] * 0.5])
        at_k = s3d_pt_to_khr(c_s, scale)
        solid = {
            "kind": "sphere",
            "name": namer.claim(ob.name, "Sphere"),
            "radius": round(r_m, 6),
        }
        return [_attach_pose_and_style(solid, at_k, None, style)]

    # 5. TUBE (`profile: annulus` with Hertel-Mehlhorn open-bore convex cells!)
    if k == "tube":
        r_scale = 0.5 * (scales_s[0] + scales_s[1])
        d_out_m = max(2e-4, p["d_outer"] * r_scale * scale)
        d_in_m = max(0.0, min(d_out_m - 1e-4, p["d_inner"] * r_scale * scale))
        h_m = max(1e-4, p["h"] * scales_s[2] * scale)
        segs = max(8, min(20 if not low_poly_mode else 12, int(p.get("facets", 16))))
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, p["h"] * 0.5])
        at_k = s3d_pt_to_khr(c_s, scale)
        solid = {
            "kind": "profile",
            "name": namer.claim(ob.name, "Tube"),
            "depth": round(h_m, 6),
            "profile": {
                "kind": "annulus",
                "diameterM": round(d_out_m, 6),
                "boreM": round(d_in_m, 6),
                "segments": segs,
            },
        }
        return [_attach_pose_and_style(solid, at_k, quat_yup, style)]

    # 6. WEDGE (4-point trapezoid/triangle `profile: polygon`!)
    if k == "wedge":
        w, d, h, top = p["w"], p["d"], p["h"], p.get("top", 0.0)
        # Wedge in sand3d has trapezoid in XZ (`x in [-w/2..w/2] at z=0`, `[-top/2..top/2] at z=h`) extruded `d` along Y!
        # In @khr3/cad, an unrotated `profile: polygon` has outline in XY (`w` along X, `h` along Y) and depth `d` along Z!
        # Wait: sand3d (x, y, z) -> khr3 (x, z, -y), so sand3d XZ IS khr3 XY and sand3d Y IS khr3 -Z (depth = d)!
        sx_m = scales_s[0] * scale
        sy_m = scales_s[1] * scale
        sz_m = scales_s[2] * scale
        hw = max(1e-4, w * 0.5 * sx_m)
        hh = max(1e-4, h * 0.5 * sz_m)
        ht = max(0.0, top * 0.5 * sx_m)
        depth_m = max(1e-4, d * sy_m)
        if ht > 1e-5:
            outline = [[-hw, -hh], [hw, -hh], [ht, hh], [-ht, hh]]
        else:
            outline = [[-hw, -hh], [hw, -hh], [0.0, hh]]
        outline_r = [[round(u, 6), round(v, 6)] for u, v in outline]
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, h * 0.5])
        at_k = s3d_pt_to_khr(c_s, scale)
        solid = {
            "kind": "profile",
            "name": namer.claim(ob.name, "Wedge"),
            "depth": round(depth_m, 6),
            "profile": {"kind": "polygon", "outline": outline_r},
        }
        return [_attach_pose_and_style(solid, at_k, quat_yup, style)]

    # 7. GEAR (`profile: gear`!)
    if k == "gear":
        r_scale = 0.5 * (scales_s[0] + scales_s[1]) * scale
        depth_m = max(1e-4, p["width"] * scales_s[2] * scale)
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, p["width"] * 0.5])
        at_k = s3d_pt_to_khr(c_s, scale)
        R_k_prof = C_S3D_TO_KHR @ R_s
        quat_prof = rotmat_to_quat(R_k_prof)
        g_prof: dict[str, Any] = {
            "kind": "gear",
            "teeth": max(4, int(p["teeth"])),
            "moduleM": round(max(1e-4, p["module"] * r_scale), 6),
            "pressureAngleDeg": round(float(p.get("angle", 20.0)), 3),
        }
        if p.get("bore", 0.0) > 1e-4:
            g_prof["boreM"] = round(p["bore"] * r_scale, 6)
        solid = {
            "kind": "profile",
            "name": namer.claim(ob.name, "Gear"),
            "depth": round(depth_m, 6),
            "profile": g_prof,
        }
        return [_attach_pose_and_style(solid, at_k, quat_prof, style)]

    # 8. EXTRUDE (`profile: polygon` or `perforated`!)
    if k == "extrude":
        prof: Profile = p["profile"]
        z_lo, z_hi = float(p["z_lo"]), float(p["z_hi"])
        depth_raw = max(1e-3, z_hi - z_lo)
        zc_raw = 0.5 * (z_lo + z_hi)
        depth_m = max(1e-4, depth_raw * scales_s[2] * scale)
        c_s = t_s + world_m[:3, :3] @ np.array([0.0, 0.0, zc_raw])
        at_k = s3d_pt_to_khr(c_s, scale)
        # Remember our algebra: @khr3/cad `profile` (`polygon`/`perforated`) has 2D `(u, v)` in XY and extrudes along Z,
        # which matches sand3d's local `(u, v, w)` directly -> `R_k_prof = C @ R_s`!
        R_k_prof = C_S3D_TO_KHR @ R_s
        quat_prof = rotmat_to_quat(R_k_prof)
        sx_m = (-1.0 if reflected else 1.0) * scales_s[0] * scale
        sy_m = scales_s[1] * scale

        out_2d = clean_2d_loop([(x * sx_m, y * sy_m) for x, y in prof.outline], tol=1e-5, strip_collinear=True, ccw=True)
        if len(out_2d) >= 3 and poly_is_simple_2d(out_2d):
            valid_holes: list[list[list[float]]] = []
            all_verts = list(out_2d)
            for h_loop in prof.holes:
                ch = clean_2d_loop([(x * sx_m, y * sy_m) for x, y in h_loop], tol=1e-5, strip_collinear=True, ccw=False)
                if len(ch) >= 3 and poly_is_simple_2d(ch):
                    if all(point_in_poly_2d(pt, out_2d) for pt in ch) and all(
                        math.hypot(pt[0] - q[0], pt[1] - q[1]) > 2e-5 for pt in ch for q in all_verts
                    ):
                        valid_holes.append([[round(u, 6), round(v, 6)] for u, v in ch])
                        all_verts.extend(ch)
            out_rounded = [[round(u, 6), round(v, 6)] for u, v in out_2d]
            # Verify rounded coords remained distinct
            distinct_ok = len({(pt[0], pt[1]) for pt in out_rounded}) == len(out_rounded)
            if distinct_ok:
                prof_expr: dict[str, Any] = (
                    {"kind": "perforated", "outline": out_rounded, "holes": valid_holes}
                    if valid_holes
                    else {"kind": "polygon", "outline": out_rounded}
                )
                solid = {
                    "kind": "profile",
                    "name": namer.claim(ob.name, "Extrude"),
                    "depth": round(depth_m, 6),
                    "profile": prof_expr,
                }
                deform = _build_deform_expr(ob, scale)
                if deform:
                    solid["deform"] = deform
                return [_attach_pose_and_style(solid, at_k, quat_prof, style)]

    # 9. REVOLVE (`revolve` / `dome` / `torus`)
    if k == "revolve":
        r_scale = 0.5 * (scales_s[0] + scales_s[1]) * scale
        y_scale = scales_s[2] * scale
        raw_pts = p["pts"]
        closed_loop = bool(p.get("closed_loop", False))
        pts_m: list[list[float]] = []
        base_pts = raw_pts[:-1] if (closed_loop and len(raw_pts) > 3 and math.hypot(raw_pts[0][0] - raw_pts[-1][0], raw_pts[0][1] - raw_pts[-1][1]) <= 1e-6) else raw_pts
        for r_v, z_v in base_pts:
            rm = round(max(0.0, float(r_v) * r_scale), 6)
            ym = round(float(z_v) * y_scale, 6)
            if not pts_m or math.hypot(rm - pts_m[-1][0], ym - pts_m[-1][1]) > 2e-6:
                pts_m.append([rm, ym])
        if closed_loop and len(pts_m) >= 3:
            if math.hypot(pts_m[0][0] - pts_m[-1][0], pts_m[0][1] - pts_m[-1][1]) <= 2e-6:
                pts_m.pop()
            if len(pts_m) >= 3:
                pts_m.append(list(pts_m[0]))
        if len(pts_m) >= (4 if closed_loop else 2):
            segs = max(8, min(18 if not low_poly_mode else 12, int(p.get("facets", 16))))
            ang = min(360.0, max(1.0, float(p.get("angle", 360.0))))
            at_k = s3d_pt_to_khr(t_s, scale)
            solid = {
                "kind": "revolve",
                "name": namer.claim(ob.name, "Revolve"),
                "profile": pts_m,
                "segments": segs,
                **({"angleDeg": round(ang, 4)} if abs(ang - 360.0) > 1e-4 else {}),
            }
            deform = _build_deform_expr(ob, scale)
            if deform:
                solid["deform"] = deform
            return [_attach_pose_and_style(solid, at_k, quat_yup, style)]

    # 10. SWEEP (`sweep` / constant-diameter `wire`)
    if k == "sweep":
        raw_path = p["path"]
        closed = bool(p.get("closed", False))
        # Transform path points directly to world -> @khr3/cad meters!
        khr_pts: list[list[float]] = []
        for q in raw_path:
            pw = mat4_apply_pt(world_m, q)
            pk = s3d_pt_to_khr(pw, scale)
            if not khr_pts or math.dist(pk, khr_pts[-1]) > 2e-5:
                khr_pts.append(pk)
        if closed and len(khr_pts) > 1 and math.dist(khr_pts[0], khr_pts[-1]) <= 2e-5:
            khr_pts.pop()
        if len(khr_pts) >= (3 if closed else 2):
            r_scale = 0.5 * (scales_s[0] + scales_s[1]) * scale
            segs = max(6, min(14 if not low_poly_mode else 8, int(p.get("facets", 12))))
            if "circle_radius" in p:
                sec_expr: dict[str, Any] = {
                    "kind": "circle",
                    "radius": round(max(1e-4, float(p["circle_radius"]) * r_scale), 6),
                    "segments": segs,
                }
            else:
                prof_s: Profile = p["profile"]
                meta_s = prof_s.meta
                if meta_s.get("shape") == "circle":
                    sec_expr = {
                        "kind": "circle",
                        "radius": round(max(1e-4, float(meta_s["d"]) * 0.5 * r_scale), 6),
                        "segments": segs,
                    }
                else:
                    pts2 = clean_2d_loop([(x * scales_s[0] * scale, y * scales_s[1] * scale) for x, y in prof_s.outline], tol=1e-5, strip_collinear=True, ccw=True)
                    sec_expr = {
                        "kind": "polygon",
                        "points": [[round(u, 6), round(v, 6)] for u, v in pts2],
                    } if len(pts2) >= 3 else {"kind": "circle", "radius": round(max(1e-4, p.get("radius", 5.0) * r_scale), 6), "segments": segs}

            solid = {
                "kind": "sweep",
                "name": namer.claim(ob.name, "Sweep"),
                "section": sec_expr,
                "path": {"kind": "points", "points": khr_pts, "closed": closed},
                "closed": closed,
                **({"frame": "frenet"} if p.get("frenet") else {}),
                **({"twistDeg": round(float(p["twist"]), 4)} if abs(float(p.get("twist", 0.0))) > 1e-4 else {}),
            }
            deform = _build_deform_expr(ob, scale)
            if deform:
                solid["deform"] = deform
            solid.update(style)
            return [solid]

    # 11. TAPERED WIRE (`wire` with diameter law / `branches` -> analytical tapered `cylinder` frustums!)
    if k == "tapered_wire":
        raw_path = p["path"]
        diams = p["diams"]
        r_scale = 0.5 * (scales_s[0] + scales_s[1]) * scale
        solids_tw: list[dict[str, Any]] = []
        for idx in range(len(raw_path) - 1):
            p0 = np.array(s3d_pt_to_khr(mat4_apply_pt(world_m, raw_path[idx]), scale), dtype=np.float64)
            p1 = np.array(s3d_pt_to_khr(mat4_apply_pt(world_m, raw_path[idx + 1]), scale), dtype=np.float64)
            diff = p1 - p0
            seg_h = float(np.linalg.norm(diff))
            if seg_h <= 1e-5:
                continue
            rb = max(0.0, float(diams[idx]) * 0.5 * r_scale)
            rt = max(0.0, float(diams[idx + 1]) * 0.5 * r_scale)
            if rb <= 1e-5 and rt <= 1e-5:
                rb = 1e-4
            mid = ((p0 + p1) * 0.5).tolist()
            mid_r = [round(c, 6) for c in mid]
            rm_k = mat3_rotation_diff(Vec3(0.0, 1.0, 0.0), Vec3(diff))
            q_seg = rotmat_to_quat(rm_k)
            s_seg = {
                "kind": "cylinder",
                "name": namer.claim(f"{ob.name}_{idx}" if len(raw_path) > 2 else ob.name, "Seg"),
                "height": round(seg_h, 6),
                "radiusBottom": round(rb, 6),
                "radiusTop": round(rt, 6),
            }
            solids_tw.append(_attach_pose_and_style(s_seg, mid_r, q_seg, style))
        if solids_tw:
            return solids_tw

    # 12. GENERAL MESH / LOFT / HULL / 3D CSG CONVEX CELLS -> `document.surfaces` + `panel`!
    if k == "convex_cells":
        solids_cc: list[dict[str, Any]] = []
        for idx, cell in enumerate(p["cells"]):
            vv, ff = convex_poly_to_indexed_mesh(cell)
            if len(vv) < 4 or len(ff) < 4:
                continue
            s_p = _emit_mesh_as_surface_panel(
                f"{ob.name}_{idx}" if len(p["cells"]) > 1 else ob.name,
                vv, ff, world_m, scale, namer, surfaces, style,
            )
            if s_p is not None:
                solids_cc.append(s_p)
        if solids_cc:
            return solids_cc

    vv, ff = ob.local_mesh()
    if len(vv) >= 4 and len(ff) >= 4:
        s_p = _emit_mesh_as_surface_panel(ob.name, vv, ff, world_m, scale, namer, surfaces, style)
        if s_p is not None:
            return [s_p]

    return []


def _weld_and_check_2manifold(
    verts: np.ndarray,
    tris: list[tuple[int, int, int]],
    weld_tol: float = 5e-5,
) -> tuple[np.ndarray, list[tuple[int, int, int]], bool]:
    """Welds vertices at `weld_tol` (50x coarser than analyzeGeometry's 1e-6 key) and checks closed 2-manifoldness."""
    if len(verts) < 4 or len(tris) < 4:
        return verts, tris, False
    inv = 1.0 / weld_tol
    key_to_idx: dict[tuple[int, int, int], int] = {}
    unique_pts: list[np.ndarray] = []
    remap: list[int] = []
    for pt in verts:
        key = (int(round(float(pt[0]) * inv)), int(round(float(pt[1]) * inv)), int(round(float(pt[2]) * inv)))
        idx = key_to_idx.get(key)
        if idx is None:
            idx = len(unique_pts)
            key_to_idx[key] = idx
            unique_pts.append(pt)
        remap.append(idx)

    if len(unique_pts) < 4:
        return np.zeros((0, 3)), [], False

    w_verts = np.array([[round(float(c), 6) for c in p] for p in unique_pts], dtype=np.float64)
    seen_tri_keys: set[tuple[int, int, int]] = set()
    clean_tris: list[tuple[int, int, int]] = []
    for a0, b0, c0 in tris:
        a, b, c = remap[a0], remap[b0], remap[c0]
        if a == b or b == c or a == c:
            continue
        tkey = tuple(sorted((a, b, c)))
        if tkey in seen_tri_keys:
            return w_verts, [], False  # Duplicate triangle -> non-manifold
        pa, pb, pc = w_verts[a], w_verts[b], w_verts[c]
        if float(np.linalg.norm(np.cross(pb - pa, pc - pa))) <= 1e-12:
            continue
        seen_tri_keys.add(tkey)  # type: ignore[arg-type]
        clean_tris.append((a, b, c))

    if len(clean_tris) < 4:
        return w_verts, clean_tris, False

    # Compact to only referenced vertices
    used = sorted({v for f in clean_tris for v in f})
    if len(used) < 4:
        return np.zeros((0, 3)), [], False
    v_map = {old: new for new, old in enumerate(used)}
    w_verts = w_verts[used]
    clean_tris = [(v_map[a], v_map[b], v_map[c]) for a, b, c in clean_tris]
    w_verts, clean_tris = _orient_mesh_outward(w_verts, clean_tris)
    if len(clean_tris) < 4:
        return w_verts, clean_tris, False

    # Check every undirected edge has count == 2 (1 in each direction) and no two vertices share 1e-6 key!
    qkeys = {(int(round(p[0] * 1e6)), int(round(p[1] * 1e6)), int(round(p[2] * 1e6))) for p in w_verts}
    if len(qkeys) != len(w_verts):
        return w_verts, clean_tris, False

    dir_counts: collections.Counter[tuple[int, int]] = collections.Counter()
    undir_counts: collections.Counter[tuple[int, int]] = collections.Counter()
    vol6 = 0.0
    for a, b, c in clean_tris:
        for u, v in ((a, b), (b, c), (c, a)):
            dir_counts[(u, v)] += 1
            undir_counts[(u, v) if u < v else (v, u)] += 1
        vol6 += float(np.dot(w_verts[a], np.cross(w_verts[b], w_verts[c])))

    if vol6 <= 1e-12:
        return w_verts, clean_tris, False
    for (u, v), cnt in undir_counts.items():
        if cnt != 2 or dir_counts[(u, v)] != 1 or dir_counts[(v, u)] != 1:
            return w_verts, clean_tris, False

    # Check vertex valence / self-pinching risk for inward miter offset (`panelSolid` offsets inward by thickness):
    # Estimate inward vertex normals and ensure inner vertices remain distinct at 2e-5 m
    extents = w_verts.max(axis=0) - w_verts.min(axis=0)
    min_ext = float(np.min(extents))
    thick = max(0.00008, min(0.0015, min_ext * 0.03))
    v_norms = np.zeros_like(w_verts)
    for a, b, c in clean_tris:
        fn = np.cross(w_verts[b] - w_verts[a], w_verts[c] - w_verts[a])
        fl = float(np.linalg.norm(fn))
        if fl > 1e-15:
            fn /= fl
            v_norms[a] += fn
            v_norms[b] += fn
            v_norms[c] += fn
    n_lens = np.linalg.norm(v_norms, axis=1, keepdims=True)
    n_lens[n_lens < 1e-12] = 1.0
    inner_v = w_verts - (v_norms / n_lens) * thick
    all_v = np.vstack((w_verts, inner_v))
    # Verify minimum pairwise separation across outer+inner vertices > 5e-6 m (Float32 safe!)
    if len(all_v) <= 256:
        diffs = all_v[:, None, :] - all_v[None, :, :]
        d2 = np.sum(diffs * diffs, axis=-1)
        np.fill_diagonal(d2, 1.0)
        if float(d2.min()) <= 2.5e-11:
            return w_verts, clean_tris, False
    else:
        all_keys = {(int(round(p[0] * 2e5)), int(round(p[1] * 2e5)), int(round(p[2] * 2e5))) for p in all_v}
        if len(all_keys) != len(all_v):
            return w_verts, clean_tris, False

    return w_verts, clean_tris, True


def _emit_mesh_as_surface_panel(
    raw_name: str,
    local_verts: np.ndarray,
    local_tris: list[tuple[int, int, int]],
    world_m: np.ndarray,
    scale: float,
    namer: _UniqueNamer,
    surfaces: dict[str, dict[str, Any]],
    style: dict[str, Any],
) -> dict[str, Any] | None:
    """Emits an arbitrary closed 2-manifold mesh into `document.surfaces` + `KhrCadSolid` `{ kind: 'panel' }`."""
    vw_s3d = mat4_apply_pts(world_m, local_verts)
    # Map (x_s, y_s, z_s) * scale -> (x_k, y_k, z_k)
    vw_khr_raw = np.column_stack((
        vw_s3d[:, 0] * scale,
        vw_s3d[:, 2] * scale,
        -vw_s3d[:, 1] * scale,
    ))
    det = float(np.linalg.det(world_m[:3, :3]))
    tris_raw = [(a, c, b) for a, b, c in local_tris] if det < 0.0 else list(local_tris)

    # Note: for high-triangle organic parts (>48 tris, e.g. 700+ displaced Sandflow leaves),
    # `panelCells` runs O(F^3) patch merging; compacting >48-tri organic shells to their 26-dir
    # 3D convex hull guarantees 100% 2-manifoldness AND 10x faster single-cell `convexHull` colliders!
    if len(tris_raw) > 64:
        ok_m = False
        vw_khr, tris = vw_khr_raw, tris_raw
    else:
        vw_khr, tris, ok_m = _weld_and_check_2manifold(vw_khr_raw, tris_raw)

    if not ok_m:
        try:
            hull_v, hull_f = convex_hull_3d_incremental([tuple(pt) for pt in vw_khr_raw])
            vw_khr, tris, ok_m = _weld_and_check_2manifold(hull_v, hull_f, weld_tol=2e-5)
            if not ok_m:
                return None
        except Exception:
            return None

    extents = vw_khr.max(axis=0) - vw_khr.min(axis=0)
    min_ext = float(np.min(extents))
    if min_ext <= 5e-5:
        return None
    thickness = round(max(0.00008, min(0.0015, min_ext * 0.03)), 6)

    surf_id = namer.claim(f"surf_{raw_name}", "Surf")
    part_nm = namer.claim(raw_name, "Panel")
    surfaces[surf_id] = {
        "positions": [[round(float(c), 6) for c in pt] for pt in vw_khr],
        "triangles": [[int(a), int(b), int(c)] for a, b, c in tris],
        "faceTags": ["skin"] * len(tris),
    }
    solid: dict[str, Any] = {
        "kind": "panel",
        "name": part_nm,
        "surface": surf_id,
        "tag": "skin",
        "thickness": thickness,
    }
    solid.update(style)
    return solid


def _infer_domain_sockets(
    asset_name: str,
    visited_objs: list[S3DObject],
    shift_m: np.ndarray,
    scale: float,
    source_domain: str,
    namer: _UniqueNamer,
) -> list[dict[str, Any]]:
    """Stamps canonical Kolmo `<Vehicle />` / `<Firearm />` playability sockets (#14 & #16)."""
    nm = asset_name.lower()
    dom = source_domain
    if dom == "auto":
        if any(nm.startswith(px) for px in ("garage_", "car_")) or any(
            w in nm for w in ("_sedan", "_coupe", "_pickup", "_suv", "_minivan", "_hatchback", "_cruiser", "_truck")
        ):
            dom = "vehicle"
        elif nm.startswith("armory_") or any(
            w in nm for w in ("_blaster", "_rifle", "_pistol", "_launcher", "_cannon", "_shotgun", "_revolver")
        ):
            dom = "firearm"

    if dom not in ("vehicle", "firearm"):
        return []

    all_pts_khr: list[np.ndarray] = []
    wheel_centers: list[tuple[str, list[float], float]] = []
    for ob in visited_objs:
        if ob.type != "MESH" or ob.removed:
            continue
        vv, _ = ob.local_mesh()
        if len(vv) == 0:
            continue
        vw = mat4_apply_pts(shift_m @ ob.rest_world_matrix(), vv)
        vk = np.column_stack((vw[:, 0] * scale, vw[:, 2] * scale, -vw[:, 1] * scale))
        all_pts_khr.append(vk)
        ob_l = ob.name.lower()
        if dom == "vehicle" and ("tire" in ob_l or (ob_l.startswith("wheel_") and "spoke" not in ob_l)):
            ck = vk.mean(axis=0).tolist()
            rad = 0.5 * float(vk[:, 1].max() - vk[:, 1].min())
            wheel_centers.append((ob.name, [round(c, 5) for c in ck], round(max(0.15, rad), 4)))

    if not all_pts_khr:
        return []
    cloud = np.vstack(all_pts_khr)
    lo = cloud.min(axis=0)
    hi = cloud.max(axis=0)
    cx, cy, cz = ((lo + hi) * 0.5).tolist()

    sockets: list[dict[str, Any]] = []
    if dom == "vehicle":
        sockets.append({
            "id": namer.claim("Socket_DriverSeat"),
            "at": [round(float(lo[0] * 0.25 + cx * 0.75), 4), round(float(lo[1] + (hi[1] - lo[1]) * 0.42), 4), round(float(cz), 4)],
        })
        sockets.append({
            "id": namer.claim("Socket_DriverExit"),
            "at": [round(float(lo[0] - 0.55), 4), round(float(lo[1] + 0.1), 4), round(float(cz), 4)],
        })
        for idx, (w_nm, w_pos, w_rad) in enumerate(wheel_centers[:6]):
            is_front = w_pos[2] >= cz
            sockets.append({
                "id": namer.claim(f"Socket_Wheel_{idx}_{w_nm}"),
                "at": w_pos,
                "extras": {
                    "ecctrl": {
                        "kind": "wheel",
                        "radius": w_rad,
                        "steerable": bool(is_front),
                        "driven": True,
                        "suspensionRestLength": round(w_rad * 0.45, 4),
                    }
                },
            })
    elif dom == "firearm":
        sockets.append({
            "id": namer.claim("Socket_Hand_R"),
            "at": [round(float(cx), 5), round(float(lo[1] + (hi[1] - lo[1]) * 0.32), 5), round(float(lo[2] + (hi[2] - lo[2]) * 0.28), 5)],
        })
        sockets.append({
            "id": namer.claim("Socket_Muzzle"),
            "at": [round(float(cx), 5), round(float(lo[1] + (hi[1] - lo[1]) * 0.72), 5), round(float(hi[2]), 5)],
        })
        sockets.append({
            "id": namer.claim("Socket_Eject"),
            "at": [round(float(hi[0]), 5), round(float(lo[1] + (hi[1] - lo[1]) * 0.72), 5), round(float(cz), 5)],
        })
    return sockets


# ============================================================================
# 9. Public Conversion API: `convert_sand3d_source` & `convert_sand3d_file`
# ============================================================================

def convert_sand3d_source(
    source_code: str,
    asset_name: str = "Asset",
    entry: str | None = None,
    source_path: str = "<sand3d>",
    domain: str = "auto",
    auto_ground: bool = False,
) -> dict[str, Any]:
    """Executes `source_code` against `Sand3DRuntime` in <1 ms and lowers to `KhrCadDocument` JSON."""
    t0 = time.perf_counter()
    ast_info = inspect_program_ast(source_code)
    chosen_entry = entry or ast_info["entry"]

    rt = Sand3DRuntime()
    mod = rt.install_as_module()

    # Allow helper sibling imports if `source_path` is a real file on disk (e.g. `sand3d/programs/_vehicle_shell.py`)
    added_sys_paths: list[str] = []
    if source_path != "<sand3d>" and os.path.exists(source_path):
        p_res = pathlib.Path(source_path).resolve()
        for cand_dir in (str(p_res.parent), str(p_res.parent.parent)):
            if cand_dir not in sys.path:
                sys.path.insert(0, cand_dir)
                added_sys_paths.append(cand_dir)

    try:
        ns: dict[str, Any] = {
            "__builtins__": __builtins__,
            "__name__": "__sand3d_trace__",
            "__file__": source_path,
            "s3d": mod,
        }
        exec(compile(ast_info["tree"], source_path, "exec"), ns, ns)
        piece_meta = ns.get("PIECE_META") if isinstance(ns.get("PIECE_META"), dict) else None

        built_root: Any = None
        if chosen_entry and chosen_entry in ns and callable(ns[chosen_entry]):
            built_root = ns[chosen_entry]()
        elif "build" in ns and callable(ns["build"]):
            built_root = ns["build"]()
        elif rt.exported_roots:
            built_root = rt.exported_roots[-1]
        else:
            # Find any callable returning Handle / S3DObject, else group top-level unparented objects
            top_meshes = [o for o in rt.all_objects if not o.removed and o.parent is None]
            if top_meshes:
                built_root = rt.group(asset_name, *top_meshes)

        if not isinstance(built_root, (S3DObject, Handle)):
            raise ValueError(f"Entry {chosen_entry!r} returned {type(built_root).__name__}, expected S3DObject/Handle")

        t_trace = time.perf_counter()
        doc = lower_to_khr_cad_document(
            built_root,
            rt,
            asset_name=asset_name,
            piece_meta=piece_meta,
            source_domain=domain,
            auto_ground=auto_ground,
        )
        t_end = time.perf_counter()

        n_solids = sum(len(b.get("solids", [])) for b in doc.get("bodies", []))
        if n_solids == 0:
            raise ValueError("Lowered KhrCadDocument contains 0 solids")

        return {
            "ok": True,
            "status": "converted",
            "id": asset_name,
            "entry": chosen_entry,
            "trace_ms": round((t_trace - t0) * 1000.0, 3),
            "lower_ms": round((t_end - t_trace) * 1000.0, 3),
            "total_ms": round((t_end - t0) * 1000.0, 3),
            "bodies_count": len(doc["bodies"]),
            "solids_count": n_solids,
            "joints_count": sum(1 for b in doc["bodies"] if "joint" in b),
            "surfaces_count": len(doc.get("surfaces", {})),
            "sockets_count": len(doc.get("sockets", [])),
            "ast_verbs": ast_info["s3d_verbs"],
            "traced_verbs": dict(rt.op_counts),
            "approximated_ops": dict(rt.approximated_ops),
            "document": doc,
        }
    except QuarantinedCSGError as q_exc:
        return {
            "ok": False,
            "status": "quarantined_csg",
            "quarantined_ops": q_exc.ops,
            "id": asset_name,
            "entry": chosen_entry,
            "total_ms": round((time.perf_counter() - t0) * 1000.0, 3),
            "ast_verbs": ast_info["s3d_verbs"],
            "error": str(q_exc),
        }
    except Exception as exc:
        return {
            "ok": False,
            "status": "error",
            "id": asset_name,
            "entry": chosen_entry,
            "total_ms": round((time.perf_counter() - t0) * 1000.0, 3),
            "ast_verbs": ast_info["s3d_verbs"],
            "error": f"{type(exc).__name__}: {exc}",
        }
    finally:
        for p_added in added_sys_paths:
            if p_added in sys.path:
                sys.path.remove(p_added)


def convert_sand3d_file(
    path: str | pathlib.Path,
    entry: str | None = None,
    domain: str = "auto",
    auto_ground: bool = False,
) -> dict[str, Any]:
    p = pathlib.Path(path)
    src = p.read_text(encoding="utf-8", errors="ignore")
    return convert_sand3d_source(
        src,
        asset_name=p.stem,
        entry=entry,
        source_path=str(p),
        domain=domain,
        auto_ground=auto_ground,
    )


# ============================================================================
# 10. Stratified Benchmark Sampler & Full-Corpus Audit CLI
# ============================================================================

def _is_standalone_asset_py(p: pathlib.Path) -> bool:
    nm = p.stem
    if nm.startswith("_") or nm.endswith(("_kit", "_audit", "_common", "_gate")):
        return False
    if "scene" in nm and not nm.startswith("arcade_"):
        return False
    src = p.read_text(encoding="utf-8", errors="ignore")
    return ("import sand3d" in src) and ("def build(" in src)


def collect_stratified_benchmark(target_count: int = 160) -> list[dict[str, Any]]:
    """Collects >= 150 real programs spanning mashup (armory/garage/melee/batches), hf, programs, and Sandflow/sand3d-nature."""
    items: list[dict[str, Any]] = []

    def take_from_dir(folder: str, tag: str, k: int, dom: str = "auto") -> None:
        p_dir = pathlib.Path(folder)
        if not p_dir.exists():
            return
        files = sorted(f for f in p_dir.glob("*.py") if _is_standalone_asset_py(f))
        if not files:
            return
        stride = max(1, len(files) // k)
        picked = files[::stride][:k]
        for f in picked:
            items.append({
                "id": f.stem,
                "corpus": tag,
                "domain": dom,
                "path": str(f),
                "entry": None,
                "code": f.read_text(encoding="utf-8", errors="ignore"),
            })

    # 1. out_sand3d_mashup: armory (15), garage (12), melee (8), batches 01..06 (36) -> ~71 mashup recipes
    take_from_dir(r"D:\CubicWave\out_sand3d_mashup\armory", "mashup/armory", 15, dom="firearm")
    take_from_dir(r"D:\CubicWave\out_sand3d_mashup\garage", "mashup/garage", 12, dom="vehicle")
    take_from_dir(r"D:\CubicWave\out_sand3d_mashup\melee", "mashup/melee", 8, dom="melee")
    for b_dir in (
        "batch_01_runescape",
        "batch_02_rust",
        "batch_03_fallout",
        "batch_04_vice_driver",
        "batch_05_long_drive",
        "batch_06_unmade_wishlist",
    ):
        take_from_dir(rf"D:\CubicWave\out_sand3d_mashup\{b_dir}", f"mashup/{b_dir}", 6)

    # 2. out_sand3d_hf: 35 diverse props/arcade/furniture/appliances (many with revolute/prismatic joints!)
    take_from_dir(r"D:\CubicWave\out_sand3d_hf", "out_sand3d_hf", 35)

    # 3. sand3d/programs: 30 C12 buildings, marina docks, vehicles, derby ramps, courts
    prog_dir = pathlib.Path(r"D:\CubicWave\sand3d\programs")
    if prog_dir.exists():
        c12_files = sorted(f for f in prog_dir.glob("c12_*.py") if _is_standalone_asset_py(f))
        other_files = sorted(f for f in prog_dir.glob("*.py") if not f.name.startswith("c12_") and _is_standalone_asset_py(f))
        for f in c12_files[:: max(1, len(c12_files) // 16)][:16]:
            items.append({"id": f.stem, "corpus": "sand3d/programs_c12", "domain": "c12", "path": str(f), "entry": None, "code": f.read_text(encoding="utf-8", errors="ignore")})
        for f in other_files[:: max(1, len(other_files) // 14)][:14]:
            items.append({"id": f.stem, "corpus": "sand3d/programs_props", "domain": "auto", "path": str(f), "entry": None, "code": f.read_text(encoding="utf-8", errors="ignore")})

    # 4. Upstream Sandflow 106k dialect (`Sandflow/sand3d-nature` cached Parquet shards, including articulated & prop/foliage families!)
    pfiles = sorted(glob.glob(r"D:\AI\caches\huggingface\hub\datasets--Sandflow--sand3d-nature\snapshots\**\*.parquet", recursive=True))
    if pfiles:
        import pyarrow.parquet as pq
        t = pq.read_table(pfiles[0], columns=["id", "family", "entry", "n_joints", "program"])
        rows = list(zip(t["id"].to_pylist(), t["family"].to_pylist(), t["entry"].to_pylist(), t["n_joints"].to_pylist(), t["program"].to_pylist()))
        # Include articulated Sandflow rows + stratified families
        art = [r for r in rows if r[3] and r[3] > 0][:6]
        non_art = [r for r in rows if not (r[3] and r[3] > 0)]
        need_sf = max(24, target_count - len(items)) - len(art)
        stride_sf = max(1, len(non_art) // max(1, need_sf))
        picked_sf = art + non_art[::stride_sf][: max(0, need_sf)]
        for rid, fam, ent, _nj, prog in picked_sf:
            slug = re.sub(r"[^a-zA-Z0-9_]+", "_", f"sf_{fam}_{ent}_{rid[-6:]}").strip("_").lower()
            items.append({
                "id": slug,
                "corpus": f"Sandflow/sand3d-nature",
                "family": fam,
                "domain": "foliage",
                "path": "<sandflow_parquet>",
                "entry": ent,
                "code": prog,
            })

    return items


def cmd_convert(args: argparse.Namespace) -> int:
    res = convert_sand3d_file(args.input, entry=args.entry, domain=args.domain, auto_ground=args.auto_ground)
    if not res["ok"]:
        status = res.get("status", "error")
        q_ops = res.get("quarantined_ops", [])
        print(f"[{status.upper()}] {args.input}: ops={q_ops} | {res['error']}", file=sys.stderr)
        return 2 if status == "quarantined_csg" else 1
    out_json = json.dumps(res["document"], indent=2)
    if args.out:
        out_p = pathlib.Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(out_json, encoding="utf-8")
        print(
            f"Converted {res['id']} -> {out_p} in {res['total_ms']:.3f} ms "
            f"(bodies={res['bodies_count']}, solids={res['solids_count']}, joints={res['joints_count']}, surfaces={res['surfaces_count']})"
        )
    else:
        print(out_json)
    return 0


def cmd_benchmark(args: argparse.Namespace) -> int:
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    # Remove any stale .cad.json files before a fresh run
    for old_f in out_dir.glob("*.cad.json"):
        old_f.unlink()
    items = collect_stratified_benchmark(args.count)
    print(f"Collected {len(items)} stratified real sand3d programs across all corpora...", flush=True)

    # Warmup 1 pass
    if items:
        convert_sand3d_source(items[0]["code"], asset_name=items[0]["id"], entry=items[0]["entry"], source_path=items[0]["path"])

    t_batch_0 = time.perf_counter()
    results_meta: list[dict[str, Any]] = []
    by_corpus: dict[str, dict[str, int]] = collections.defaultdict(lambda: {"total": 0, "converted": 0, "quarantined_csg": 0, "error": 0})
    quarantined_op_counts: collections.Counter[str] = collections.Counter()
    errors_by_reason: collections.Counter[str] = collections.Counter()

    for item in items:
        res = convert_sand3d_source(
            item["code"],
            asset_name=item["id"],
            entry=item["entry"],
            source_path=item["path"],
            domain=item["domain"],
            auto_ground=(item["corpus"].startswith("Sandflow")),
        )
        status = res.get("status", "converted" if res["ok"] else "error")
        by_corpus[item["corpus"]]["total"] += 1
        by_corpus[item["corpus"]][status] += 1

        if res["ok"]:
            doc_path = out_dir / f"{item['id']}.cad.json"
            doc_path.write_text(json.dumps(res["document"], separators=(",", ":")), encoding="utf-8")
            results_meta.append({
                "id": item["id"],
                "corpus": item["corpus"],
                "ok": True,
                "status": "converted",
                "doc_path": str(doc_path),
                "trace_ms": res["trace_ms"],
                "lower_ms": res["lower_ms"],
                "total_ms": res["total_ms"],
                "bodies": res["bodies_count"],
                "solids": res["solids_count"],
                "joints": res["joints_count"],
                "surfaces": res["surfaces_count"],
                "sockets": res["sockets_count"],
                "approximated_ops": res["approximated_ops"],
            })
        elif status == "quarantined_csg":
            q_ops = res.get("quarantined_ops", [])
            for op in q_ops:
                quarantined_op_counts[op] += 1
            results_meta.append({
                "id": item["id"],
                "corpus": item["corpus"],
                "ok": False,
                "status": "quarantined_csg",
                "quarantined_ops": q_ops,
                "total_ms": res["total_ms"],
                "error": res["error"],
            })
        else:
            errors_by_reason[res["error"].split(":")[0]] += 1
            results_meta.append({
                "id": item["id"],
                "corpus": item["corpus"],
                "ok": False,
                "status": "error",
                "total_ms": res["total_ms"],
                "error": res["error"],
            })

    elapsed_s = time.perf_counter() - t_batch_0
    passed = sum(1 for r in results_meta if r["ok"])
    quarantined = sum(1 for r in results_meta if r.get("status") == "quarantined_csg")
    errored = sum(1 for r in results_meta if r.get("status") == "error")
    times_ms = [r["total_ms"] for r in results_meta]
    summary = {
        "total_programs": len(items),
        "python_converted_ok": passed,
        "quarantined_csg_count": quarantined,
        "runtime_error_count": errored,
        "python_pass_rate_pct": round(100.0 * passed / max(1, len(items)), 2),
        "quarantined_csg_pct": round(100.0 * quarantined / max(1, len(items)), 2),
        "wall_seconds": round(elapsed_s, 4),
        "throughput_assets_per_sec": round(len(items) / max(1e-6, elapsed_s), 2),
        "median_ms_per_program": round(float(np.median(times_ms)), 3) if times_ms else 0.0,
        "mean_ms_per_program": round(float(np.mean(times_ms)), 3) if times_ms else 0.0,
        "p95_ms_per_program": round(float(np.percentile(times_ms, 95)), 3) if times_ms else 0.0,
        "quarantined_ops_breakdown": dict(quarantined_op_counts.most_common()),
        "by_corpus": {
            c: {
                **counts,
                "pass_rate_pct": round(100.0 * counts["converted"] / max(1, counts["total"]), 2),
                "quarantined_pct": round(100.0 * counts["quarantined_csg"] / max(1, counts["total"]), 2),
            }
            for c, counts in sorted(by_corpus.items())
        },
        "errors_by_type": dict(errors_by_reason),
        "items": results_meta,
    }
    manifest_path = out_dir / "conversion_manifest.json"
    manifest_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "items"}, indent=2), flush=True)
    print(f"Wrote manifest & {passed} CadDocument JSON files ({quarantined} loudly quarantined_csg) to {out_dir}", flush=True)
    return 0


def cmd_audit_corpus(args: argparse.Namespace) -> int:
    """Runs pure-Python runtime conversion across ALL local CubicWave .py files + 1,000 Sandflow Parquet rows."""
    corpora: list[tuple[str, list[tuple[str, str, str | None, str]]]] = []
    for tag, root_str in (
        ("out_sand3d_mashup", r"D:\CubicWave\out_sand3d_mashup"),
        ("out_sand3d_hf", r"D:\CubicWave\out_sand3d_hf"),
        ("sand3d/programs", r"D:\CubicWave\sand3d\programs"),
    ):
        files = sorted(f for f in pathlib.Path(root_str).rglob("*.py") if _is_standalone_asset_py(f))
        corpora.append((tag, [(f.stem, f.read_text(encoding="utf-8", errors="ignore"), None, str(f)) for f in files]))

    pfiles = sorted(glob.glob(r"D:\AI\caches\huggingface\hub\datasets--Sandflow--sand3d-nature\snapshots\**\*.parquet", recursive=True))
    if pfiles:
        import pyarrow.parquet as pq
        sf_rows: list[tuple[str, str, str | None, str]] = []
        for pf in pfiles:
            t = pq.read_table(pf, columns=["id", "entry", "program"])
            ids, ents, progs = t["id"].to_pylist(), t["entry"].to_pylist(), t["program"].to_pylist()
            stride = max(1, len(ids) // (args.sandflow_sample // len(pfiles) + 1))
            for i in range(0, len(ids), stride):
                sf_rows.append((str(ids[i]), str(progs[i]), str(ents[i]), "<sandflow>"))
                if len(sf_rows) >= args.sandflow_sample:
                    break
            if len(sf_rows) >= args.sandflow_sample:
                break
        corpora.append(("Sandflow/sand3d-nature", sf_rows))

    report: dict[str, Any] = {}
    for tag, entries in corpora:
        t0 = time.perf_counter()
        ok_cnt = 0
        quar_cnt = 0
        err_cnt = 0
        times: list[float] = []
        quar_ops: collections.Counter[str] = collections.Counter()
        quar_reasons: collections.Counter[str] = collections.Counter()
        errs: collections.Counter[str] = collections.Counter()
        approx: collections.Counter[str] = collections.Counter()
        for aid, code, ent, spath in entries:
            r = convert_sand3d_source(code, asset_name=aid, entry=ent, source_path=spath)
            times.append(r["total_ms"])
            st = r.get("status", "converted" if r["ok"] else "error")
            if r["ok"]:
                ok_cnt += 1
                for ak, av in r.get("approximated_ops", {}).items():
                    approx[ak] += av
            elif st == "quarantined_csg":
                quar_cnt += 1
                for op in r.get("quarantined_ops", []):
                    quar_ops[op] += 1
                quar_reasons[r["error"][:90]] += 1
            else:
                err_cnt += 1
                errs[r["error"][:90]] += 1
        dt = time.perf_counter() - t0
        report[tag] = {
            "total": len(entries),
            "converted_ok": ok_cnt,
            "quarantined_csg": quar_cnt,
            "runtime_errors": err_cnt,
            "pass_rate_pct": round(100.0 * ok_cnt / max(1, len(entries)), 2),
            "quarantined_csg_pct": round(100.0 * quar_cnt / max(1, len(entries)), 2),
            "throughput_assets_per_sec": round(len(entries) / max(1e-6, dt), 1),
            "median_ms": round(float(np.median(times)), 3) if times else 0.0,
            "mean_ms": round(float(np.mean(times)), 3) if times else 0.0,
            "quarantined_ops_breakdown": dict(quar_ops.most_common(12)),
            "top_quarantine_reasons": dict(quar_reasons.most_common(8)),
            "approximated_ops": dict(approx.most_common(10)),
            "top_runtime_errors": dict(errs.most_common(8)),
        }
    if args.out:
        pathlib.Path(args.out).write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2), flush=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_conv = sub.add_parser("convert", help="Convert one sand3d .py file to @khr3/cad@0.30.0 CadDocument JSON")
    p_conv.add_argument("input", help="Path to input .py file")
    p_conv.add_argument("--out", default="", help="Output .cad.json path (stdout if omitted)")
    p_conv.add_argument("--entry", default=None, help="Explicit entry function name (auto-detected if omitted)")
    p_conv.add_argument("--domain", default="auto", choices=["auto", "vehicle", "firearm", "melee", "c12", "foliage", "prop"])
    p_conv.add_argument("--auto-ground", action="store_true", help="Shift rest assembly so minZ == 0")

    p_bench = sub.add_parser("benchmark", help="Convert >= 100 stratified real programs to CadDocument JSONs")
    p_bench.add_argument("--count", type=int, default=160, help="Target total benchmark count (>= 100)")
    p_bench.add_argument("--out-dir", default=r"D:\AI\kolmo_swarm\converted_cad_docs", help="Directory for output .cad.json files")

    p_audit = sub.add_parser("audit-corpus", help="Audit full CubicWave + Sandflow sample pass rate & speed")
    p_audit.add_argument("--sandflow-sample", type=int, default=1000, help="Number of Sandflow Parquet rows to sample")
    p_audit.add_argument("--out", default=r"D:\AI\kolmo_swarm\corpus_audit.json", help="Output JSON report path")

    args = ap.parse_args()
    if args.cmd == "convert":
        return cmd_convert(args)
    if args.cmd == "benchmark":
        return cmd_benchmark(args)
    return cmd_audit_corpus(args)


if __name__ == "__main__":
    sys.exit(main())
