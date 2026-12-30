# Smooth Dynamic Island

**[Tải bản Windows 11 x64](https://github.com/Tin60giay/smooth-dynamic-island/releases/latest/download/Smooth-Dynamic-Island-win-x64.zip)** · [Các bản phát hành](https://github.com/Tin60giay/smooth-dynamic-island/releases) · [Dự án gốc](https://github.com/fursonek/smooth) · [Bản quyền](NOTICE.md)

Bản tùy biến của [Tin60giay](https://github.com/Tin60giay), phát triển từ **[Smooth](https://github.com/fursonek/smooth) của fursonek và cộng đồng đóng góp**. Smooth thay thế thanh tác vụ và menu Start trên Windows 11. Bản fork độc lập này đưa nút trung tâm lên mép trên màn hình và sửa cách Start lọc ứng dụng khi dùng bộ gõ tiếng Việt.

![Trình phát nhạc có nút thu gọn nằm giữa mép trên, các tiện ích và ứng dụng nằm ở thanh dưới](docs/images/dynamic-island.png)

*Ảnh dựng bằng chế độ xem trước của Smooth với dữ liệu mẫu.*

## Những thay đổi trong bản này

| Tính năng | Cách dùng |
| --- | --- |
| Dynamic Island | Khi thanh tác vụ ở dưới, nút trung tâm mặc định nằm giữa mép trên. Không còn nút trùng ở dưới. Bảng điều khiển mở xuống dưới và thanh ứng dụng giữ nguyên vị trí. |
| Thu gọn thủ công | Khi cần bấm vào tab trình duyệt, nhấn **⌃** bên phải. Chỉ còn một vạch màu sát mép trên, không có quầng đen bên dưới. Bấm vào vạch để mở lại. Từng màn hình có thể thu gọn riêng. |
| Tự động ẩn | Mặc định luôn hiện. Vào **Cài đặt → Tiện ích → Nút trung tâm → Tự động ẩn** để chọn **Khi che cửa sổ** hoặc **Luôn luôn**. Đưa chuột lên sát mép trên để xem lại khi tự ẩn. |
| Tìm ứng dụng bằng tiếng Việt | Nhấn **Win** và gõ `za`. Nếu đã cài Zalo, Start có thể lọc ra Zalo ngay khi chữ vẫn còn gạch dưới. Hủy phần đang gõ sẽ trả kết quả về truy vấn trước. Tính năng tìm không dấu có sẵn của Smooth vẫn hoạt động, ví dụ `coc` tìm được Cốc Cốc. |

Muốn đưa nút về thanh dưới, mở **Cài đặt → Tiện ích**, tìm **Nút trung tâm** trong danh sách vị trí và chọn **Giữa**. Chọn **Trên cùng** để bật lại. Nếu máy đã có cấu hình Smooth, hãy kiểm tra vị trí này sau khi mở.

## Chạy thử và thoát

1. Tải và giải nén `Smooth-Dynamic-Island-win-x64.zip`. Nếu Smooth đang chạy, hãy thoát bản đó trước.
2. Mở PowerShell trong thư mục vừa giải nén. Chạy `.\smooth.exe --try` để xem cạnh thanh tác vụ Windows. Chế độ này nhường phím Windows cho hệ thống.
3. Để dùng Start của Smooth, thoát bản thử bằng `.\smooth.exe --quit` rồi mở `smooth.exe` bình thường. Không cần quyền quản trị.
4. Dùng `.\smooth.exe --quit` để thoát. Nếu thanh tác vụ Windows chưa trở lại, chạy `.\smooth.exe --restore`.

**Dữ liệu** · Theo mặc định, bản này dùng chung `%LOCALAPPDATA%\Smooth` với bản gốc. Sao lưu thư mục đó trước khi chuyển bản nếu bạn muốn giữ cấu hình riêng. Để dùng thư mục riêng, chạy dòng sau trong PowerShell trước khi mở Smooth từ cùng cửa sổ.

```powershell
$env:SMOOTH_HOME = "$env:LOCALAPPDATA\Smooth-Dynamic-Island"
```

**Xác minh** · Bản x64 này được biên dịch cục bộ và chưa ký số. Dùng `Get-FileHash .\Smooth-Dynamic-Island-win-x64.zip -Algorithm SHA256` rồi đối chiếu với `SHA256SUMS.txt` trên trang phát hành. Nếu mã khác nhau, hãy dừng lại. Tải các bản ZIP mới từ mục Releases của fork. Trình kiểm tra cập nhật trong ứng dụng cũng trỏ về fork và chỉ nhận các bản có tệp thực thi tương thích.

## Mã nguồn và giấy phép

Bản **0.7.0 Island 1** ngày **30/12/2026** dựa trên [Smooth 0.7.0 tại `56b6bcc`](https://github.com/fursonek/smooth/commit/56b6bcc74ead21c4f1a7fa2fb39cb33ca199ed67). Xem [mã nguồn đúng bản phát hành](https://github.com/Tin60giay/smooth-dynamic-island/tree/island-0.7.0-1), [các thay đổi](https://github.com/Tin60giay/smooth-dynamic-island/compare/56b6bcc74ead21c4f1a7fa2fb39cb33ca199ed67...island-0.7.0-1) và [hướng dẫn biên dịch](NOTICE.md#build).

Chương trình được phân phối theo [GNU GPL phiên bản 3](LICENSE) (`GPL-3.0-only`), không kèm bảo hành. Bản quyền mã gốc thuộc các tác giả Smooth. Xem [ghi công và giấy phép thành phần](NOTICE.md), [README gốc](README.upstream.md) và [lịch sử phiên bản gốc](CHANGELOG.md). Các liên kết tải trong README gốc dẫn đến bản của fursonek.

**English** · An independent Windows 11 x64 fork of [fursonek/smooth](https://github.com/fursonek/smooth). The pill sits at the top center, folds to a thin handle, and optionally hides when a window reaches it. Start filters apps during Vietnamese IME composition. [Download the ZIP](https://github.com/Tin60giay/smooth-dynamic-island/releases/latest) and extract it. Run `smooth.exe --try` to preview or `smooth.exe` to use the shell. Exit with `smooth.exe --quit`.
