"""
檔案說明：
dashboard_report.py
整合控制圖、趨勢與異常提醒，生成簡易品質儀表板。
劇情比喻：龍哥像指揮官，根據完整情報制定最佳策略。
"""

# 模擬生產線數據
quality_data = {
    "Line_1": [0, 1, 0, 2, 1],  # 缺陷數
    "Line_2": [1, 0, 1, 0, 2],
    "Line_3": [0, 0, 0, 1, 0]
}

threshold = 1  # 每日缺陷超過 1 需提醒

for line, defects in quality_data.items():
    avg = sum(defects)/len(defects)
    trend = "->".join(str(d) for d in defects)
    alerts = ["⚠️" if d > threshold else "正常" for d in defects]
    print(f"\n{line} 儀表板")
    print(f"平均缺陷: {avg:.2f}")
    print(f"缺陷趨勢: {trend}")
    print(f"異常提醒: {alerts}")

print("\n提示：AI 品質儀表板已生成，龍哥可立即做決策。")
