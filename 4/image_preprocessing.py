"""
檔案說明：
image_preprocessing.py
示範影像尺寸調整與像素標準化。
劇情比喻：龍哥整理照片，讓 AI 看得清楚。
"""

import numpy as np

# 模擬影像 (5x5 像素，灰階 0~255)
image = np.array([
    [100, 120, 130, 125, 110],
    [102, 118, 128, 123, 112],
    [99, 121, 129, 124, 111],
    [101, 119, 127, 126, 113],
    [98, 122, 130, 125, 110]
])

# Resize 模擬 (簡單示意，取中心3x3)
resized_image = image[1:4, 1:4]

# Normalize 0~1
normalized_image = resized_image / 255.0

print("==== 原始影像 ====")
print(image)
print("\n==== Resize 後影像 ====")
print(resized_image)
print("\n==== 標準化後影像 ====")
print(np.round(normalized_image, 2))
