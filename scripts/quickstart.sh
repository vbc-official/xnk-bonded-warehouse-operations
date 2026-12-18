#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="273"
SKILL_SLUG="xnk-bonded-warehouse-operations"
REPO_URL="https://github.com/vbc-official/xnk-bonded-warehouse-operations.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Nguồn gốc & Loại hàng gửi kho" "Hàng từ nước ngoài đưa vào kho hay hàng từ nội địa/DNCX đưa vào kho ngoại quan."
  printf '  - %s: %s\n' "Hợp đồng thuê Kho ngoại quan" "Hợp đồng ký với chủ kinh doanh kho ngoại quan được Tổng cục Hải quan cấp phép."
  printf '  - %s: %s\n' "Mục đích lưu kho & thời gian dự kiến" "Lưu trữ chờ xuất đi nước thứ 3, chờ nhập vào nội địa từng phần, hay thực hiện đóng gói/gia cố bao bì."
  printf '  - %s: %s\n' "Phương án chuyển quyền sở hữu (nếu có)" "Bán hàng ngay trong kho ngoại quan cho đối tác khác."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sơ đồ quy trình thủ tục đưa hàng vào và lấy hàng ra khỏi Kho ngoại quan (từ nước ngoài & từ nội địa)."
  printf '%s\n' "2. [ ] Danh mục các dịch vụ giá trị gia tăng được phép thực hiện trong Kho ngoại quan."
  printf '%s\n' "3. [ ] Bảng theo dõi thời hạn lưu kho 12 tháng và thủ tục gia hạn."
  printf '%s\n' "4. [ ] Checklist chứng từ chuyển quyền sở hữu hoặc nhập khẩu từng phần từ Kho ngoại quan."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
