"""Automated cuboid review rules for the Day 24 Nhom05 pipeline."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
VEHICLE_CLASSES = {"Car", "Truck", "Bus"}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls, dist=None):
        """Return Bảng 4.3 limits with Đơn A tightening (±5% vehicle, ±10% vulnerable <= 30 m)."""
        if dist is not None and dist <= 30.0:
            tol = 0.05 if cls in VEHICLE_CLASSES else 0.10
        else:
            tol = 0.15
        return tuple((low * (1.0 - tol), high * (1.0 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def _yaw_diff(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def _axis_diff(a, b):
    d = abs(a - b) % math.pi
    return min(d, math.pi - d)


def _box_corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v)
            for u, v in ((box["l"] / 2, box["w"] / 2), (-box["l"] / 2, box["w"] / 2),
                         (-box["l"] / 2, -box["w"] / 2), (box["l"] / 2, -box["w"] / 2))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _bev_overlap_ratio(a, b):
    """Return ``(iou, inter / min_area)`` in BEV without dividing by zero on parallel edges."""
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1:
        return 0.0, 0.0
    out = _box_corners(a)
    clipper = _box_corners(b)
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(pt):
            return (bx - ax) * (pt[1] - ay) - (by - ay) * (pt[0] - ax) >= 0

        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            iq, ip = inside(q), inside(p)
            if iq != ip:
                dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], bx - ax, by - ay
                denom = dx * ey - dy * ex
                if abs(denom) > 1e-12:
                    t = ((ax - p[0]) * ey - (ay - p[1]) * ex) / denom
                    edge_pt = (p[0] + t * dx, p[1] + t * dy)
                else:
                    edge_pt = q if iq else p
            if iq:
                if not ip:
                    out.append(edge_pt)
                out.append(q)
            elif ip:
                out.append(edge_pt)
        if not out:
            return 0.0, 0.0
    inter = _poly_area(out) if len(out) >= 3 else 0.0
    aa, ab = a["l"] * a["w"], b["l"] * b["w"]
    return inter / (aa + ab - inter), inter / min(aa, ab)


def _has_median_barrier(box, other, ctx):
    """Detect whether a physical barrier or median hedge separates two parallel lanes."""
    ux, uy = math.cos(box["yaw"]), math.sin(box["yaw"])
    vx, vy = -uy, ux
    lat = (other["x"] - box["x"]) * vx + (other["y"] - box["y"]) * vy
    if abs(lat) < 0.8:
        return False
    mx, my = (box["x"] + other["x"]) / 2, (box["y"] + other["y"]) / 2
    px, py = ctx.points[:, 0] - mx, ctx.points[:, 1] - my
    along = np.abs(ux * px + uy * py)
    across = np.abs(vx * px + vy * py)
    ground = ctx.ground_z(box)
    gr = ground if ground is not None else -1.80
    mid = ctx.points[(along <= 8.0) & (across <= max(0.35, abs(lat) * 0.25))
                     & (ctx.points[:, 2] > gr + 0.25) & (ctx.points[:, 2] < gr + 1.8)]
    return len(mid) >= 15


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    dist = math.hypot(box["x"], box["y"])
    bounds = ctx.size_range(box["cls"], dist=dist)
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_khung_chuan(box, ctx):
    """Flag boxes falling outside exact Table 4.3 limits before the ±15% slack."""
    for axis, (low, high) in zip(("l", "w", "h"), SIZES[box["cls"]]):
        if box[axis] < low or box[axis] > high:
            return ["E3"]
    return []


def rule_huong_xe(box, ctx):
    """Flag vehicle boxes opposing same-carriageway traffic or skewed 28-72 deg off road axis."""
    if box["cls"] not in VEHICLE_CLASSES:
        return []
    cb, sb = math.cos(box["yaw"]), math.sin(box["yaw"])
    same_votes, opp_votes, tight_opp = 0, 0, False
    for other in ctx.boxes:
        if other["id"] == box["id"] or other["cls"] not in VEHICLE_CLASSES:
            continue
        dx, dy = other["x"] - box["x"], other["y"] - box["y"]
        du_b = abs(cb * dx + sb * dy)
        dv_b = abs(-sb * dx + cb * dy)
        co, so = math.cos(other["yaw"]), math.sin(other["yaw"])
        dv_o = abs(-so * dx + co * dy)
        lat_sep = max(dv_b, dv_o)
        if not ((du_b <= 42.0 and lat_sep <= 2.75) or (du_b <= 20.0 and lat_sep <= 3.20)):
            continue
        if lat_sep > 1.65 and _has_median_barrier(box, other, ctx):
            continue
        yd = _yaw_diff(box["yaw"], other["yaw"])
        if yd <= math.radians(25):
            same_votes += 1
        elif yd >= math.radians(150):
            opp_votes += 1
            if lat_sep <= 1.65:
                tight_opp = True
    if opp_votes > same_votes or (opp_votes >= 1 and opp_votes == same_votes and tight_opp):
        return ["E1"]

    near_yaws = [o["yaw"] for o in ctx.neighbors(box, 25.0) if o["cls"] in VEHICLE_CLASSES]
    if len(near_yaws) >= 2:
        aligned = [y for y in near_yaws if sum(_axis_diff(y, y2) <= math.radians(12) for y2 in near_yaws) >= 2]
        if aligned:
            min_ax = min(_axis_diff(box["yaw"], y) for y in aligned)
            if math.radians(28) <= min_ax <= math.radians(72):
                return ["E1"]
    return []


def rule_rong_tam(box, ctx):
    """Flag boxes containing fewer than 5 non-ground points (ground-only E6 or shifted E7)."""
    ground = ctx.ground_z(box)
    gr = ground if ground is not None else -1.80
    ip = ctx.points_in_box(box)
    ng = ip[ip[:, 2] > gr + 0.18]
    if len(ng) < 5:
        u, v = ctx.footprint(box)
        near = ctx.points[(u <= box["l"] / 2 + 2.5) & (v <= box["w"] / 2 + 2.5)
                          & (ctx.points[:, 2] > gr + 0.25) & (ctx.points[:, 2] < gr + 3.2)]
        if len(near) >= 12:
            return ["E7"]
        return ["E6"] if len(ip) >= 5 else []
    return []


def rule_hang_rao_cay(box, ctx):
    """Flag hedge/fence walls, connected canopy/pole plumes, or flat-curbstone Bus/Truck ghosts."""
    ground = ctx.ground_z(box)
    gr = ground if ground is not None else -1.80
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    su = c * dx + s * dy
    sv = -s * dx + c * dy
    u, v, z = np.abs(su), np.abs(sv), ctx.points[:, 2]

    ip = ctx.points_in_box(box)
    ng_in = int(np.count_nonzero(ip[:, 2] > gr + 0.20)) if len(ip) else 0
    if ng_in < 5:
        return []

    m_f = (su > box["l"] / 2 + 0.35) & (su <= box["l"] / 2 + 2.5) & (v <= box["w"] / 2 + 0.25) & (z > gr + 0.25) & (z < gr + 2.4)
    m_b = (su < -box["l"] / 2 - 0.35) & (su >= -box["l"] / 2 - 2.5) & (v <= box["w"] / 2 + 0.25) & (z > gr + 0.25) & (z < gr + 2.4)
    has_long_nbr = any(
        abs(c * (o["x"] - box["x"]) + s * (o["y"] - box["y"])) <= (box["l"] + o["l"]) / 2 + 2.8
        and abs(-s * (o["x"] - box["x"]) + c * (o["y"] - box["y"])) <= box["w"] / 2 + 0.8
        for o in ctx.boxes if o["id"] != box["id"]
    )
    if not has_long_nbr and min(int(m_f.sum()), int(m_b.sum())) >= max(35, int(0.40 * ng_in)):
        return ["E6"]

    top_z = box["z"] + box["h"] / 2
    foot = (u <= box["l"] / 2 + 0.25) & (v <= box["w"] / 2 + 0.25)
    near_top = int(np.count_nonzero(foot & (z > top_z - 0.35) & (z <= top_z + 0.15)))
    bridge = int(np.count_nonzero(foot & (z > top_z + 0.15) & (z <= top_z + 0.70)))
    tall_above = int(np.count_nonzero(foot & (z > top_z + 0.85) & (z < top_z + 3.2)))
    if near_top >= 8 and bridge >= 6 and tall_above >= 8:
        return ["E6"]

    if box["cls"] in ("Bus", "Truck") and ng_in >= 40:
        if int(np.count_nonzero(ip[:, 2] > box["z"] + 0.15)) < 3:
            return ["E6"]
    return []


def rule_chong_hop(box, ctx):
    """Flag heavily overlapping cuboids in BEV as potential duplicate/ghost boxes."""
    for other in ctx.neighbors(box, 12.0):
        iou, min_ov = _bev_overlap_ratio(box, other)
        if iou > 0.15 or min_ov > 0.35:
            return ["E6"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
