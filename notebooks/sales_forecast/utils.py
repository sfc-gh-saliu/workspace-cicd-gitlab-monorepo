import snowflake.snowpark as snowpark


def get_data():
    session = snowpark.Session.builder.getOrCreate()
    return session.sql("SELECT * FROM SALES_DATA").to_pandas()


def train_model(df):
    from sklearn.linear_model import LinearRegression

    X = df[["month", "region"]].values
    y = df["revenue"].values
    model = LinearRegression().fit(X, y)
    return model
