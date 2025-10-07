"""
檔案說明：
collect_process_params.py
收集設備製程參數（溫度、壓力、速度）。
劇情比喻：龍哥像樂師記錄設備「節奏」，為 AI 建立製程模型。
"""

# 模擬設備製程參數
process_data = [
    {"machine": "Cutter", "temp": 200, "pressure": 5, "speed": 50},
    {"machine": "Assembler", "temp": 0, "pressure": 0, "speed": 30},
    {"machine": "Packager", "temp": 25, "pressure": 1, "speed": 40},
]

print("==== 收集製程參數 ====")
for d in process_data:
    print(f"{d['machine']}: 溫度 {d['temp']}°C, 壓力 {d['pressure']} bar, 速度 {d['speed']} units/min")
print("提示：龍哥完整記錄每台設備的製程資訊")
