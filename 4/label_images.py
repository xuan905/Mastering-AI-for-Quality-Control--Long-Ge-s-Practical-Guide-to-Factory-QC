"""
檔案說明：
label_images.py
將影像標註為瑕疵或良品。
劇情比喻：龍哥像老師打分，教 AI 辨別。
"""

# 模擬影像列表
images = ["part1.png", "part2.png", "part3.png"]
labels = ["good", "defect", "good"]

print("==== 標註影像 ====")
for img, label in zip(images, labels):
    print(f"{img} 標註為: {label}")
print("提示：龍哥將每張影像標註好，準備給 AI 訓練")
