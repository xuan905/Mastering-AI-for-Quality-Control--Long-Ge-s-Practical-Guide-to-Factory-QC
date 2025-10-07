"""
檔案說明：
reward_function.py
設計回饋機制，以瑕疵率作為獎懲。
劇情比喻：龍哥給 AI 分數，鼓勵它找到最佳操作。
"""

# 模擬瑕疵率
def reward(defect_rate):
    return 100 - defect_rate  # 瑕疵率低得高分

sample_defects = [5, 10, 20]  # %
for i, d in enumerate(sample_defects, 1):
    print(f"模擬操作{i}: 瑕疵率={d}%, 回饋分數={reward(d)}")
