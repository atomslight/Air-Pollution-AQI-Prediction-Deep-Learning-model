import openpyxl

# Load the Excel file
input_file = 'Korba CAAQMS.xlsx'
output_file = 'consolidated_output_Korba CAAQMS.xlsx'

# Open the workbook
workbook = openpyxl.load_workbook(input_file)
output_workbook = openpyxl.Workbook()
output_sheet = output_workbook.active
output_sheet.title = "Consolidated Data"

# Start writing to output from the first row
current_row = 1

for sheet_name in workbook.sheetnames:
    # Get the current sheet
    sheet = workbook[sheet_name]
    
    # Copy data from the current sheet to the output sheet
    for row in sheet.iter_rows(values_only=True):
        for col_index, cell_value in enumerate(row, start=1):
            output_sheet.cell(row=current_row, column=col_index, value=cell_value)
        current_row += 1

    # Leave a two-line gap between data from different sheets
    current_row += 2

# Save the consolidated data to a new Excel file
output_workbook.save(output_file)

print(f"Data consolidated successfully into {output_file}")
