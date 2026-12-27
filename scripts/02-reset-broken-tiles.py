"""
修復 2026-12-27 的黑色區塊。

當時用 BlueMap 5.29 渲染 Minecraft 26.4 的世界，存過檔的區塊全被誤判為「尚未生成」，
圖磚因此被刪除。區塊本身沒有再變動，所以升級後的 BlueMap 不會自動補畫。

這裡刪除那次渲染寫入的圖磚狀態，讓 BlueMap 重新渲染受影響的範圍。
重畫後的狀態檔時間會落在下列區間之外，因此重複執行不會有影響，修復後可直接移除本檔案。
"""
from datetime import datetime, timezone
from pathlib import Path

RSTATE_DIR = Path("web/maps/overworld/rstate")
BROKEN_FROM = datetime(2026, 12, 26, 19, 45, tzinfo=timezone.utc).timestamp()
BROKEN_UNTIL = datetime(2026, 12, 27, 4, 45, tzinfo=timezone.utc).timestamp()

removed = 0
for path in RSTATE_DIR.rglob("*.tiles.dat"):
	if BROKEN_FROM <= path.stat().st_mtime < BROKEN_UNTIL:
		path.unlink()
		removed += 1

print(f"✅ Reset {removed} broken tile-state file(s) in {RSTATE_DIR}.")
