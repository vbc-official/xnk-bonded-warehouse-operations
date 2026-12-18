#!/usr/bin/env python3
"""Python runner and input validator for xnk-bonded-warehouse-operations."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "273",
  "slug": "xnk-bonded-warehouse-operations",
  "title": "Vận hành thủ tục gửi hàng và xuất nhập qua Kho ngoại quan",
  "description": "Hướng dẫn quy trình gửi hàng hóa vào Kho ngoại quan (Bonded Warehouse), thực hiện các dịch vụ gia tăng trong kho (đóng gói, phân loại, ghép hàng) và thủ tục xuất ra nước ngoài hoặc nhập khẩu vào nội địa Việt Nam.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Nguồn gốc & Loại hàng gửi kho",
      "detail": "Hàng từ nước ngoài đưa vào kho hay hàng từ nội địa/DNCX đưa vào kho ngoại quan."
    },
    {
      "field": "Hợp đồng thuê Kho ngoại quan",
      "detail": "Hợp đồng ký với chủ kinh doanh kho ngoại quan được Tổng cục Hải quan cấp phép."
    },
    {
      "field": "Mục đích lưu kho & thời gian dự kiến",
      "detail": "Lưu trữ chờ xuất đi nước thứ 3, chờ nhập vào nội địa từng phần, hay thực hiện đóng gói/gia cố bao bì."
    },
    {
      "field": "Phương án chuyển quyền sở hữu (nếu có)",
      "detail": "Bán hàng ngay trong kho ngoại quan cho đối tác khác."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện hàng hóa được phép gửi Kho ngoại quan",
      "actions": [
        "Xác minh hàng hóa không thuộc danh mục cấm gửi kho ngoại quan (hàng giả mạo nhãn hiệu/xuất xứ Việt Nam, hàng cấm XNK, hàng dễ gây cháy nổ/ô nhiễm nếu kho không đạt chuẩn).",
        "Ký hợp đồng thuê kho ngoại quan và kiểm tra định mức lưu kho."
      ]
    },
    {
      "stepTitle": "Làm thủ tục hải quan đưa hàng vào Kho ngoại quan",
      "actions": [
        "Nếu hàng từ nước ngoài đưa vào: Khai tờ khai vận chuyển độc lập (chuyển cửa khẩu từ cảng biển/sân bay về kho ngoại quan) và tờ khai nhập kho ngoại quan (C11).",
        "Nếu hàng từ nội địa đưa vào chờ xuất: Mở tờ khai xuất khẩu (B11/E62...) và làm thủ tục đưa vào kho ngoại quan."
      ]
    },
    {
      "stepTitle": "Quản lý hoạt động trong Kho ngoại quan và thời hạn lưu giữ",
      "actions": [
        "Thực hiện các dịch vụ được phép dưới sự giám sát của hải quan kho: gia cố bao bì, phân loại, lấy mẫu, đóng ghép container.",
        "Theo dõi thời hạn lưu kho tối đa: 12 tháng kể từ ngày gửi vào kho (có thể xin gia hạn 1 lần không quá 12 tháng nếu có lý do chính đáng)."
      ]
    },
    {
      "stepTitle": "Làm thủ tục đưa hàng ra khỏi Kho ngoại quan",
      "actions": [
        "Xuất ra nước ngoài: Khai tờ khai xuất kho ngoại quan (C21) và vận chuyển ra cửa khẩu xuất (không phải nộp thuế NK/XK).",
        "Nhập vào nội địa Việt Nam: Mở tờ khai nhập khẩu (A11/A12...), nộp đầy đủ thuế nhập khẩu, VAT và thực hiện kiểm tra chuyên ngành như hàng nhập khẩu thông thường."
      ]
    },
    {
      "stepTitle": "Thanh khoản và đối chiếu tồn kho với Hải quan quản lý kho",
      "actions": [
        "Đối chiếu định kỳ lượng hàng nhập - xuất - tồn tại kho ngoại quan giữa chủ hàng, chủ kho và hệ thống hải quan.",
        "Xử lý kịp thời hàng tồn đọng quá hạn hoặc hư hỏng theo đúng quy định giám sát hải quan."
      ]
    }
  ],
  "rules": [
    "Thời hạn gửi kho ngoại quan: Tối đa 12 tháng + gia hạn tối đa 12 tháng (tổng không quá 24 tháng).",
    "Hàng hóa từ nước ngoài gửi kho ngoại quan CHƯA phải nộp thuế nhập khẩu và thuế VAT tại thời điểm nhập kho; chỉ nộp thuế khi thực tế nhập vào thị trường nội địa Việt Nam.",
    "Hàng hóa đưa vào kho ngoại quan nếu bán chuyển quyền sở hữu ngay trong kho phải làm thủ tục thông báo/khai báo với Chi cục Hải quan quản lý kho."
  ],
  "pitfalls": [
    "Hiểu nhầm rằng đưa hàng vào Kho ngoại quan là đã hoàn thành nghĩa vụ xuất khẩu để được hoàn thuế GTGT đối với mọi trường hợp (thực tế phải đáp ứng đủ điều kiện thực xuất hoặc quy định cụ thể của luật thuế).",
    "Để hàng trong kho quá hạn 12 tháng mà không làm đơn gia hạn, dẫn đến bị hải quan thanh lý hoặc xử phạt.",
    "Tự ý bóc tách, thay đổi nhãn mác xuất xứ (Origin) trong kho ngoại quan trái phép - hành vi gian lận xuất xứ bị xử lý hình sự/hành chính rất nặng."
  ],
  "checklist": [
    "Sơ đồ quy trình thủ tục đưa hàng vào và lấy hàng ra khỏi Kho ngoại quan (từ nước ngoài & từ nội địa).",
    "Danh mục các dịch vụ giá trị gia tăng được phép thực hiện trong Kho ngoại quan.",
    "Bảng theo dõi thời hạn lưu kho 12 tháng và thủ tục gia hạn.",
    "Checklist chứng từ chuyển quyền sở hữu hoặc nhập khẩu từng phần từ Kho ngoại quan."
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
