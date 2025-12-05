from get_pet_labels import get_pet_labels
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog

# 1. Pet label sözlüğünü oluştur
results_dic = get_pet_labels("pet_images/")

# 2. Classifier ile etiketleri ekle
classify_images("pet_images/", results_dic, "vgg")

# 3. adjust_results4_isadog fonksiyonunu çalıştır
adjust_results4_isadog(results_dic, "dognames.txt")

# 4. Sonuçları kontrol et
for i, (key, value) in enumerate(results_dic.items()):
    print(f"{i+1}: {key} -> {value}")
    if i >= 9:  # sadece ilk 10 resmi yazdır
        break
