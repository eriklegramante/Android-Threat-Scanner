import pandas as pd

path = 'archive/Android_Malware.csv'

df = pd.read_csv(path)

target_column = df.columns[-1]
print(f'Target column: {target_column}')
print(df[target_column].value_counts())