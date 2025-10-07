"""
檔案說明：
risk_assessment.py
根據模擬結果評估製程對產品品質與設備負荷的影響。
劇情比喻：龍哥像飛行員先用模擬器演練，減少真實飛行意外。
"""

simulated_defects = [2, 4, 1]  # 模擬缺陷數
threshold = 3  # 風險閾值

for idx, defects in enumerate(simulated_defects, start=1):
    risk = "⚠️ 高風險" if defects > threshold else "✅ 風險可控"
    print(f"模擬組 {idx} -> 缺陷數: {defects}, 風險評估: {risk}")
