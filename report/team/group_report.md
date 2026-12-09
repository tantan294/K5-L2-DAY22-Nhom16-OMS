# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

- Nhóm 16, Level L2, ca chiều (`class-b`), gói `class-b-student.zip`, 20 ảnh bài làm `d22_wb01.jpg`–`d22_wb20.jpg`. `install-pack` khớp SHA-256 của 20 ảnh và tạo [qc/pack_manifest.jsonl](../../qc/pack_manifest.jsonl).
- Phạm vi theo manifest: pose trên 8 ảnh wb01, wb03, wb04, wb05, wb08, wb09, wb13, wb20; prelabel `noisy` trên wb11–wb20; wb01–wb10 bắt đầu từ ảnh trống.
- Seat map `zoe_rear_v1` ([config/seat_maps/zoe_rear.json](../../config/seat_maps/zoe_rear.json)): camera nhìn băng sau Renault Zoe. S3 = trái ảnh, S4 = giữa, S5 = phải ảnh đều `observable`; S1, S2 `not_present` nên không gán. Seat xác định theo vị trí hông trên bệ ghế.
- Dữ liệu: ảnh tổng hợp SVIRO (DFKI, WACV 2020), giấy phép CC BY-NC-SA 4.0, chỉ dùng phi thương mại, ghi công DFKI/SVIRO ([data/licenses/SVIRO.md](../../data/licenses/SVIRO.md)). Ảnh lớp, ZIP và prelabel giữ trên máy, không đưa vào fork public.

## Before/after và ca khó

Bản lượt đầu (`exports/before/`) gộp từ export của người gán: OMS wb01–05 Trịnh Đức Hưng, wb06–10 Nguyễn Khải Hưng, wb11–20 Bùi Sỹ Tùng (sửa prelabel); pose wb01, 03, 04, 05 Trịnh Đức Hưng, wb08, 09, 13, 20 Nguyễn Khải Hưng. Dương Trí Dũng gán độc lập lượt hai từ ảnh trống (OMS wb08, 11, 13, 15, 17; pose wb08, 13, 20) trong task riêng, không xem bản lượt đầu. Reviewer Bùi Thanh Tân chồng hai bản lên ảnh (tăng sáng các ảnh tối) và chốt vào `exports/after/`. Mọi bất đồng và quyết định ghi trong [qc/review_log.csv](../../qc/review_log.csv) (25 dòng: 15 `fixed`, 10 `ignored` có lý do).

Checker (`reports/before`, `reports/after`, `reports/compare`): cả hai bản 20 ảnh, 41 box, 10 skeleton, 0 ERROR. Before có 2 `R_CHILD_REVIEW_FLAG` (wb04, wb05); after 0, còn 8 `R_PENDING` là 8 box trẻ đã bật `can_review`, đúng yêu cầu guideline.

Prelabel `work_noisy.xml` (checker: 3 ERROR, 1 REVIEW) đã sửa: wb11 seat S1 → S3 và thêm người S5; wb12 thùng giấy bị gán person → item, bổ sung belt; wb13 thêm trẻ S3; wb14 xóa person trùng S3; wb19 bổ sung belt; wb11 bỏ occluded sai.

| Ảnh | Bất đồng / lỗi | Xử lý |
|---|---|---|
| d22_wb03 | Box person S3 rộng tới xbr 604, đè sang người S5 | Thu về 502 theo đầu bàn tay |
| d22_wb04, wb05 | Trẻ chưa bật can_review; belt=fastened không có dây | Bật can_review; wb04 not_fastened, wb05 unknown + occluded (tay cầm ghế em bé che) |
| d22_wb15, 17, 18, 20 | Trẻ để belt=unknown dù vùng thân đủ sáng, không thấy dây (lỗi lặp 4 lần) | Đổi not_fastened; lượt 2 của Dũng ở wb15, wb17 cũng là not_fastened |
| d22_wb08 | Box trẻ: hai lượt IoU≈0,85, bản Dũng hụt giày; child_seat occluded khác nhau | Giữ bản Khải Hưng (ôm tới giày, occluded=1) |
| d22_wb08 pose S5 | Vai, khuỷu, cổ tay lệch 15–35 px giữa hai lượt | Dùng skeleton của Dũng (đúng khớp hơn khi chồng lên ảnh) |
| d22_wb13 | Box trẻ hai lượt IoU≈0,73; belt Dũng fastened, Tùng unknown | Giữ bản Tùng (khớp phần thấy được) và unknown (tối, chăn che) |
| d22_wb17 | Box trẻ hụt giày (ybr 591 so với 607,5) | ybr 606 |
| d22_wb10 | Item S5 trong vùng rất tối | Tăng sáng xác nhận có vật tròn rời, giữ |
| d22_wb20 pose | Dũng gán seat S3 cho trẻ ngồi bên phải ảnh | Giữ S5 của Khải Hưng; vị trí khớp hai lượt lệch ≤8 px |

Ca pose khó:

- **d22_wb13, trẻ S3 trong ghế em bé quay về sau**: ảnh rất tối, chỉ thấy rõ tất, gối, đùi; đầu là vùng tối ở đáy ghế (≈200–270, 500–545). Lượt 2 không vẽ skeleton, lượt 1 vẽ. Reviewer tăng sáng, phóng to và giữ skeleton: 12 điểm visible, ID 1–5 `occluded`, đủ scope. Reviewer ban đầu nhận định nhầm đầu ngoài khung; đã ghi lại trong review log.
- **d22_wb05, trẻ trong ghế em bé**: lượt đầu để ID 1–5 `outside` nên không đủ scope; sửa mũi visible, mắt/tai occluded vì tay cầm che.
- **d22_wb20, trẻ S5**: reviewer nghi vai/khuỷu/cổ tay lệch 10–22 px, nhưng lượt 2 độc lập đặt các điểm này trùng lượt 1 trong ≤8 px nên giữ nguyên.
- Cổ chân ra ngoài khung để `outside` ở wb01, wb03, wb08 (S5), wb09.
- Không có người nào trong 8 ảnh pose bị loại vì thiếu scope.

## QC và quyết định bàn giao

- Phiếu QC 4: [qc/qc_form.csv](../../qc/qc_form.csv) — 8/8 mục `yes`, mỗi mục có ảnh và box làm bằng chứng.
- Review log: [qc/review_log.csv](../../qc/review_log.csv).

**Đề xuất: Release.** Căn cứ:

1. Bản OMS cuối qua schema, 0 ERROR, đủ 20 ảnh; bản pose đủ 8 ảnh, 10 skeleton đủ 17 ID, seat khớp box.
2. Lỗi lặp cùng kiểu đã phát hiện (belt trẻ, 6 box) đều đã sửa trong bản cuối; không còn kiểu lỗi nào lặp từ 3 đơn vị.
3. Mọi trẻ đều có box `age=child`, `can_review` bật; không có trẻ bị bỏ sót hoặc gán thành người lớn khi đối chiếu ảnh và lượt 2.
4. 5 ảnh OMS và 3 ảnh pose có hai lượt độc lập; mọi bất đồng đã chốt kèm lý do.

Rủi ro còn lại, để Coach đối chiếu với gold: các ảnh rất tối wb01 (belt unknown), wb13 (box trẻ và đầu occluded), wb18 (child_seat S5 trống) có thể lệch IoU; nhóm chưa có gold nên tỷ lệ lỗi box là ước lượng. Nếu gold cho tỷ lệ lỗi trên 5% hoặc thuộc tính dưới 98%, quyết định chuyển Hold theo [rubric](../../RUBRIC.md#release-hold-và-rework).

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
