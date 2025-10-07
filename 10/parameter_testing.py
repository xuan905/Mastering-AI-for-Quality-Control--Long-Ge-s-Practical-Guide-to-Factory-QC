"""
檔案說明：
parameter_testing.py
測試不同製程參數組合，觀察模擬結果。
劇情比喻：龍哥像棋手模擬各種招法，找出最佳策略。
"""

# 模擬測試數據
parameter_sets = [
    {"Oven": 200, "Press": 100},
    {"Oven": 210, "Press": 90},
    {"Oven": 190, "Press": 110}
]

# 模擬每組參數下的缺陷數
for idx, params in enumerate(parameter_sets, start=1):
    defects = (abs(params["Oven"]-200)//5 + abs(params["Press"]-100)//5)
    print(f"參數組 {idx}: {params} -> 模擬缺陷數: {defects}")
