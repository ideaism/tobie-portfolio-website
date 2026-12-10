#!/usr/bin/env bash
# 部署完跑一次：给刚上线的提交打留存标签，并在 docs/线上版本记录.md 记一行（2026-12-11 本人定：每一版线上版本都留存）。
#   tools/record_live.sh "这一版改了什么（一句话）"
# 只在本机打标签、写记录、提交记录这一个文件，不推送。推到 GitHub：git push origin main --tags
set -euo pipefail
export PYTHONUTF8=1
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
WHAT="${1:-}"
if [[ -z "$WHAT" ]]; then echo '用法：tools/record_live.sh "这一版改了什么（一句话）"'; exit 2; fi
if [[ -n "$(git status --porcelain)" ]]; then
  echo "停止：工作目录里有没提交的改动。上线传的是工作目录里的 dist/，先提交，标签才和线上对得上。"; exit 1
fi
SHA="$(git rev-parse --short HEAD)"
# 这台电脑的时区是 GMT，记录一律写北京时间
NOW="$(python3 -c "import datetime as d; print((d.datetime.now(d.timezone.utc)+d.timedelta(hours=8)).strftime('%Y-%m-%d %H:%M'))")"
TAG="live-$(echo "$NOW" | cut -c1-10 | tr -d '-')-$SHA"
if git rev-parse -q --verify "refs/tags/$TAG" >/dev/null; then echo "停止：标签 $TAG 已经有了。"; exit 1; fi
git tag -a "$TAG" -m "线上版本留存：$WHAT"
printf '| %s | `%s` | `%s` | %s |\n' "$NOW" "$TAG" "$SHA" "$WHAT" >> docs/线上版本记录.md
git add docs/线上版本记录.md
git commit -q -m "线上版本记录：$TAG"
echo "已打标签 $TAG，记录在 docs/线上版本记录.md。推到 GitHub：git push origin main --tags"
