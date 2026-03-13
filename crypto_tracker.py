#!/usr/bin/env python3

import requests
import json
import csv
from datetime import datetime

# Kripto fiyatlarını CoinGecko API'den al (Ücretsiz!)
def get_crypto_price(coin_name):
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": coin_name.lower(),
        "vs_currencies": "usd",
        "include_market_cap": "true",
        "include_24hr_vol": "true"
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        return data
    except Exception as e:
        print(f"Hata: {e}")
        return None

# Fiyatı dosyaya kaydet
def save_to_csv(coin_name, price, market_cap, volume):
    with open('/tmp/crypto_prices.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            coin_name,
            price,
            market_cap,
            volume
        ])

# Ana program
def main():
    print("=" * 50)
    print("  KRİPTO FİYAT TRACKER")
    print("=" * 50)
    print()
    
    coin = input("Kripto adı gir (bitcoin, ethereum, cardano): ").strip()
    
    if not coin:
        print("Lütfen kripto adı gir!")
        return
    
    print(f"\n{coin.upper()} için fiyatlar çekiliyor...")
    
    data = get_crypto_price(coin)
    
    if data and coin.lower() in data:
        coin_data = data[coin.lower()]
        price = coin_data.get("usd", "N/A")
        market_cap = coin_data.get("usd_market_cap", "N/A")
        volume = coin_data.get("usd_24h_vol", "N/A")
        
        print()
        print(f"💰 {coin.upper()}")
        print(f"   Fiyat: ${price:,.2f}" if isinstance(price, (int, float)) else f"   Fiyat: {price}")
        print(f"   Market Cap: ${market_cap:,.0f}" if isinstance(market_cap, (int, float)) else f"   Market Cap: {market_cap}")
        print(f"   24h Volume: ${volume:,.0f}" if isinstance(volume, (int, float)) else f"   24h Volume: {volume}")
        print()
        
        # Verileri kaydet
        save_to_csv(coin.upper(), price, market_cap, volume)
        print(f"✅ Veri kaydedildi: /tmp/crypto_prices.csv")
        print()
    else:
        print(f"❌ {coin} bulunamadı. Doğru adı yazdın mı?")

if __name__ == "__main__":
    main()
