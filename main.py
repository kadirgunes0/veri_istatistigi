import pandas as pd
import matplotlib.pyplot as plt
from graph_edit import fig ,ax ,scatter
from coordination_format import format_coord
# Fonksiyonu grafiğe ata
ax.format_coord = format_coord

# Grafik Text kısmı
plt.title(r'Oyun Metacritic Puanı ve Satış Grafiği')
plt.xlabel(r'Metacritic Puanı')
plt.ylabel(r'Global Satışlar (Milyon - $)')
plt.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()