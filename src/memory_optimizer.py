import pandas as pd

def optimize_ieee(df):

    # Integer optimization
    df['isFraud'] = df['isFraud'].astype('int8')

    df['card1'] = df['card1'].astype('int16')

    df['TransactionID'] = df['TransactionID'].astype('int32')

    df['TransactionDT'] = df['TransactionDT'].astype('int32')

    # Float optimization
    for col in df.select_dtypes(include=['float64']).columns:

        df[col] = df[col].astype('float32')

    # Category optimization
    category_cols = [

        'ProductCD',
        'card4',
        'card6',

        'P_emaildomain',
        'R_emaildomain',

        'M1','M2','M3','M4','M5',
        'M6','M7','M8','M9',

        'id_12','id_15','id_16',
        'id_23','id_27','id_28',
        'id_29','id_30','id_31',
        'id_33','id_34','id_35',
        'id_36','id_37','id_38',

        'DeviceType'
    ]

    for col in category_cols:

        if col in df.columns:

            df[col] = df[col].astype('category')

    return df