# Vận hành thủ tục gửi hàng và xuất nhập qua Kho ngoại quan

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Kho độc lập:** `vbc-official/xnk-bonded-warehouse-operations` | **Giấy phép:** MIT

Hướng dẫn quy trình gửi hàng hóa vào Kho ngoại quan (Bonded Warehouse), thực hiện các dịch vụ gia tăng trong kho (đóng gói, phân loại, ghép hàng) và thủ tục xuất ra nước ngoài hoặc nhập khẩu vào nội địa Việt Nam.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Vận hành thủ tục gửi hàng và xuất nhập qua Kho ngoại quan** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi doanh nghiệp muốn nhập hàng về Việt Nam trước để làm trung tâm phân phối khu vực nhưng chưa muốn nộp thuế nhập khẩu ngay (hoặc chờ tìm khách mua nội địa/xuất đi nước thứ 3).
- Khi hàng hóa từ Việt Nam chuẩn bị xuất khẩu nhưng cần tập kết, chia tách, đóng gói lại tại kho ngoại quan trước khi lên tàu.
- Khi hàng nhập khẩu chưa có đủ giấy phép/kiểm tra chuyên ngành muốn gửi tạm vào kho ngoại quan để tránh phí DEM/DET tại cảng.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `xnk-bonded-warehouse-operations` để thực hiện: Vận hành thủ tục gửi hàng và xuất nhập qua Kho ngoại quan."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Vận hành thủ tục gửi hàng và xuất nhập qua Kho ngoại quan."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Vận hành thủ tục gửi hàng và xuất nhập qua Kho ngoại quan."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Hải quan 2014 (Điều 61, 62, 63 về Kho ngoại quan).
- Nghị định 08/2015/NĐ-CP (Điều 83-88) và Thông tư 38/2015/TT-BTC (Điều 91 về thủ tục hải quan đối với hàng hóa đưa vào, đưa ra kho ngoại quan).
- Quyết định 1357/QĐ-TCHQ (mã loại hình C11, C21, C22...).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Nguồn gốc & Loại hàng gửi kho** | Hàng từ nước ngoài đưa vào kho hay hàng từ nội địa/DNCX đưa vào kho ngoại quan. |
| **Hợp đồng thuê Kho ngoại quan** | Hợp đồng ký với chủ kinh doanh kho ngoại quan được Tổng cục Hải quan cấp phép. |
| **Mục đích lưu kho & thời gian dự kiến** | Lưu trữ chờ xuất đi nước thứ 3, chờ nhập vào nội địa từng phần, hay thực hiện đóng gói/gia cố bao bì. |
| **Phương án chuyển quyền sở hữu (nếu có)** | Bán hàng ngay trong kho ngoại quan cho đối tác khác. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Nguồn gốc & Loại hàng gửi kho": "<Hàng từ nước ngoài đưa vào kho hay hàng từ nội đ>",
  "Hợp đồng thuê Kho ngoại quan": "<Hợp đồng ký với chủ kinh doanh kho ngoại quan đư>",
  "Mục đích lưu kho & thời gian dự kiến": "<Lưu trữ chờ xuất đi nước thứ 3, chờ nhập vào nội>",
  "Phương án chuyển quyền sở hữu (nếu có)": "<Bán hàng ngay trong kho ngoại quan cho đối tác k>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra điều kiện hàng hóa được phép gửi Kho ngoại quan
  - Xác minh hàng hóa không thuộc danh mục cấm gửi kho ngoại quan (hàng giả mạo nhãn hiệu/xuất xứ Việt Nam, hàng cấm XNK, hàng dễ gây cháy nổ/ô nhiễm nếu kho không đạt chuẩn).
  - Ký hợp đồng thuê kho ngoại quan và kiểm tra định mức lưu kho.

### Bước 2: Làm thủ tục hải quan đưa hàng vào Kho ngoại quan
  - Nếu hàng từ nước ngoài đưa vào: Khai tờ khai vận chuyển độc lập (chuyển cửa khẩu từ cảng biển/sân bay về kho ngoại quan) và tờ khai nhập kho ngoại quan (C11).
  - Nếu hàng từ nội địa đưa vào chờ xuất: Mở tờ khai xuất khẩu (B11/E62...) và làm thủ tục đưa vào kho ngoại quan.

