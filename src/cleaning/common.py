import pandas as pd
import numpy as np


def clean_column_names(df):
    """
    Standardize column names
    """
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


def trim_whitespace(df):
    """
    Remove leading/trailing spaces from string columns
    """
    string_columns = df.select_dtypes(include=["object"]).columns

    for col in string_columns:
        df[col] = df[col].astype(str).str.strip()

    return df


def replace_missing_values(df):
    """
    Replace common missing values with NaN
    """
    missing_values = [
        "",
        " ",
        "NULL",
        "null",
        "NA",
        "N/A",
        "?",
        "-",
        "unknown",
        "Unknown"
    ]

    df.replace(missing_values, np.nan, inplace=True)

    return df


def remove_duplicates(df, subset=None):
    """
    Remove duplicate rows
    """
    return df.drop_duplicates(subset=subset)
def convert_to_numeric(df, columns):
    """
    Convert columns to numeric datatype.
    Invalid values become NaN.
    """
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


def convert_to_datetime(df, columns):
    """
    Convert columns to datetime datatype.
    Invalid values become NaT.
    """
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df