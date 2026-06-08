import pandas as pd
import numpy as np
def create_features(df):

    # Transaction Amount Log Transform
    df['TransactionAmt_log']= np.log1p(
        df['TransactionAmt']
    )

    # Email Exists
    df['Has_P_email'] = (
        df['P_emaildomain']
        .notnull()
        .astype('int8')
    )

    df['Has_R_email'] = (
        df['R_emaildomain']
        .notnull()
        .astype('int8')
    )

    # Device Exists
    df['Has_DeviceInfo'] = (
        df['DeviceInfo']
        .notnull()
        .astype('int8')
    )

    return df