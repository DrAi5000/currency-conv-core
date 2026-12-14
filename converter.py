RATES = {
  "EUR": 0.92,
  "GBP": 0.79,
  "CAD": 1.36
}

def convert_usd(amount: float, target: str) -> float:
  if amount < 0:
    raise ValueError("Amount cannot be negative")
  if target not in RATES:
    rause ValueError(f"Unsupported currency" {target}")
  return round(amount * RATES[target], 2)
