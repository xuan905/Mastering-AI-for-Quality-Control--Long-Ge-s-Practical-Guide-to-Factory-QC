"""
檔案說明：
process_optimization.py
分析歷史製程數據，提出初步製程參數建議。
劇情比喻：AI 幫龍哥算出溫度壓力調整策略。
"""

# 模擬歷史製程資料 (溫度°C, 壓力 bar, 次品率%)
data = [
    {"temp": 200, "pressure": 5, "defect": 3},
    {"temp": 210, "pressure": 5, "defect": 2},
    {"temp": 205, "pressure": 6, "defect": 1},
]

# 找出次品率最低的參數組合
best = min(data, key=lambda x: x["defect"])

print("==== 製程優化建議 ====")
print(f"建議溫度: {best['temp']}°C, 壓力: {best['pressure']} bar")
print(f"預測次品率: {best['defect']}%")
print("提示：AI 協助龍哥找到最佳製程策略")
