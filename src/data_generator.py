
import numpy as np
import pandas as pd


def generate_inventory_data(n_products=20, n_weeks=60, random_state=42):
    rng = np.random.default_rng(random_state)

    records = []

    for product_id in range(n_products):
        base_demand = rng.integers(40, 120)
        seasonal_strength = rng.uniform(5, 20)

        inventory = rng.integers(80, 150)

        for week in range(n_weeks):
            seasonal = seasonal_strength * np.sin(2 * np.pi * week / 12)
            noise = rng.normal(0, 8)

            demand = max(0, base_demand + seasonal + noise)

            promotion = rng.choice([0, 1], p=[0.8, 0.2])

            if promotion:
                demand += rng.uniform(10, 25)

            stockout_risk = int(inventory - demand < 15)

            records.append(
                {
                    "product_id": product_id,
                    "week": week,
                    "inventory": inventory,
                    "promotion": promotion,
                    "demand": demand,
                    "stockout_risk": stockout_risk,
                }
            )

            inventory = max(20, inventory - demand * 0.1 + rng.normal(0, 5))

    return pd.DataFrame(records)
