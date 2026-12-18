# Phân loại thuế suất GTGT 0/5/8/10/KCT và Phụ lục giảm thuế NĐ 174/2025

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-vat-rate-8pct-classifier` | **Giấy phép:** MIT

Phân loại chính xác thuế suất GTGT (Không chịu thuế, 0%, 5%, 8%, 10%) cho từng nhóm hàng hóa dịch vụ năm 2026 và hướng dẫn lập Phụ lục giảm thuế GTGT theo Nghị định 174/2025/NĐ-CP.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Phân loại thuế suất GTGT 0/5/8/10/KCT và Phụ lục giảm thuế NĐ 174/2025** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp bán đa dạng hàng hóa, dịch vụ cần rà soát thuế suất GTGT trước khi xuất hóa đơn điện tử.
- Kê khai giảm thuế GTGT từ 10% xuống 8% trong năm 2026 và lập Phụ lục giảm thuế GTGT kèm tờ khai 01/GTGT.
- Kiểm tra danh mục hàng hóa dịch vụ loại trừ không được giảm xuống 8% (viễn thông, tài chính, bất động sản, kim loại, sản phẩm chịu TTĐB...).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-vat-rate-8pct-classifier` để thực hiện: Phân loại thuế suất GTGT 0/5/8/10/KCT và Phụ lục giảm thuế NĐ 174/2025."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Phân loại thuế suất GTGT 0/5/8/10/KCT và Phụ lục giảm thuế NĐ 174/2025."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Phân loại thuế suất GTGT 0/5/8/10/KCT và Phụ lục giảm thuế NĐ 174/2025."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị quyết của Quốc hội về tiếp tục giảm 2% thuế suất thuế GTGT và Nghị định 174/2025/NĐ-CP quy định chính sách giảm thuế GTGT năm 2025 - 2026.
- Luật Thuế GTGT 48/2024/QH15 về đối tượng không chịu thuế, thuế suất 0%, 5% và 10%.
- Quyết định 43/2018/QĐ-TTg về Hệ thống ngành sản phẩm Việt Nam dùng để tra cứu mã ngành sản phẩm thuộc Phụ lục I, II, III.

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
| **Danh mục hàng hóa, dịch vụ** | Tên hàng hóa dịch vụ, mô tả chi tiết, bản chất giao dịch và mã HS (nếu nhập khẩu). |
| **Mã ngành sản phẩm theo QĐ 43** | Mã ngành sản phẩm cấp 7 hoặc mô tả nhóm ngành kinh doanh của doanh nghiệp. |
| **Loại khách hàng & nơi tiêu dùng** | Bán nội địa, bán cho doanh nghiệp chế xuất (DNCX) hay xuất khẩu ra nước ngoài. |
| **Phương pháp tính thuế** | Doanh nghiệp nộp thuế theo phương pháp khấu trừ (giảm xuống 8%) hay trực tiếp trên doanh thu (giảm 20% mức tỷ lệ %). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Danh mục hàng hóa, dịch vụ": "<Tên hàng hóa dịch vụ, mô tả chi tiết, bản chất g>",
  "Mã ngành sản phẩm theo QĐ 43": "<Mã ngành sản phẩm cấp 7 hoặc mô tả nhóm ngành ki>",
  "Loại khách hàng & nơi tiêu dùng": "<Bán nội địa, bán cho doanh nghiệp chế xuất (DNCX>",
  "Phương pháp tính thuế": "<Doanh nghiệp nộp thuế theo phương pháp khấu trừ >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định đối tượng Không chịu thuế (KCT) và 0%
  - Kiểm tra hàng hóa dịch vụ có thuộc 26 nhóm KCT (phần mềm xuất khẩu/nội địa, giáo dục, y tế, nông sản chưa chế biến...) hay không.
  - Với hàng xuất khẩu và bán vào khu phi thuế quan, kiểm tra đủ 4 điều kiện (hợp đồng, tờ khai hải quan, chứng từ thanh toán qua ngân hàng, hóa đơn) để áp 0%.

