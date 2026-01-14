import pandas as pd
import matplotlib.pyplot as plt
from font_edit import df_combined
# 5. Sağ Alt Köşedeki Yazıyı Özelleştirme (format_coord)
def format_coord(x, y):
    # Mouse koordinatlarına en yakın noktayı bul
    # (x: meta_score, y: global_sales)
    distances = ((df_combined['meta_score'] - x)**2 + (df_combined['global_sales'] - y)**2)
    closest_index = distances.idxmin()
    
    # Eğer mouse noktaya yeterince yakınsa ismini göster
    if distances[closest_index] < 5: # 5 burada hassasiyet eşiğidir
        name = df_combined.loc[closest_index, 'name']
        platform = df_combined.loc[closest_index, 'platform']
        return f'Oyun: {name} ({platform}) | x={x:.1f}, y={y:.1f}'
    else:
        return f'x={x:.1f}, y={y:.1f}'
