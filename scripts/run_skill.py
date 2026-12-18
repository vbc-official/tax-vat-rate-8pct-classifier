#!/usr/bin/env python3
"""Python runner and input validator for tax-vat-rate-8pct-classifier."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "028",
  "slug": "tax-vat-rate-8pct-classifier",
  "title": "Phân loại thuế suất GTGT 0/5/8/10/KCT và Phụ lục giảm thuế NĐ 174/2025",
  "description": "Phân loại chính xác thuế suất GTGT (Không chịu thuế, 0%, 5%, 8%, 10%) cho từng nhóm hàng hóa dịch vụ năm 2026 và hướng dẫn lập Phụ lục giảm thuế GTGT theo Nghị định 174/2025/NĐ-CP.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Danh mục hàng hóa, dịch vụ",
      "detail": "Tên hàng hóa dịch vụ, mô tả chi tiết, bản chất giao dịch và mã HS (nếu nhập khẩu)."
    },
    {
      "field": "Mã ngành sản phẩm theo QĐ 43",
      "detail": "Mã ngành sản phẩm cấp 7 hoặc mô tả nhóm ngành kinh doanh của doanh nghiệp."
    },
    {
      "field": "Loại khách hàng & nơi tiêu dùng",
      "detail": "Bán nội địa, bán cho doanh nghiệp chế xuất (DNCX) hay xuất khẩu ra nước ngoài."
    },
    {
      "field": "Phương pháp tính thuế",
      "detail": "Doanh nghiệp nộp thuế theo phương pháp khấu trừ (giảm xuống 8%) hay trực tiếp trên doanh thu (giảm 20% mức tỷ lệ %)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định đối tượng Không chịu thuế (KCT) và 0%",
      "actions": [
        "Kiểm tra hàng hóa dịch vụ có thuộc 26 nhóm KCT (phần mềm xuất khẩu/nội địa, giáo dục, y tế, nông sản chưa chế biến...) hay không.",
        "Với hàng xuất khẩu và bán vào khu phi thuế quan, kiểm tra đủ 4 điều kiện (hợp đồng, tờ khai hải quan, chứng từ thanh toán qua ngân hàng, hóa đơn) để áp 0%."
      ]
    },
    {
      "stepTitle": "Kiểm tra nhóm thuế suất ưu đãi 5%",
      "actions": [
        "Đối chiếu danh mục hàng hóa dịch vụ chịu thuế 5% theo Luật Thuế GTGT 48/2024/QH15 (nước sạch, phân bón, thiết bị y tế, nông lâm thủy sản ở khâu thương mại...).",
        "Lưu ý nhóm 5% giữ nguyên thuế suất 5%, không thuộc diện giảm xuống 8% hoặc giảm thêm."
      ]
    },
    {
      "stepTitle": "Sàng lọc nhóm 10% được giảm xuống 8% theo NĐ 174/2025",
      "actions": [
        "Chỉ các mặt hàng đang áp dụng thuế suất 10% mới thuộc diện xem xét giảm xuống 8%.",
        "Tra cứu mã ngành sản phẩm đối chiếu với các Phụ lục loại trừ (viễn thông, công nghệ thông tin, tài chính ngân hàng, chứng khoán, bảo hiểm, bất động sản, kim loại, khai khoáng trừ than, hàng chịu TTĐB trừ xăng...)."
      ]
    },
    {
      "stepTitle": "Xuất hóa đơn và tách dòng thuế suất rõ ràng",
      "actions": [
        "Trên cùng một hóa đơn nếu có nhiều mức thuế suất (ví dụ 8% và 10%), bắt buộc khai báo riêng từng dòng hàng hóa với thuế suất tương ứng.",
        "Nếu dùng phương pháp trực tiếp, ghi rõ trên hóa đơn phần tiền được giảm 20% mức tỷ lệ %."
      ]
    },
    {
      "stepTitle": "Lập Phụ lục giảm thuế GTGT kèm tờ khai 01/GTGT",
      "actions": [
        "Tổng hợp toàn bộ giá trị HHDV bán ra được giảm thuế 8% vào Phụ lục giảm thuế GTGT (mẫu quy định tại NĐ 174/2025/NĐ-CP).",
        "Đối chiếu tổng doanh thu và số thuế được giảm trên Phụ lục khớp với bảng kê bán ra và chỉ tiêu [32a] trên tờ khai 01/GTGT."
      ]
    }
  ],
  "rules": [
    "Chỉ hàng hóa dịch vụ đang áp thuế suất 10% và KHÔNG nằm trong Phụ lục loại trừ mới được giảm còn 8%.",
    "Số thuế GTGT được giảm (phương pháp khấu trừ) = Giá tính thuế x (10% - 8%) = Giá tính thuế x 2%.",
    "Hàng hóa dịch vụ áp dụng thuế suất 5% giữ nguyên 5%, không giảm thêm xuống 3%."
  ],
  "pitfalls": [
    "Xuất nhầm thuế suất 8% cho dịch vụ CNTT, phần mềm không thuộc KCT, dịch vụ tài chính, bất động sản hoặc hàng chịu thuế TTĐB thuộc danh mục loại trừ.",
    "Ghi chung một mức thuế suất hoặc quên lập Phụ lục giảm thuế GTGT nộp kèm tờ khai 01/GTGT.",
    "Áp dụng nhầm thuế suất 0% cho dịch vụ xuất khẩu nhưng khách hàng tiêu dùng tại Việt Nam."
  ],
  "checklist": [
    "Bảng mapping mã hàng hóa dịch vụ với thuế suất GTGT (KCT, 0%, 5%, 8%, 10%) và mã ngành QĐ 43.",
    "Phụ lục giảm thuế GTGT theo NĐ 174/2025/NĐ-CP đính kèm tờ khai 01/GTGT.",
    "Checklist kiểm tra 4 điều kiện áp dụng thuế suất 0% cho hàng xuất khẩu.",
    "Thông báo cập nhật danh mục thuế suất trên phần mềm bán hàng và HĐĐT."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
