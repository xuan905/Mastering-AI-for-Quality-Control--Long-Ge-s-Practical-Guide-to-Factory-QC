"""
檔案說明：
unsupervised_clustering.py
示範無監督學習找出異常模式。
劇情比喻：龍哥偵探，發現未知異常。
"""

# 模擬製程數據
data_points = [[200, 50], [210, 55], [190, 48], [300, 80]]  # 最後一點異常

# 簡單異常偵測 (距離中心 > 門檻)
center = [sum(x[0] for x in data_points)/len(data_points),
          sum(x[1] for x in data_points)/len(data_points)]
threshold = 50

print("==== 無監督異常偵測 ====")
for i, point in enumerate(data_points, 1):
    dist = ((point[0]-center[0])**2 + (point[1]-center[1])**2)**0.5
    status = "❌ 異常" if dist > threshold else "✅ 正常"
    print(f"零件{i}: {point}, 距離中心={dist:.2f}, {status}")
