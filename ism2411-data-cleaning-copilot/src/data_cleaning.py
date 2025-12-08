# Purpose: Clean the sales CSV and save a cleaned version
# This script standardizes column names, strips whitespace, handles missing values, and removes invalid rows.
# The cleaned data is saved to a new CSV file.

import pandas as pd
# Copilot-assisted function
# This functionns was suggested by Copilot and was modified by me. 
# What: Load the messy sales CSV file into a pandas DataFrame
# Why: We need to clean the data for accurate analysis and reporting
# 1. Load the raw CSV file into a pandas DataFrame.
def load_data(file_path):
    """Load CSV into a pandas DataFrame."""
    return pd.read_csv(file_path)
    
# Copilot-assisted function
# Copilot generated this initially. I decided to keep the structure and added more .str in order to make sure that all of the white space will be removed.
# What: Standardize column names (lowercase, replace spaces with underscores, strip whitespace)
# Why: Consistent column names make it easier to work with the data
# 2. Standardize column names to lowercase and replace spaces with underscores.
def clean_column_names(df):
    """Lowercase, strip whitespace, and replace spaces with underscores in column names."""
    df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_')
    return df

# Copilot-assisted function
# Again copilot also suggestede the structure of this function. But i had to add more to it which was when i added .str.strip() in order to make sure that I removed all the extra spaces.
# What: Ensure price and qty are numeric and handle missing values
# Why: Missing or non-numeric values can break calculations
# 3. Convert numeric columns and handle missing values.
def handle_missing_values(df):
    """Convert 'price' and 'qty' to numeric, fill missing values with 0."""
    for col in ['price', 'qty']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col].astype(str).str.strip(), errors='coerce').fillna(0)
        else:
            df[col] = 0
    return df

# Copilot-assisted function
# In this function I started off by typing out the structure, then copilot suggested the rest halfway through. 
# What: Remove rows with negative prices or quantities
# Why: Negative values are invalid for sales data
# 4. Remove invalid rows with negative numbers.
def remove_invalid_rows(df):
    """Remove rows where 'price' or 'qty' are negative."""
    df = df[(df['price'] >= 0) & (df['qty'] >= 0)]
    return df

# Copilot-assisted function
# I wrote all of the beginning of this function and copilot suggested the part where I used .str.replace to get rid of quotes.
# What: Strip whitespace and quotes from string columns
# Why: Leading/trailing spaces or quotes can cause duplication and inconsistencies
# 5. Strip whitespace from string columns.
def strip_whitespace(df):
    for col in ['prodname', 'category']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.replace('"', '')
    return df

# Copilot-assisted function
# I once again wrote the beginning of the function and near the end copilot did its part by suggesting the df.to_csv line. Which I use to save time 
# What: Save the cleaned DataFrame to a new CSV file
# Why: To have a clean dataset ready for analysis
# 6. Save cleaned DataFrame
def save_cleaned_data(df, output_file_path):
    """Save the cleaned DataFrame to CSV."""
    df.to_csv(output_file_path, index=False)

# Main function to execute the cleaning pipeline
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean = strip_whitespace(df_clean)
    save_cleaned_data(df_clean, cleaned_path)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())

