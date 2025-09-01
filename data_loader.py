# data_loader.py
# 專門用於讀取各種颱風資料檔案的模組。

import csv
import json
from typing import List, Dict, Tuple, Optional, Any

# 為路徑點 (緯度, 經度) 定義型別別名
TrackPoint = Tuple[float, float]
# 為完整的颱風路徑定義型別別名
TyphoonTrack = List[TrackPoint]

def read_typhoon_names(filename: str) -> Dict[str, str]:
    """
    讀取颱風 ID 與中文名稱的對照表。

    Args:
        filename (str): CSV 檔案的路徑。

    Returns:
        Dict[str, str]: 一個將颱風 ID 映射到中文名稱的字典。
    """
    names: Dict[str, str] = {}
    try:
        with open(filename, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            next(reader)  # 跳過標頭行
            for row in reader:
                if len(row) >= 2:
                    typhoon_id = row[0].strip('"')
                    cname = row[1].strip('"')
                    names[typhoon_id] = cname
    except FileNotFoundError:
        print(f"Warning: Typhoon name file not found at {filename}. Chinese names may not be displayed.")
    return names

def read_historical_tracks(file_path: str) -> Optional[Dict[str, Any]]:
    """
    從指定的 JSON 檔案讀取歷史颱風資料。

    Args:
        file_path (str): JSON 檔案的路徑。

    Returns:
        Optional[Dict[str, Any]]: 解析後的 JSON 資料，如果發生錯誤則返回 None。
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            if content.startswith('\ufeff'):  # 處理 BOM
                content = content[1:]
            return json.loads(content)
    except FileNotFoundError:
        print(f"Error: Historical tracks file not found at {file_path}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from {file_path}: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred while reading {file_path}: {e}")
        return None

def read_target_track(filename: str) -> Optional[TyphoonTrack]:
    """
    讀取目標颱風的移動路徑。
    檔案格式應為 CSV，其中第二欄是緯度，第三欄是經度。

    Args:
        filename (str): CSV 檔案的路徑。

    Returns:
        Optional[TyphoonTrack]: 颱風路徑點的列表，若檔案無法讀取或為空則返回 None。
    """
    track: TyphoonTrack = []
    try:
        with open(filename, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                try:
                    lat = float(row[1])
                    lon = float(row[2])
                    track.append((lat, lon))
                except (ValueError, IndexError):
                    continue  # 跳過格式錯誤的行
    except FileNotFoundError:
        print(f"Error: Target typhoon file not found at {filename}")
        return None
    return track if track else None

def read_similar_typhoon_ids(filename: str) -> Optional[List[str]]:
    """
    讀取預先計算好的相似颱風 ID 列表。
    假設檔案已按相似度從高到低排序。
    """
    ids: List[str] = []
    try:
        with open(filename, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                if len(row) >= 2:
                    ids.append(row[1].strip())
    except FileNotFoundError:
        print(f"Error: Similar typhoons file not found at {filename}")
        return None
    return ids if ids else None