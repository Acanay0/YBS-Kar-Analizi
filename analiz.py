import pandas as pd
import matplotlib.pyplot as plt

# Veriyi CSV dosyasından oku (Profesyonel yöntem)
df = pd.read_csv('veriler.csv')

# Analiz ve Kâr hesaplama
df['Kar'] = df['Satis_Fiyati'] - df['Maliyet']
df['Kar_Orani'] = (df['Kar'] / df['Maliyet']) * 100

# Sonuçları ekrana yazdır
print(df)

# En yüksek kâr oranına sahip ürünü bulalım (Yönetici Özeti)
en_karlı = df.loc[df['Kar_Orani'].idxmax()]
print(f"\nStratejik Tavsiye: En kârlı ürününüz {en_karlı['Ürün']}. Bu ürüne odaklanın!")

# Görselleştirme
df.plot(kind='bar', x='Ürün', y='Kar', color='orange')
plt.title('Ürün Bazlı Kâr Analizi')
plt.show()