### Bước 3: Quản lý hoạt động trong Kho ngoại quan và thời hạn lưu giữ
  - Thực hiện các dịch vụ được phép dưới sự giám sát của hải quan kho: gia cố bao bì, phân loại, lấy mẫu, đóng ghép container.
  - Theo dõi thời hạn lưu kho tối đa: 12 tháng kể từ ngày gửi vào kho (có thể xin gia hạn 1 lần không quá 12 tháng nếu có lý do chính đáng).

### Bước 4: Làm thủ tục đưa hàng ra khỏi Kho ngoại quan
  - Xuất ra nước ngoài: Khai tờ khai xuất kho ngoại quan (C21) và vận chuyển ra cửa khẩu xuất (không phải nộp thuế NK/XK).
  - Nhập vào nội địa Việt Nam: Mở tờ khai nhập khẩu (A11/A12...), nộp đầy đủ thuế nhập khẩu, VAT và thực hiện kiểm tra chuyên ngành như hàng nhập khẩu thông thường.

### Bước 5: Thanh khoản và đối chiếu tồn kho với Hải quan quản lý kho
  - Đối chiếu định kỳ lượng hàng nhập - xuất - tồn tại kho ngoại quan giữa chủ hàng, chủ kho và hệ thống hải quan.
  - Xử lý kịp thời hàng tồn đọng quá hạn hoặc hư hỏng theo đúng quy định giám sát hải quan.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thời hạn gửi kho ngoại quan: Tối đa 12 tháng + gia hạn tối đa 12 tháng (tổng không quá 24 tháng).
- Hàng hóa từ nước ngoài gửi kho ngoại quan CHƯA phải nộp thuế nhập khẩu và thuế VAT tại thời điểm nhập kho; chỉ nộp thuế khi thực tế nhập vào thị trường nội địa Việt Nam.
- Hàng hóa đưa vào kho ngoại quan nếu bán chuyển quyền sở hữu ngay trong kho phải làm thủ tục thông báo/khai báo với Chi cục Hải quan quản lý kho.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Hiểu nhầm rằng đưa hàng vào Kho ngoại quan là đã hoàn thành nghĩa vụ xuất khẩu để được hoàn thuế GTGT đối với mọi trường hợp (thực tế phải đáp ứng đủ điều kiện thực xuất hoặc quy định cụ thể của luật thuế).
- [!] Để hàng trong kho quá hạn 12 tháng mà không làm đơn gia hạn, dẫn đến bị hải quan thanh lý hoặc xử phạt.
- [!] Tự ý bóc tách, thay đổi nhãn mác xuất xứ (Origin) trong kho ngoại quan trái phép - hành vi gian lận xuất xứ bị xử lý hình sự/hành chính rất nặng.

### Checklist đầu ra bắt buộc
- [ ] Sơ đồ quy trình thủ tục đưa hàng vào và lấy hàng ra khỏi Kho ngoại quan (từ nước ngoài & từ nội địa).
- [ ] Danh mục các dịch vụ giá trị gia tăng được phép thực hiện trong Kho ngoại quan.
- [ ] Bảng theo dõi thời hạn lưu kho 12 tháng và thủ tục gia hạn.
- [ ] Checklist chứng từ chuyển quyền sở hữu hoặc nhập khẩu từng phần từ Kho ngoại quan.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/xnk-bonded-warehouse-operations.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\xnk-bonded-warehouse-operations` (Windows) hoặc `~/.gemini/config/plugins/xnk-bonded-warehouse-operations` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/xnk-bonded-warehouse-operations/` vào `.agents/skills/xnk-bonded-warehouse-operations` hoặc `.claude/skills/xnk-bonded-warehouse-operations`.

### Cấu trúc tệp trong Repository
```text
xnk-bonded-warehouse-operations/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/xnk-bonded-warehouse-operations/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
