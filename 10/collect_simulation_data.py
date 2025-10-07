"""
檔案說明：
collect_simulation_data.py
收集模擬製程數據，計算瑕疵率與良品率。
劇情比喻：龍哥像研究員，仔細記錄每次模擬結果，找出模式。
"""

simulated_results = [
    {"total": 100, "defects": 2},
    {"total": 100, "defects": 4},
    {"total": 100, "defects": 1}
]

for idx, res in enumerate(simulated_results, start=1):
    defect_rate = res["defects"]/res["total"]*100
    yield_rate = 100 - defect_rate
    print(f"模擬組 {idx} -> 瑕疵率: {defect_rate:.2f}%, 良品率: {yield_rate:.2f}%")
