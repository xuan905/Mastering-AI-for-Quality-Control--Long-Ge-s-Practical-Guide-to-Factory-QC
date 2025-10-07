"""
檔案說明：
collect_quality_data.py
模擬收集零件尺寸、重量與影像資料，作為 AI 訓練用。
劇情比喻：龍哥像偵探蒐證，逐一測量零件，拍照紀錄。
"""

# 模擬零件尺寸 (mm) 與重量 (g)
sizes = [10.0, 10.02, 9.98, 10.05, 10.01]
weights = [100.0, 101.2, 99.8, 100.5, 100.3]

print("==== 收集品質檢測數據 ====")
for i, (s, w) in enumerate(zip(sizes, weights), 1):
    print(f"零件 {i}: 尺寸 {s:.2f} mm, 重量 {w:.1f} g")
print("提示：龍哥將資料紀錄下來，準備給 AI 分析")
