from helpers import generate_customer_data, score_customers

df = generate_customer_data()
results = score_customers(df)
print(f"Scored {len(results)} customers")
print(results)
