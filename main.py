import pandas as pd 

SHEET_ID = "1w45Gt1N17QlnE4FURnUhrriV5bx2PKau7Y601dotbTw"
SHEET_NAME = "Sheet1"
URL =  f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet={SHEET_NAME}"

df = pd.read_csv(URL)

print(df)
