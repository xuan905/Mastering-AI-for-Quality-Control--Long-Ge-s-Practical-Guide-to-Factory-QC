"""
檔案說明：
predictive_maintenance_dashboard.py
模擬智慧工廠設備監控與預測維護儀表板。
劇情比喻：龍哥像駕駛員，儀表板是導航，提前避開危險。
"""

# 模擬設備狀態
machine_status = {"A": 95, "B": 70, "C": 30}  # % 健康度
threshold = 50

print("==== 設備健康狀態監控 ====")
for machine, health in machine_status.items():
    status = "⚠️ 需要維護" if health < threshold else "✅ 正常"
    print(f"機器 {machine}: 健康度={health}, 狀態={status}")
