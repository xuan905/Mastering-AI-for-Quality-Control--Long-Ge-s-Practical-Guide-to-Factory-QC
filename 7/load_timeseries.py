"""
檔案說明：
load_timeseries.py
載入設備歷史運轉資料，建立時序資料集。
劇情比喻：龍哥收集病歷，AI 開始分析設備健康。
"""

# 模擬設備歷史數據 (每日運轉時間)
device_history = {
    "Machine_A": [24, 24, 23, 22, 24, 21, 24],
    "Machine_B": [24, 23, 24, 20, 22, 24, 23]
}

print("==== 設備歷史運轉數據 ====")
for machine, hours in device_history.items():
    print(f"{machine}: {hours}")
