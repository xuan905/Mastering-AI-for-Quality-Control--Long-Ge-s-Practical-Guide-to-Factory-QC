"""
檔案說明：
detect_anomalies.py
偵測設備異常波動，提前警示。
劇情比喻：龍哥像偵探，發現機器的小毛病。
"""

# 模擬異常判定
def detect_anomaly(hours):
    threshold = 21  # 小於21小時視為異常
    return ["異常" if h < threshold else "正常" for h in hours]

device_hours = [24, 24, 23, 22, 20]
status = detect_anomaly(device_hours)

print("==== 設備異常偵測 ====")
for i, s in enumerate(status, 1):
    print(f"第{i}天: {s}")
