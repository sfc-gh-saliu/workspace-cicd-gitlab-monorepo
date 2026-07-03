from helpers import load_features, score_customers

features = load_features()
results = score_customers(features)
print(f"Scored {len(results)} customers")
