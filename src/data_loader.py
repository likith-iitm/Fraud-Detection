import pandas as pd

def load_data():

    train_transaction = pd.read_csv(
        "../data/train_transaction.csv"
    )

    train_identity = pd.read_csv(
        "../data/train_identity.csv"
    )

    train = train_transaction.merge(
        train_identity,
        on="TransactionID",
        how="left"
    )

    return train