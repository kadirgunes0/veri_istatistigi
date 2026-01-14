import pandas as pd
import matplotlib.pyplot as plt
from data_csv_read import lo1,lo2

# Boşluk ve büyük/küçük harf hatalarını temizleyerek birleştiriyoruz
lo1['name'] = lo1['name'].astype(str).str.strip()
lo1['platform'] = lo1['platform'].astype(str).str.strip()
lo2['name'] = lo2['name'].astype(str).str.strip()
lo2['platform'] = lo2['platform'].astype(str).str.strip()

df_combined = pd.merge(lo1, lo2, on=['name', 'platform'], how='inner')

# 3. Veri Tipi Düzenleme ve Sıralama
df_combined['meta_score'] = pd.to_numeric(df_combined['meta_score'], errors='coerce')
df_combined['global_sales'] = pd.to_numeric(df_combined['global_sales'], errors='coerce')
df_combined = df_combined.dropna(subset=['meta_score', 'global_sales'])
df_combined = df_combined.sort_values(by='rank', ascending=True).reset_index(drop=True)
