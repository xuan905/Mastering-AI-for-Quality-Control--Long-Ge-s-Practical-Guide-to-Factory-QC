# Mastering AI for Quality Control — 專案說明

本專案為示範型範例程式集（教材範例），以工廠品管（Quality Control）常見的資料收集、前處理、視覺化、模型訓練與部署等主題作為章節分類。下列 README 會說明專案結構、偵測到的第三方套件（供 requirements.txt 使用）、以及在 macOS / Windows 上的 Python 環境安裝與建議流程。

## 目標

- 彙整專案目錄與每個章節（目錄）用途說明
- 產生可供 pip 安裝的 `requirements.txt`（根據程式檔案內 import 推斷）
- 提供 macOS / Windows 的 Python 安裝、建立虛擬環境與安裝套件的步驟

## 推斷的專案構造（說明）

專案以數字資料夾分章節（1..12），每個章節包含相關示範程式：

- `1/`：資料收集與 QC 入門範例（ex: `data_collection_sim.py`, `defect_check_demo.py` 等）
- `2/`：收集與整合資料（ex: `collect_customer_feedback.py`, `data_quality_check.py`）
- `3/`：資料前處理與特徵工程（ex: `data_normalization.py`, `feature_extraction.py`）
- `4/`：影像處理與標註（ex: `image_preprocessing.py`, `label_images.py`）
- `5/`：模型訓練與特徵選擇（ex: `supervised_learning.py`, `feature_selection.py`）
- `6/`：參數模擬與強化學習相關（ex: `simulate_parameters.py`, `train_rl_model.py`）
- `7/`：時間序列與維護排程（ex: `train_arima_model.py`, `schedule_maintenance.py`）
- `8/`：文字與報告生成（ex: `preprocess_text.py`, `generate_report.py`）
- `9/`：監控與儀表板（ex: `dashboard_report.py`, `control_chart.py`）
- `10/`：模擬測試與參數優化（ex: `simulate_environment.py`, `optimize_process.py`）
- `11/`：持續學習與流程整合（ex: `continuous_learning.py`, `spc_monitoring.py`）
- `12/`：決策支援與整合面板（ex: `ai_decision_support.py`, `predictive_maintenance_dashboard.py`）

（上述為根據資料夾與檔名做的高階分類；程式內實作細節可在相對應檔案檢視）

## 偵測到的套件（用於 requirements.txt）

根據專案中 Python 檔案的 import 搜尋，偵測到以下第三方套件被使用：

- numpy
- matplotlib

其餘在程式中出現的為標準函式庫（例如 `re`, `itertools`, `collections` 等）。

此外，以下為專案中可能會用到但目前未直接偵測到的常用套件（如需擴充可手動加入）：

- pandas（資料表操作）
- scikit-learn（機器學習基礎）
- opencv-python（影像處理）
- pillow（PIL，影像處理）
- scipy（科學運算）

如果您之後加入使用以上套件，請更新 `requirements.txt` 或直接在環境中安裝。

## requirements.txt

專案根目錄已產生 `requirements.txt`，目前包含偵測到的必要套件（簡單版本）。

安裝方式（在虛擬環境中執行）：

```bash
pip install -r requirements.txt
```

（如需 GPU 支援或特定版本，請在 `requirements.txt` 指定版本或改用 conda 環境）

## 在 macOS / Windows 上安裝 Python（基本建議）

建議使用 Python 3.8 以上，若可使用 3.10/3.11 更佳。以下提供常見平台的簡易安裝步驟：

- macOS（zsh 為預設 shell）：
	- 使用 Homebrew（推薦）：
		1. 安裝 Homebrew（若尚未安裝）：
			 ```bash
			 /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
			 ```
		2. 安裝 Python：
			 ```bash
			 brew install python
			 ```
	- 或使用 pyenv 管理多個 Python 版本：
		```bash
		brew install pyenv
		pyenv install 3.10.10
		pyenv global 3.10.10
		```

- Windows：
	- 可直接至 https://www.python.org/downloads/ 下載安裝，或使用 Microsoft Store 安裝 Python
	- 建議安裝時勾選「Add Python to PATH」以方便在 PowerShell / cmd 使用
	- 另可使用 Anaconda / Miniconda 管理環境（推薦科學運算與深度學習開發者）

## 建立虛擬環境（建議）

- 使用 venv（跨平台）：
	```bash
	python -m venv venv
	# macOS / Linux
	source venv/bin/activate
	# Windows PowerShell
	.\venv\Scripts\Activate.ps1
	```

- 使用 conda（若已安裝 conda）：
	```bash
	conda create -n qc-ai python=3.10
	conda activate qc-ai
	```

安裝套件：

```bash
pip install -r requirements.txt
```

## 簡易執行範例

在建立並啟用虛擬環境後，可嘗試執行某個示範檔案，例如：

```bash
python 4/image_preprocessing.py
python 3/data_visualization_check.py
```

（若程式需要額外資料或模型檔，請先確認對應檔案或修改程式中的路徑）

## 開發者備註 / 下一步建議

- 若要更精準的 `requirements.txt`（含版本），請執行一次乾淨虛擬環境，手動安裝套件，再執行 `pip freeze > requirements.txt`。
- 若加入像是深度學習（PyTorch / TensorFlow）或 OpenCV 等套件，建議在 README 中註明對應的安裝方式（pip 或 conda，與 GPU 支援的注意事項）。

---

若要我幫你：
- 1) 自動產生更精準的 requirements（透過在乾淨環境下安裝並 freeze），或
- 2) 對每個 Python 檔案生成簡短說明（自動提取檔案 docstring 與用途），

請告訴我你要哪一項，我就繼續幫你處理。 

