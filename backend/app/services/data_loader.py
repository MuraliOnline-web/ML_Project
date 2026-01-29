from app.core.startup import dataframe


def get_history(limit: int = 200):
    return dataframe.tail(limit)