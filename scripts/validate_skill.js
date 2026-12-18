#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
