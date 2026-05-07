import pandas as pd
import numpy as np

def clean_data(df, fill_numeric=0, fill_categorical="Unknown", standardize=True):
    """
    Cleans the dataframe based on common data quality rules.
    """
    cleaned_df = df.copy()
    
    # 1. Handle Missing Values
    for col in cleaned_df.columns:
        if cleaned_df[col].dtype in [np.float64, np.int64]:
            cleaned_df[col] = cleaned_df[col].fillna(fill_numeric)
        else:
            cleaned_df[col] = cleaned_df[col].fillna(fill_categorical)
            
    # 2. Standardize Text Columns
    if standardize:
        text_cols = cleaned_df.select_dtypes(include=['object']).columns
        for col in text_cols:
            # Convert to string, trim whitespace, and capitalize for consistency
            cleaned_df[col] = cleaned_df[col].astype(str).str.strip().str.title()
            
    # 3. Remove Duplicates (Happens after standardization to catch whitespace-variant duplicates)
    cleaned_df = cleaned_df.drop_duplicates()
    
    return cleaned_df

if __name__ == "__main__":
    # Test logic
    test_df = pd.DataFrame({
        "Name": [" john ", "john", "Alice"],
        "Sales": [100, 100, np.nan]
    })
    print("Original:")
    print(test_df)
    print("\nCleaned:")
    print(clean_data(test_df))
