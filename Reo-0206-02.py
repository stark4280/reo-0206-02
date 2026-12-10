def search_by_category(market):
    category = input("Ürün kategorisi: ").strip()
    found = False

    for product in market:
        if product["category"] == category:
            print(f"Ürün ID: {product['product_id']}")
            print(f"Ürün adı: {product['product_name']}")
            print(f"Üretici: {product['manufacturer']}")
            print(f"Ürün adedi: {product['stock_quantity']}")
            print(f"Raf bilgisi: {product['shelf']}")
            print(f"Fiyat: {product['price']}")
            print(f"Kategori: {product['category']}")
            print()
            found = True

    if not found:
        print("Bu kategoride ürün bulunamadı.")
