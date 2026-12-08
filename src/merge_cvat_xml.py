"""Gộp XML CVAT for images 1.1 do từng thành viên xuất từ CVAT local thành một file.

Mỗi thành viên tạo task chỉ với ảnh của mình, gán xong thì export task
(CVAT for images 1.1) và gửi annotations.xml cho lead. Script này:

- kiểm mỗi ảnh có trong manifest, đúng width/height của manifest;
- báo ảnh trùng giữa các phần (hai người cùng xuất một ảnh) và ảnh còn thiếu;
- gộp các <image>, sắp theo tên, đánh lại id từ 0, bỏ khối <meta>.

Ví dụ (từ gốc repo, .venv đã kích hoạt):

    python src/merge_cvat_xml.py --kind oms \
        --part work/parts/before/A_oms.xml --part work/parts/before/B_oms.xml \
        --part work/parts/before/C_oms.xml --out exports/before/oms.xml

    python src/merge_cvat_xml.py --kind pose \
        --part work/parts/before/A_pose.xml --part work/parts/before/B_pose.xml \
        --out exports/before/pose.xml

`--kind oms` cần đủ 20 ảnh bài làm; `--kind pose` cần đúng 8 ảnh pose_required.
Dùng `--allow-partial` khi chỉ muốn kiểm một phần (ví dụ bản lượt 2 của D).
Exit 0 khi gộp được, 2 khi có lỗi (không ghi file).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, indent, tostring

from defusedxml import ElementTree as ET


def load_manifest(path: Path) -> dict[str, dict]:
    rows = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("split") == "work":
                rows[row["file_name"]] = row
    return rows


def read_root(path: Path):
    raw = Path(path).read_bytes()
    if b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
        raise ValueError(f"{path}: XML có DOCTYPE/ENTITY, không nhận")
    root = ET.fromstring(raw, forbid_dtd=True)
    if root.tag != "annotations":
        raise ValueError(f"{path}: không phải file annotations của CVAT")
    return root


def merge(parts: list[Path], manifest: dict[str, dict], kind: str, allow_partial: bool = False):
    """Trả về (bytes XML, danh sách lỗi). Có lỗi thì bytes là None."""
    if kind == "pose":
        expected = {n for n, r in manifest.items() if r.get("pose_required")}
    else:
        expected = set(manifest)
    errors: list[str] = []
    seen: dict[str, Path] = {}
    images = {}
    for part in parts:
        try:
            root = read_root(part)
        except Exception as exc:  # noqa: BLE001 - báo lỗi đọc file cho người dùng
            errors.append(str(exc))
            continue
        for img in root.findall("image"):
            name = img.get("name") or ""
            if name not in expected:
                errors.append(f"{part.name}: ảnh {name!r} không thuộc phạm vi {kind}")
                continue
            if name in seen:
                errors.append(f"{name}: có trong cả {seen[name].name} và {part.name}")
                continue
            row = manifest[name]
            if (img.get("width"), img.get("height")) != (str(row["width"]), str(row["height"])):
                errors.append(
                    f"{part.name}: {name} kích thước {img.get('width')}x{img.get('height')} "
                    f"lệch manifest {row['width']}x{row['height']} (tạo task bằng JPEG gốc)"
                )
            seen[name] = part
            images[name] = img
    missing = sorted(expected - set(images))
    if missing and not allow_partial:
        errors.append("thiếu ảnh: " + ", ".join(missing))
    if errors:
        return None, errors

    out = Element("annotations")
    SubElement(out, "version").text = "1.1"
    for new_id, name in enumerate(sorted(images)):
        img = images[name]
        img.set("id", str(new_id))
        out.append(img)
    indent(out, space="  ")
    return tostring(out, encoding="utf-8", xml_declaration=True) + b"\n", []


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("--kind", choices=["oms", "pose"], required=True)
    ap.add_argument("--part", action="append", required=True, type=Path, help="XML của một thành viên; lặp lại")
    ap.add_argument("--manifest", type=Path, default=Path("work/images.jsonl"))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--allow-partial", action="store_true", help="không báo lỗi khi thiếu ảnh")
    args = ap.parse_args(argv)

    data, errors = merge(args.part, load_manifest(args.manifest), args.kind, args.allow_partial)
    if errors:
        for e in errors:
            print("LỖI:", e, file=sys.stderr)
        return 2
    assert data is not None
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(data)
    n = data.count(b"<image ")
    print(f"đã gộp {n} ảnh từ {len(args.part)} file -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
