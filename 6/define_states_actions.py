"""
檔案說明：
define_states_actions.py
定義製程參數的狀態與可調整的動作。
劇情比喻：龍哥設計棋盤，AI 每步都能選擇。
"""

# 模擬製程參數狀態
states = {
    "temperature": [190, 200, 210],
    "pressure": [48, 50, 52]
}

# 模擬可能動作
actions = ["increase_temp", "decrease_temp", "increase_pressure", "decrease_pressure"]

print("==== 狀態列表 ====")
print(states)
print("\n==== 可執行動作 ====")
print(actions)
