"""
檔案說明：
defect_check_demo.py
模擬 AI 瑕疵檢測流程，簡單分類零件是否有瑕疵。
劇情比喻：龍哥第一次用「數位放大鏡」看零件。
"""

# 模擬零件瑕疵狀態 (True = 有瑕疵)
parts = [False, False, True, False, True, False]

print("==== 瑕疵檢測結果 ====")
for i, defect in enumerate(parts, 1):
    status = "瑕疵" if defect else "良品"
    print(f"零件 {i}: {status}")
print("提示：AI 幫龍哥快速找出瑕疵零件")
