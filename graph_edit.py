import pandas as pd
import matplotlib.pyplot as plt
from font_edit import df_combined
# 4. Grafik Oluşturma
fig, ax = plt.subplots(figsize=(12, 7))
scatter = ax.scatter(
    df_combined['meta_score'], 
    df_combined['global_sales'], 
    alpha=0.6, 
    c=df_combined['meta_score'], 
    cmap='viridis'
)
