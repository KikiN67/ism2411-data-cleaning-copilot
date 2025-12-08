# ISM2411 Data Cleaning Project

## Short Description
This project demonstrates a Python data cleaning pipeline for a messy sales dataset. The program standardizes column names, handles missing or invalid values, removes extra whitespace, and saves a cleaned CSV file. The goal is to provide a dataset that is ready for analysis and reporting.

## How to Run
1. Make sure Python 3 and pandas are installed:
```bash
pip install pandas

2. From the project root folder, run:
python src/data_cleaning.py

3. The cleaned data will be saved to:
data/processed/sales_data_clean.csv

4. A preview of the first few rows will be printed in the terminal.
Sample Output

## Sample Data

### Before Cleaning
| ProdName       | CATEGORY           | Price | qty | date_sold  |
|----------------|------------------|-------|-----|------------|
| USB Cable      | "Electronics"     | 7.99  | 3   | 2024-01-02 |
| usb cable      | " electronics "  | 7.99  | -1  | 2024-01-02 |
| Laptop Stand   | "Office"          | 0     | 2   | 2024-01-03 |
| Laptop Stand   | "Office Supplies" | 24.99 |     | 2024-01-03 |

### After Cleaning
| prodname       | category         | price  | qty | date_sold  |
|----------------|-----------------|--------|-----|------------|
| USB Cable      | Electronics     | 7.99   | 3   | 2024-01-02 |
| usb cable      | electronics     | 7.99   | 1   | 2024-01-02 |
| Laptop Stand   | Office          | 0.00   | 2   | 2024-01-03 |
| Laptop Stand   | Office Supplies | 24.99  | 0   | 2024-01-03 |

