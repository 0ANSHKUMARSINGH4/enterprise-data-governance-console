import pandas as pd

def get_column_profiling(df):
    """
    Generates a profile for each column in the dataframe.
    Includes: Data Type, Null Percentage, Unique Count, and Sample Values.
    """
    profile = []
    for col in df.columns:
        profile.append({
            "Column": col,
            "DataType": str(df[col].dtype),
            "NullPercentage": round((df[col].isnull().sum() / len(df)) * 100, 2),
            "UniqueCount": df[col].nunique(),
            "UniquePercentage": round((df[col].nunique() / len(df)) * 100, 2),
            "Sample": str(df[col].dropna().iloc[0]) if not df[col].dropna().empty else "N/A"
        })
    return pd.DataFrame(profile)
