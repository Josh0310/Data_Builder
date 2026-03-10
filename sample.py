from seasons_package.Series import Series
from seasons_package.EpiHash_Table import *
from bs4 import BeautifulSoup
import requests
import gzip
import shutil
import csv

nb = Series(1396)
nb.construct_from_url()
nb.build_seasons()

imdb_table = IMDB_Table(1000000000)


url = "https://datasets.imdbws.com/title.ratings.tsv.gz"
gz_path = "title.ratings.tsv.gz"
tsv_path = "title.ratings.tsv"

response = requests.get(url, stream=True)
response.raise_for_status()


with open(gz_path, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

# Extract the .gz file into a .tsv
with gzip.open(gz_path, "rb") as f_in:
    with open(tsv_path, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)

print("GZ file extracted.")


with open(tsv_path, newline='') as f:
    reader = csv.DictReader(f, delimiter='\t')
    for row in reader:
        new_entry = IMDB_Entry(row['tconst'], row['averageRating'], row['numVotes'])
        imdb_table.add(new_entry)

nb.populate_scores(imdb_table)

fieldnames = ['name', 'rating', 'num_of_votes', 'season_number', 'imdb_id', 'episode_number', 'series_id', 'pic_path', 'plot', 'air_date']


with open('Episodes.csv', mode='w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for season in nb.seasons:
        for episode in season.Episodes:
            writer.writerow(vars(episode))
