#!/usr/bin/env python3
from get_pet_labels import get_pet_labels
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from calculates_results_stats import calculates_results_stats

# Resimlerin olduğu klasör
image_dir = "pet_images/"

# Köpek isimlerinin olduğu dosya
dogfile = "dognames.txt"

# CNN modeli
model = "vgg"

# 1️⃣ Pet etiketlerini al
results = get_pet_labels(image_dir)

# 2️⃣ Classifier etiketlerini ekle
classify_images(image_dir, results, model)

# 3️⃣ Köpek etiketlerini ayarla
adjust_results4_isadog(results, dogfile)

# 4️⃣ İstatistikleri hesapla
results_stats = calculates_results_stats(results)

# Sonuçları yazdır
for key, value in results_stats.items():
    print(f"{key}: {value}")
