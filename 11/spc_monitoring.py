"""
檔案說明：
spc_monitoring.py
建立統計製程管制圖 (SPC)，監控製程穩定性。
劇情比喻：龍哥像雷達操作員，及時發現異常。
"""

# 模擬每日缺陷數
daily_defects = [2, 3, 4, 2, 5, 3, 2]
UCL = 5  # 上控制界限
LCL = 1  # 下控制界限

print("==== SPC 控制圖 ====")
for day, defects in enumerate(daily_defects, start=1):
    status = "⚠️ 異常" if defects > UCL or defects < LCL else "✅ 正常"
    print(f"Day {day}: 缺陷數={defects}, 狀態={status}")
