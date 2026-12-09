# Báo cáo cá nhân Day 22 OMS — Bùi Thanh Tân

## Phần việc phụ trách

Trưởng nhóm, reviewer (vai E). Cài gói class-b, chạy checker trên prelabel, chia gói việc và hướng dẫn CVAT local cho từng thành viên, viết `src/merge_cvat_xml.py` để gộp XML. Đối chiếu bản lượt 1 với bản độc lập lượt 2 (OMS d22_wb08, wb11, wb13, wb15, wb17; pose wb08, wb13, wb20), chốt `exports/after`, điền `qc/qc_form.csv`, đề xuất Release/Hold/Rework, viết báo cáo nhóm, chạy strip-metadata, verify-submission và tag.

## Đóng góp và kiểm chéo

- Cài gói `class-b-student`, chạy checker trên prelabel (3 ERROR, 1 REVIEW) và chuyển danh sách lỗi cho Bùi Sỹ Tùng; chuẩn bị gói ảnh, labels và hướng dẫn CVAT cho từng thành viên.
- Viết `src/merge_cvat_xml.py` và `tests/test_merge_cvat_xml.py` để gộp XML của từng người, kiểm tên ảnh, phạm vi, trùng, thiếu và kích thước theo manifest.
- Review toàn bộ 20 ảnh OMS và 8 ảnh pose trên ảnh gốc (tăng sáng ảnh tối), đối chiếu bản gán độc lập của Dương Trí Dũng với lượt đầu, ghi 25 mục trong `qc/review_log.csv`, điền `qc/qc_form.csv`, đề xuất Release.
- Ca đã giải quyết: belt của trẻ. Lượt đầu có cả `fastened` không thấy dây (wb04, wb05) lẫn `unknown` ở ảnh đủ sáng (wb15, wb17, wb18, wb20). Chốt quy tắc chung: không thấy dây ở vùng quan sát được thì `not_fastened`, chỉ để `unknown` khi tối hoặc bị che (wb01, wb05, wb13), tránh lỗi lặp cùng kiểu dẫn tới Rework.
- Tự sửa nhận định sai: ở wb13 ban đầu cho rằng đầu trẻ nằm ngoài khung; tăng sáng thấy vùng đầu tối ở đáy ghế nên giữ skeleton của Nguyễn Khải Hưng. Ở wb20 rút lại nhận định khớp lệch vì hai lượt độc lập trùng nhau trong ≤8 px.

## Bằng chứng

- `qc/review_log.csv`: các dòng reviewer Bùi Thanh Tân (wb03, wb04, wb05, wb08, wb10, wb11, wb13, wb15, wb17, wb18, wb20).
- `qc/qc_form.csv`: 8 mục QC 4.
- `reports/before`, `reports/after`, `reports/compare`: kết quả checker; `report/team/group_report.md` mục "Before/after và ca khó", "QC và quyết định bàn giao".
- `src/merge_cvat_xml.py`, `python -m pytest -q` (36 test pass).
