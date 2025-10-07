"""
檔案說明：
train_rl_model.py
使用強化學習簡單示意調整參數過程。
劇情比喻：龍哥訓練小弟，AI 不斷試錯學會最佳操作。
"""

# 模擬訓練回合
rounds = 5
best_score = 0
best_params = None

for r in range(1, rounds+1):
    temp = 190 + r*5
    pres = 48 + r
    score = 100 - abs(200-temp)*2 - abs(50-pres)
    print(f"回合{r}: 溫度={temp}, 壓力={pres}, 分數={score}")
    if score > best_score:
        best_score = score
        best_params = (temp, pres)

print(f"\n最佳參數: 溫度={best_params[0]}, 壓力={best_params[1]}, 分數={best_score}")
