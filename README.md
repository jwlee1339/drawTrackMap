# 相似颱風路徑視覺化工具

本專案提供一個工具，用於視覺化呈現目標颱風，以及一組與其路徑相似的歷史颱風。它會讀取一份預先計算好的相似颱風列表，並將這些路徑一同繪製在地圖上。

## 功能特色

- **資料格式支援**：可讀取 JSON 格式的歷史颱風資料庫與 CSV 格式的目標颱風路徑。
- **中文支援**：支援讀取颱風中英文名稱對照表，並在地圖圖例中顯示中文名稱。
- **地圖視覺化**：使用 `Matplotlib` 與 `Cartopy` 套件繪製專業的颱風路徑地圖，並儲存為 PNG 圖片。

## 環境建置

1. **安裝 Python**：請確認您已安裝 Python 3.12 或更新版本。

2. **安裝必要套件**：本專案需要 `matplotlib` 和 `cartopy`。請使用 pip 進行安裝。

    ```bash
    pip install matplotlib cartopy
    ```

    > **注意**：`Cartopy` 可能需要額外的系統函式庫（如 GEOS, PROJ）。若安裝失敗，請參考 Cartopy 官方安裝指南 進行安裝。

## 資料夾結構與資料說明

專案的輸入資料皆存放於 `data/` 資料夾中。

```plain
data/
├── mit_typhoon_paths.json      # 歷史颱風路徑資料庫 (JSON 格式)
├── typhoon_cname.csv           # 颱風ID與中文名稱對照表
├── SimilarPath.csv             # [範例] 預先計算好的相似颱風列表
└── 測試用/
    ├── 2025PODUL.csv           # [範例] 目標颱風路徑 (A)
    └── 2009MORAKOT1.csv        # [範例] 目標颱風路徑 (B)
```

- **`mit_typhoon_paths.json`**: 包含所有歷史颱風的路徑資料。
  - **格式**：一個 JSON 物件，`key` 為颱風 ID (例如 "1958WINNIE")，`value` 為一個包含多個路徑點的列表。每個路徑點都是一個包含 `Lat` (緯度) 和 `Lon` (經度) 的物件。

- **`typhoon_cname.csv`**: 提供颱風 ID 與其中文名稱的對應。
  - **格式**：CSV 檔案，第一欄為颱風 ID，第二欄為中文名稱。

- **`測試用/*.csv`**: 用於指定目標颱風的路徑檔案。
  - **格式**：CSV 檔案，每一行代表一個路徑點，其中**第二欄為緯度**，**第三欄為經度**。

- **`SimilarPath.csv`**: 一份預先計算好的相似颱風清單。
  - **格式**：CSV 檔案，**第一欄為序位**，**第二欄為颱風 ID**。
  - > **重要**：此檔案應**由上至下**按照相似度排序，最相似的颱風應在檔案的最上方。本程式會繪製此檔案中最前面的 5 個颱風。

## 使用方法

```plain
python draw_track_map.py --help
python draw_track_map.py data/測試用/2025PODUL.csv -o podul_similarity.png
python draw_track_map.py data/測試用/2025PODUL.csv -n 10 --output output/top_10_similar.png

```

## 執行結果

在專案根目錄下生成一張名為 `similarity_map.png` 的圖片。

圖片中，紅色的線條代表您指定的目標颱風，其他顏色的線條則代表與其路徑最相似的歷史颱風。圖表的標題和圖例會以繁體中文顯示。

![執行結果範例](similarity_map.png)
