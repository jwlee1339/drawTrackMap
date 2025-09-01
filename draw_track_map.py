# draw_track_map.py
# 2025-09-01
# 主程式，讀取預先計算的相似度結果，並繪製目標颱風與相似颱風的路徑地圖。
import os
import argparse
from typing import Dict, List, Any

# --- 自訂模組匯入 ---
from typhoon_plotter import plot_similar_tracks
from data_loader import (
    read_typhoon_names,
    read_historical_tracks,
    read_target_track,
    read_similar_typhoon_ids,
    TyphoonTrack
)

# --- 常數設定 ---
DATA_DIR = 'data'
HISTORICAL_DATA_FILE = os.path.join(DATA_DIR, 'mit_typhoon_paths.json')
SIMILAR_TYPHOONS_FILE = os.path.join(DATA_DIR, 'SimilarPath.csv')
TYPHOON_CNAME_FILE = os.path.join(DATA_DIR, 'typhoon_cname.csv')

def get_top_similar_tracks(
    top_similar_ids: List[str],
    historical_tracks: Dict[str, List[Dict[str, Any]]]
) -> Dict[str, TyphoonTrack]:
    """
    從歷史資料中篩選出前 N 個相似颱風的路徑。
    """
    top_tracks_to_plot: Dict[str, TyphoonTrack] = {}
    for typhoon_id in top_similar_ids:
        track_data = historical_tracks.get(typhoon_id)
        if not track_data:
            print(f"Warning: Track data for typhoon ID '{typhoon_id}' not found in historical data.")
            continue

        path: TyphoonTrack = []
        for point in track_data:
            try:
                lat = float(point['Lat'])
                lon = float(point['Lon'])
                path.append((lat, lon))
            except (KeyError, ValueError, TypeError):
                continue

        if path:
            top_tracks_to_plot[typhoon_id] = path
        else:
            print(f"Warning: No valid track points found for typhoon ID '{typhoon_id}'.")
    return top_tracks_to_plot

def main() -> None:
    """主函式：讀取颱風資料，並繪製目標颱風與最相似歷史颱風的路徑圖。"""
    # --- 步驟 0: 設定與解析命令列參數 ---
    parser = argparse.ArgumentParser(
        description="Visualize a target typhoon's track alongside the tracks of the most similar historical typhoons.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    # 必要參數：目標颱風的路徑檔案
    parser.add_argument(
        "target_typhoon_file",
        help="Path to the target typhoon's track data file (CSV format)."
    )
    # 可選參數：要繪製的相似颱風數量，預設為 5
    parser.add_argument(
        "-n", "--top-n",
        type=int,
        default=5,
        help="Number of most similar typhoons to plot."
    )
    # 可選參數：輸出的圖片檔案名稱，預設為 similarity_map.png
    parser.add_argument(
        "-o", "--output",
        default='similarity_map.png',
        help="Path to save the output map image."
    )
    args = parser.parse_args() # 解析傳入的參數

    # --- 步驟 1: 讀取所有必要的資料 ---
    print("--- 正在載入資料 ---")
    typhoon_names = read_typhoon_names(TYPHOON_CNAME_FILE)

    target_track = read_target_track(args.target_typhoon_file)
    if not target_track:
        print(f"Could not read target typhoon track from {args.target_typhoon_file}. Exiting.")
        return
    print(f"已讀取目標颱風的 {len(target_track)} 個路徑點。")

    historical_tracks = read_historical_tracks(HISTORICAL_DATA_FILE)
    if not historical_tracks:
        print("Could not read historical tracks. Exiting.")
        return

    similar_typhoon_ids = read_similar_typhoon_ids(SIMILAR_TYPHOONS_FILE)
    if not similar_typhoon_ids:
        print("Could not read similar typhoon IDs. Exiting.")
        return
    print(f"已讀取 {len(similar_typhoon_ids)} 個相似颱風 ID。")

    # --- 步驟 2: 處理資料並篩選出要繪製的路徑 ---
    print(f"\n--- 正在處理資料：篩選前 {args.top_n} 個相似颱風 ---")
    top_n_ids = similar_typhoon_ids[:args.top_n]
    top_tracks_to_plot = get_top_similar_tracks(top_n_ids, historical_tracks)

    if not top_tracks_to_plot:
        print("No valid similar tracks to plot. Exiting.")
        return
    
    # --- 步驟 3: 產生並儲存地圖 ---
    print(f"\n--- 正在產生地圖 ---")
    try:
        output_dir = os.path.dirname(args.output)
        if output_dir:  # 如果路徑包含目錄（不是空字串）
            # exist_ok=True 確保如果目錄已存在，不會引發錯誤
            os.makedirs(output_dir, exist_ok=True)
    except OSError as e:
        # 如果因權限等問題無法建立目錄，則顯示錯誤並退出
        print(f"Error creating output directory '{output_dir}': {e}. Exiting.")
        return

    # 從目標颱風的檔案名稱中提取基本名稱，用於圖表標題
    ref_name_base = os.path.splitext(os.path.basename(args.target_typhoon_file))[0]
    # 呼叫繪圖函式
    plot_similar_tracks(
        ref_track=target_track,
        ref_name=f"{ref_name_base}颱風",
        similar_tracks=top_tracks_to_plot,
        typhoon_names=typhoon_names,
        output_filename=args.output
    )
    print(f"Map saved to {args.output}")

if __name__ == '__main__':
    # 當此腳本被直接執行時，呼叫 main 函式
    main()
