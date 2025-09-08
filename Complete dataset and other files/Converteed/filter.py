import pandas as pd

# Load the Excel file
input_file = 'NAMP Report Year Arpil 2021 to March 2022.xlsx'
output_file = 'NAMP Report Year Arpil 2021 to March 2022_updated_.xlsx'

# Read the Excel file
xlsx = pd.ExcelFile(input_file)
cleaned_sheets = {}

# Process each sheet in the Excel file
for sheet_name in xlsx.sheet_names:
    df = pd.read_excel(xlsx, sheet_name=sheet_name)
    
    # Drop rows with "Standards" or "Annual Avg." in any column
    df = df[~df.apply(lambda row: row.astype(str).str.contains('Standard|Average|Annual Avg.', case=False).any(), axis=1)]
    
    # Remove empty rows if any exist
    df = df.dropna(how='all')
    
    # Reset index after cleaning
    df.reset_index(drop=True, inplace=True)
    
    # Store the cleaned data in a dictionary
    cleaned_sheets[sheet_name] = df

# Write the cleaned data to a new Excel file
with pd.ExcelWriter(output_file) as writer:
    for sheet_name, df in cleaned_sheets.items():
        df.to_excel(writer, sheet_name=sheet_name, index=False)

print(f"Cleaned file saved as: {output_file}")
