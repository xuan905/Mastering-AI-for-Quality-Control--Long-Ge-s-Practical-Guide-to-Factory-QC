"""
檔案說明：
integrate_MES_ERP.py
根據缺陷數據設定異常閾值，結合 MES/ERP 系統自動提醒。
劇情比喻：龍哥像消防員，異常發生時第一時間收到警報。
"""
# 模擬生產線數據
quality_data = {
    "Line_1": [0, 1, 0, 2, 1],  # 缺陷數
    "Line_2": [1, 0, 1, 0, 2],
    "Line_3": [0, 0, 0, 1, 0]
}

threshold = 1  # 每日缺陷超過 1 需提醒
for line, defects in quality_data.items():
    alerts = ["⚠️" if d > threshold else "正常" for d in defects]
    print(f"{line} 異常提醒: {alerts}")
