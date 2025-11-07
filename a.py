import pandas as pd

data = pd.read_csv(r"C:\Users\Mohd Ashjaa Khan\Downloads\sentiment_dataset_50k.csv",encoding="ISO-8859-1")
df = pd.DataFrame(data)
print(df.head())