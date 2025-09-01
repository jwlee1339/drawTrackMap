# typhoon_plotter.py
# 2025-09-01
# 專門用於繪製颱風路徑地圖的模組。

import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

def plot_similar_tracks(ref_track, ref_name, similar_tracks, typhoon_names, output_filename='similarity_map.png'):
    """
    Visualizes the reference typhoon track and the most similar historical tracks on a map.
    將目標參考颱風與最相似的歷史颱風路徑視覺化於地圖上。

    Args:
        ref_track (list): A list of (lat, lon) tuples for the reference typhoon.
        ref_name (str): The name of the reference typhoon.
        similar_tracks (dict): A dictionary where keys are typhoon_ids and values are track paths.
        typhoon_names (dict): A dictionary mapping typhoon_ids to their Chinese names.
        output_filename (str): The path to save the output map image.
    """
    # 設定中文字體，以正確顯示圖表標題與圖例
    # Windows: Microsoft JhengHei, Mac: PingFang TC, Linux: Noto Sans CJK TC
    # 如果找不到字體，會使用預設字體，中文可能顯示為方塊
    plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'PingFang TC', 'Noto Sans CJK TC']
    plt.rcParams['axes.unicode_minus'] = False  # 解決負號顯示問題

    # --- 建立地圖與畫布 ---
    fig = plt.figure(figsize=(12, 10))
    # 使用 PlateCarree 投影建立一個地理座標軸
    ax = fig.add_subplot(1, 1, 1, projection=ccrs.PlateCarree())

    # --- 設定地圖範圍與特徵 ---
    # 設定地圖顯示的經緯度範圍，聚焦於東亞地區
    ax.set_extent([100, 160, 0, 50], crs=ccrs.PlateCarree())

    # 為地圖添加地理特徵以供參考
    ax.add_feature(cfeature.COASTLINE)         # 海岸線
    ax.add_feature(cfeature.BORDERS, linestyle=':') # 國界線
    ax.add_feature(cfeature.LAND, edgecolor='black') # 陸地
    ax.add_feature(cfeature.OCEAN)             # 海洋

    # 繪製經緯度網格線並標示座標
    ax.gridlines(draw_labels=True, dms=True, x_inline=False, y_inline=False)

    # --- 繪製颱風路徑 ---
    # 繪製目標參考颱風的路徑（紅色、較粗的線條）
    ref_lats, ref_lons = zip(*ref_track)
    ax.plot(ref_lons, ref_lats, color='red', linewidth=3, marker='o', markersize=4, transform=ccrs.Geodetic(), label=ref_name)

    # 使用顏色梯度來繪製相似颱風的路徑
    colors = plt.cm.viridis(np.linspace(0, 1, len(similar_tracks)))
    for i, (typhoon_id, track) in enumerate(similar_tracks.items()):
        lats, lons = zip(*track)
        # 從對照表中取得中文名稱，如果找不到則使用原始 ID
        cname = typhoon_names.get(typhoon_id, typhoon_id)
        ax.plot(lons, lats, color=colors[i], linewidth=1.5, marker='.', markersize=3, transform=ccrs.Geodetic(), label=f'{cname} ({typhoon_id})')

    # --- 設定圖表標題與圖例並儲存 ---
    ax.set_title(f'與 {ref_name} 路徑最相似之颱風', fontsize=16)
    ax.legend(loc='upper left')
    # 儲存圖檔，設定高解析度(dpi=300)並裁剪邊緣空白
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
