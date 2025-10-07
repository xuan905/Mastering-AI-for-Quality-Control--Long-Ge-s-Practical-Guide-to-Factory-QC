"""
檔案說明：
optimize_process.py
根據模擬結果持續調整製程參數，尋找最優策略。
劇情比喻：龍哥像鍛造師，不斷打磨產品，直到完美。
"""

# 模擬各組結果
parameter_sets = [
    {"Oven": 200, "Press": 100, "defects": 2},
    {"Oven": 210, "Press": 90, "defects": 4},
    {"Oven": 190, "Press": 110, "defects": 1}
]

# 找出最少缺陷的組合
best = min(parameter_sets, key=lambda x: x["defects"])
print(f"最優製程參數: Oven={best['Oven']}, Press={best['Press']}, 模擬缺陷數={best['defects']}")
print("提示：AI 模擬優化完成，龍哥可套用至實際生產。")
