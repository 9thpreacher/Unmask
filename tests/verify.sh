#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_FILE="$ROOT_DIR/unmask/SKILL.md"
SCI_REF="$ROOT_DIR/unmask/references/science-frameworks.md"
ZH_REF="$ROOT_DIR/unmask/references/zh-patterns.md"
BENCHMARK="$ROOT_DIR/tests/benchmark.md"

echo "=== Unmask Verification Gatekeeper ==="

for f in "$SKILL_FILE" "$SCI_REF" "$ZH_REF" "$BENCHMARK"; do
  if [ ! -f "$f" ]; then
    echo "[FAIL] Missing required file: $f"
    exit 1
  fi
done
echo "[OK] All required files exist."

if ! grep -q "9thpreacher" "$SKILL_FILE" || ! grep -q "CC BY-NC-SA 4.0" "$SKILL_FILE"; then
  echo "[FAIL] Missing attribution (9thpreacher / CC BY-NC-SA 4.0) in SKILL.md"
  exit 1
fi
echo "[OK] Attribution verified in SKILL.md."

if ! command -v ollama >/dev/null 2>&1; then
  echo "[FAIL] ollama CLI not found."
  exit 1
fi

echo "[INFO] Running smoke test with ollama/gemma4:12b on Sample 3 (Book)..."
SKILL_PROMPT="$(cat "$SKILL_FILE")"
BOOK_SAMPLE="$(awk '/^## Sample 3:/{flag=1} flag{print}' "$BENCHMARK")"

OUTPUT="$(ollama run gemma4:12b "${SKILL_PROMPT}

请严格按照上述规则分析以下文本：
${BOOK_SAMPLE}")"

echo "--- Model Output (Book Sample) ---"
echo "$OUTPUT"
echo "----------------------------------"

for section in "一、 核心提炼" "二、 作者意图反推" "三、 结构拆解" "四、 逻辑拆解"; do
  if ! echo "$OUTPUT" | grep -q "$section"; then
    echo "[FAIL] Missing required section: $section"
    exit 1
  fi
done

echo "[OK] All 4 mandatory sections present in smoke test output."
