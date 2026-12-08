# Báo cáo cá nhân Day 22 OMS — Trịnh Đức Hưng

## Phần việc phụ trách

Người A. Gán OMS từ ảnh trống d22_wb01–d22_wb05 (person, child_seat, item; seat, age, belt, can_review, occluded). Gán pose 17 điểm trên d22_wb01, wb03, wb04, wb05.

## Đóng góp và kiểm chéo

- Tạo hai task trên CVAT local: `class-b-Nhom16-OMS-A` (5 ảnh, segment 5) và `class-b-Nhom16-Pose-A` (4 ảnh, segment 4). Cả hai dùng overlap 0, sắp ảnh theo tên, JPEG gốc 960×640. Gán bằng Shape. Xuất CVAT for images 1.1 và gửi trưởng nhóm `A_oms.xml` và `A_pose.xml` để gộp vào `exports/before/`.
- Kết quả lượt đầu: 8 box OMS và 5 skeleton.

| Ảnh | OMS | Pose |
|---|---|---|
| d22_wb01 | 1 adult S3, belt `unknown` | 1 skeleton S3: 13 visible, 4 outside (ID 3, 5, 16, 17) |
| d22_wb02 | 1 adult S5, `not_fastened` | không yêu cầu |
| d22_wb03 | 2 adult S3 và S5, `not_fastened` | 2 skeleton: S3 có 13 visible, 2 occluded; S5 có 14 visible, 1 occluded |
| d22_wb04 | `child_seat` S3 và 1 child S3 | 1 skeleton S3: 15 visible, 2 outside (ID 3, 5) |
| d22_wb05 | `child_seat` S3 và 1 child S3 | 1 skeleton S3: 12 visible, 5 outside (ID 1–5) |

- **Ca đã giải quyết:** wb04 và wb05 có trẻ ngồi ghế trẻ. Mỗi ảnh có một box `child_seat` và một box `person` `age=child` riêng, cùng S3. Seat được gán theo vị trí hông, không suy từ tọa độ x.
- **Tự kiểm sau khi nộp, cần sửa trong bản after:**
  - Box trẻ 4404 (wb04) và 4406 (wb05) đang để `can_review=false`. Cần bật cờ này, nếu không checker sẽ báo `R_CHILD_REVIEW_FLAG`.
  - Skeleton 4479 (wb05) để cả 5 mốc đầu (ID 1–5) là `outside`, trong khi mặt bé vẫn nhìn thấy dưới tay cầm ghế. Vì vậy skeleton chưa đạt scope (cần ít nhất một mốc đầu visible hoặc occluded). Cần đặt lại các mốc này.
  - `belt=fastened` của hai box trẻ: ảnh không cho thấy rõ dây chéo vai–hông. Đề nghị reviewer xác nhận, hoặc đổi sang `unknown`.
- Kiểm chéo cho thành viên khác: _(điền ảnh hoặc job đã kiểm và kết quả, nếu có)_

## Bằng chứng

- Mã box OMS trong task `class-b-Nhom16-OMS-A`: 4399 (wb01), 4400 (wb02), 4401 và 4402 (wb03), 4403 và 4404 (wb04), 4405 và 4406 (wb05).
- Mã skeleton trong task `class-b-Nhom16-Pose-A`: 4407 (wb01), 4425 và 4443 (wb03), 4461 (wb04), 4479 (wb05).
- Tệp gửi trưởng nhóm: `work/parts/before/A_oms.xml` và `work/parts/before/A_pose.xml`, giữ trên máy. Bản gộp nằm ở `exports/before/oms.xml` và `exports/before/pose.xml` ([src/merge_cvat_xml.py](../../src/merge_cvat_xml.py)).
- Các bất đồng ở trên được ghi trong [qc/review_log.csv](../../qc/review_log.csv) và mục "Before/after và ca khó" của [group_report.md](group_report.md).
