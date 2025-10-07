"""
檔案說明：
schedule_maintenance.py
根據預測與異常偵測安排預防性維護。
劇情比喻：龍哥提前打疫苗，保護設備健康。
"""

predicted_anomalies = {"Machine_A": False, "Machine_B": True}

for machine, need_maintain in predicted_anomalies.items():
    action = "安排維護" if need_maintain else "維持運作"
    print(f"{machine}: {action}")
