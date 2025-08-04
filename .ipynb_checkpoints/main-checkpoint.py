import pandas as pd
import os

def get_excel_file(*location: str) -> str:
    current_path = os.path.dirname(__file__)
    excel_file_location = os.path.join(
        current_path,
        *location
    )
    excel_norm_path = os.path.normpath(excel_file_location)
    
    return excel_norm_path

def pd_process():
    excel_file = get_excel_file(
        "..",
        "..",
        "employees profile.xlsx"
    )

    df = pd.read_excel(
        excel_file,
        skiprows=2 # starts with row number 3
    )
    print(df.head(5))


pd_process()
