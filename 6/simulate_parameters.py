"""
檔案說明：
simulate_parameters.py
模擬不同溫度與壓力組合的結果。
劇情比喻：龍哥試算多種策略，找出最穩方案。
"""

import itertools

temperatures = [190, 200, 210]
pressures = [48, 50, 52]

print("==== 模擬參數組合 ====")
for temp, pres in itertools.product(temperatures, pressures):
    # 模擬瑕疵率，數值隨機簡化
    defect_rate = max(0, 25 - abs(200-temp)*2 - abs(50-pres)*1)
    print(f"溫度={temp}, 壓力={pres}, 模擬瑕疵率={defect_rate}%")
