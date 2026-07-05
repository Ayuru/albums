import pandas as pd
from pathlib import Path

data = pd.read_html('https://www.officialcharts.com/chart-news/the-best-selling-albums-of-all-time-on-the-official-uk-chart__15551/', header=0)
albums = data[0]

albums = albums.rename(columns={'TITLE':'TYTUŁ', 'ARTIST':'ARTYSTA', 'YEAR':'ROK', 'HIGH POSN': 'MAX POZ'})

unique = albums['ARTYSTA'].nunique()

print(unique)
print(f"Na liście znajduje się {unique} pojedyńczych artystów.")

frequency = albums['ARTYSTA'].value_counts()

print(f"Najczęsciej na liście: \n{frequency}")

albums.columns = albums.columns.str.title()

albums = albums.drop('Max Poz', axis=1)

years = albums['Rok'].value_counts()

max = years.max()
print(f"Najwięcej albumów wyszło w: \n{years[years == max]}")

albums_count_range = ((albums['Rok'] >= 1960) & (albums['Rok'] <= 1990)).sum()
print(f"Na liście znajduje się {albums_count_range} albumów wydanych w podanych latach.")

youngest_album = albums.sort_values('Rok', ascending=False).head(1)
print(f"Najmłodszy album na liście: \n{youngest_album}")

youngest_album_by_artist = albums.sort_values('Rok').groupby('Artysta').head(1)
print(f"Lista najwcześniejszych albumów kazdego artysty: \n{youngest_album_by_artist}")

output_path = Path(r"C:\Users\ayuru\Desktop\Py\albums\youngest_album_by_artist.csv")
youngest_album_by_artist.to_csv(output_path, index=False)