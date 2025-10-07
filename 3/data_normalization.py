"""
檔案說明：
data_normalization.py
示範如何將資料標準化，使不同量綱一致。
劇情比喻：龍哥像指揮樂團統一音量。
"""

# 模擬尺寸與重量
sizes = [10.0, 10.02, 9.98, 10.05]
weights = [100, 101, 99, 100.5]

# 標準化公式: (x - min) / (max - min)
def normalize(data):
    min_val = min(data)
    max_val = max(data)
    return [(x - min_val)/(max_val - min_val) for x in data]

sizes_norm = normalize(sizes)
weights_norm = normalize(weights)

print("==== 標準化資料 ====")
print(f"尺寸標準化: {sizes_norm}")
print(f"重量標準化: {weights_norm}")
