# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

- Nhóm 16, Level L2, ca chiều (`class-b`), gói `class-b-student.zip`, 20 ảnh bài làm `d22_wb01.jpg`–`d22_wb20.jpg`. `install-pack` khớp SHA-256 của 20 ảnh và tạo [qc/pack_manifest.jsonl](../../qc/pack_manifest.jsonl).
- Phạm vi theo manifest: pose trên 8 ảnh wb01, wb03, wb04, wb05, wb08, wb09, wb13, wb20; prelabel `noisy` trên wb11–wb20; wb01–wb10 bắt đầu từ ảnh trống.
- Seat map `zoe_rear_v1` ([config/seat_maps/zoe_rear.json](../../config/seat_maps/zoe_rear.json)): camera nhìn băng sau Renault Zoe. S3 = trái ảnh, S4 = giữa, S5 = phải ảnh đều `observable`; S1, S2 `not_present` nên không gán. Seat xác định theo vị trí hông trên bệ ghế.
- Dữ liệu: ảnh tổng hợp SVIRO (DFKI, WACV 2020), giấy phép CC BY-NC-SA 4.0, chỉ dùng phi thương mại, ghi công DFKI/SVIRO ([data/licenses/SVIRO.md](../../data/licenses/SVIRO.md)). Ảnh lớp, ZIP và prelabel giữ trên máy, không đưa vào fork public.

## Before/after và ca khó

<!-- Điền sau review: ảnh, mã annotation, bất đồng giữa hai lượt gán (wb08, wb11, wb13, wb15, wb17; pose wb08, wb13, wb20) và cách xử lý. Ca pose chưa đủ scope kèm bằng chứng. -->

Checker trên prelabel trước khi sửa (`reports/noisy`): 10 ảnh, 19 box, 3 ERROR, 1 REVIEW.

| Ảnh | Mã | Mức | Nội dung |
|---|---|---|---|
| d22_wb11.jpg | E_SEAT_LAYOUT | ERROR | box b1 gán S1, không có trên camera này |
| d22_wb12.jpg | E_SCHEMA | ERROR | box b2 thiếu `belt` |
| d22_wb19.jpg | E_SCHEMA | ERROR | box b2 thiếu `belt` |
| d22_wb14.jpg | R_DUP_SEAT | REVIEW | hai person cùng S3 |

## QC và quyết định bàn giao

<!-- Điền sau review: liên kết qc/qc_form.csv, qc/review_log.csv; Release / Hold / Rework và căn cứ. -->

- Phiếu QC: [qc/qc_form.csv](../../qc/qc_form.csv)
- Review log: [qc/review_log.csv](../../qc/review_log.csv)

## Phân công và lệnh chạy lại

Phân công: [TEAM.md](../../TEAM.md).

Cách làm CVAT: mỗi thành viên chạy CVAT local, tạo task chỉ gồm JPEG gốc của phần mình (giữ tên và kích thước), export CVAT for images 1.1 ở cấp task và gửi `annotations.xml` cho trưởng nhóm. Bản gán độc lập lượt hai nằm trong task riêng của người D. Trưởng nhóm gộp bằng [src/merge_cvat_xml.py](../../src/merge_cvat_xml.py); script kiểm tên ảnh, phạm vi, ảnh trùng, ảnh thiếu và kích thước theo manifest, đánh lại id và bỏ `<meta>`. Test: `tests/test_merge_cvat_xml.py`.

```text
python -m oms_lab install-pack --pack "../class-b-student"
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml

python src/merge_cvat_xml.py --kind oms --part work/parts/before/A_oms.xml --part work/parts/before/B_oms.xml --part work/parts/before/C_oms.xml --out exports/before/oms.xml
python src/merge_cvat_xml.py --kind pose --part work/parts/before/A_pose.xml --part work/parts/before/B_pose.xml --out exports/before/pose.xml
python src/merge_cvat_xml.py --kind oms --part work/parts/after/A_oms.xml --part work/parts/after/B_oms.xml --part work/parts/after/C_oms.xml --out exports/after/oms.xml
python src/merge_cvat_xml.py --kind pose --part work/parts/after/A_pose.xml --part work/parts/after/B_pose.xml --out exports/after/pose.xml

python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

python -m oms_lab strip-metadata
python -m oms_lab verify-submission
python -m pytest -q
```