### Bước 2: Kiểm tra nhóm thuế suất ưu đãi 5%
  - Đối chiếu danh mục hàng hóa dịch vụ chịu thuế 5% theo Luật Thuế GTGT 48/2024/QH15 (nước sạch, phân bón, thiết bị y tế, nông lâm thủy sản ở khâu thương mại...).
  - Lưu ý nhóm 5% giữ nguyên thuế suất 5%, không thuộc diện giảm xuống 8% hoặc giảm thêm.

### Bước 3: Sàng lọc nhóm 10% được giảm xuống 8% theo NĐ 174/2025
  - Chỉ các mặt hàng đang áp dụng thuế suất 10% mới thuộc diện xem xét giảm xuống 8%.
  - Tra cứu mã ngành sản phẩm đối chiếu với các Phụ lục loại trừ (viễn thông, công nghệ thông tin, tài chính ngân hàng, chứng khoán, bảo hiểm, bất động sản, kim loại, khai khoáng trừ than, hàng chịu TTĐB trừ xăng...).

### Bước 4: Xuất hóa đơn và tách dòng thuế suất rõ ràng
  - Trên cùng một hóa đơn nếu có nhiều mức thuế suất (ví dụ 8% và 10%), bắt buộc khai báo riêng từng dòng hàng hóa với thuế suất tương ứng.
  - Nếu dùng phương pháp trực tiếp, ghi rõ trên hóa đơn phần tiền được giảm 20% mức tỷ lệ %.

### Bước 5: Lập Phụ lục giảm thuế GTGT kèm tờ khai 01/GTGT
  - Tổng hợp toàn bộ giá trị HHDV bán ra được giảm thuế 8% vào Phụ lục giảm thuế GTGT (mẫu quy định tại NĐ 174/2025/NĐ-CP).
  - Đối chiếu tổng doanh thu và số thuế được giảm trên Phụ lục khớp với bảng kê bán ra và chỉ tiêu [32a] trên tờ khai 01/GTGT.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Chỉ hàng hóa dịch vụ đang áp thuế suất 10% và KHÔNG nằm trong Phụ lục loại trừ mới được giảm còn 8%.
- Số thuế GTGT được giảm (phương pháp khấu trừ) = Giá tính thuế x (10% - 8%) = Giá tính thuế x 2%.
- Hàng hóa dịch vụ áp dụng thuế suất 5% giữ nguyên 5%, không giảm thêm xuống 3%.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Xuất nhầm thuế suất 8% cho dịch vụ CNTT, phần mềm không thuộc KCT, dịch vụ tài chính, bất động sản hoặc hàng chịu thuế TTĐB thuộc danh mục loại trừ.
- [!] Ghi chung một mức thuế suất hoặc quên lập Phụ lục giảm thuế GTGT nộp kèm tờ khai 01/GTGT.
- [!] Áp dụng nhầm thuế suất 0% cho dịch vụ xuất khẩu nhưng khách hàng tiêu dùng tại Việt Nam.

### Checklist đầu ra bắt buộc
- [ ] Bảng mapping mã hàng hóa dịch vụ với thuế suất GTGT (KCT, 0%, 5%, 8%, 10%) và mã ngành QĐ 43.
- [ ] Phụ lục giảm thuế GTGT theo NĐ 174/2025/NĐ-CP đính kèm tờ khai 01/GTGT.
- [ ] Checklist kiểm tra 4 điều kiện áp dụng thuế suất 0% cho hàng xuất khẩu.
- [ ] Thông báo cập nhật danh mục thuế suất trên phần mềm bán hàng và HĐĐT.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-vat-rate-8pct-classifier.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-vat-rate-8pct-classifier` (Windows) hoặc `~/.gemini/config/plugins/tax-vat-rate-8pct-classifier` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-vat-rate-8pct-classifier/` vào `.agents/skills/tax-vat-rate-8pct-classifier` hoặc `.claude/skills/tax-vat-rate-8pct-classifier`.

### Cấu trúc tệp trong Repository
```text
tax-vat-rate-8pct-classifier/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-vat-rate-8pct-classifier/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
