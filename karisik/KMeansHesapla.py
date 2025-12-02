# -*- coding: latin-1 -*-

from sklearn.cluster import KMeans
import numpy as np

# Veri setinizi haz?rlay?n (örnek veri)
veri = np.array([[151, 31651, 61561, 11, 212, 15, 518, 1, 526, 49, 1698, 1616, 984, 5161, 66, 84846, 12, 688]])

# K-Means modelini olu?turun ve veri setini belirtilen kümelere göre grupland?r?n
kmeans = KMeans(n_clusters=3)
kmeans.fit(veri)

# Kümeleri tahmin edin
kume_tahmini = kmeans.predict(veri)

print("Veri noktalar?n?n tahmin edilen küme etiketleri:", kume_tahmini)
