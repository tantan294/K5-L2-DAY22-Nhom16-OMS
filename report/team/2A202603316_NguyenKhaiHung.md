# Báo cáo cá nhân Day 22 OMS — Nguyễn Khải Hưng

## Phần việc phụ trách

Người B. Gán OMS từ ảnh trống d22_wb06–d22_wb10. Gán pose 17 điểm trên d22_wb08, wb09, wb13, wb20; với wb13 và wb20 thống nhất seat với người sửa OMS (Bùi Sỹ Tùng).

## Đóng góp và kiểm chéo

Tôi gán mới OMS trên d22_wb06–wb10 (9 box) và 5 skeleton pose trên d22_wb08, wb09, wb13, wb20. Trước khi bàn giao, tôi tự kiểm bằng checker của lab và ảnh vẽ đè nhãn. Sau khi rà, tôi nới box bé gái ở wb08 cho đủ mũi giày, bật `occluded` cho `child_seat` bị bé che và chuyển một điểm mắt bị tóc che sang `occluded`.

Ca đã giải quyết: ở wb13, em bé nằm ngược và ảnh rất tối nên ban đầu 8 cặp điểm của tôi bị đảo trái/phải. Checker không báo lỗi này. Tôi đã đổi lại bằng script theo quy ước phía ảnh (ID chẵn bên phải ảnh), rồi export và kiểm lại.

## Bằng chứng

- d22_wb13.jpg: skeleton seat S3, ca đảo trái/phải.
- d22_wb08.jpg: box `person` S3 (`age=child`, `can_review=true`) và `child_seat` S3 (`occluded`).
- d22_wb20.jpg: skeleton seat S5.
