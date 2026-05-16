import csv
import random
from datetime import date, timedelta

# Market Registry
markets = [
    ("M001", "Hubballi Sante", 15.3647, 75.1240, 50.0),
    ("M002", "Dharwad APMC", 15.4589, 75.0078, 100.0),
    ("M003", "Kundgol Market", 15.2530, 75.2478, 30.0),
]

with open('market_registry.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["market_id", "market_name", "latitude", "longitude", "entry_fee"])
    writer.writerows(markets)

# Distance Matrix (for a sample village "GramaVillage")
distances = [
    ("GramaVillage", "M001", 15.0),
    ("GramaVillage", "M002", 25.0),
    ("GramaVillage", "M003", 10.0),
]

with open('distance_matrix.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["origin_village", "market_id", "distance_km"])
    writer.writerows(distances)

# Market Prices (last 7 days)
products = ["Tomato", "Onion"]
units = ["Bag", "Quintal"] # Bag=50kg, Quintal=100kg

prices = []
start_date = date.today() - timedelta(days=7)
for i in range(7):
    current_date = (start_date + timedelta(days=i)).isoformat()
    for m_id, _, _, _, _ in markets:
        for prod in products:
            unit = random.choice(units)
            # Price varies by market to simulate arbitrage
            base_price = 1000 if prod == "Tomato" else 800
            market_variance = random.uniform(0.8, 1.2)
            price = round(base_price * market_variance, 2)
            prices.append([current_date, m_id, prod, 1.0, unit, price])

with open('market_prices.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["date", "market_id", "product", "quantity", "unit", "price_per_unit"])
    writer.writerows(prices)
