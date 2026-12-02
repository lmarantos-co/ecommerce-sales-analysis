# Data dictionary

One row per fictional order; `order_id`, `order_date`, `region`, `category`, `product`, `units`, `unit_price_eur`, `unit_cost_eur`, `discount_pct`, `returned` (1/0). Sales exclude returned orders in calculations. No shipping, tax or fixed costs are modeled.

**Provenance:** Synthetic generated transactions, NumPy seed 17. No actual customer/order data.