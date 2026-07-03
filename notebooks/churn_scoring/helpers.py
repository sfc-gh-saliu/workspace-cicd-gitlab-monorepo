import snowflake.snowpark as snowpark


def load_features():
    session = snowpark.Session.builder.getOrCreate()
    return session.sql("SELECT * FROM CUSTOMER_FEATURES").to_pandas()


def score_customers(df):
    df["churn_score"] = df["inactive_days"] / df["tenure_days"]
    return df[["customer_id", "churn_score"]]
