import os
import json
from .EpiHash_Table import *
import requests
from dotenv import load_dotenv
load_dotenv()

SERIES_URL = "https://api.themoviedb.org/3/tv/{id}"
SEASON_URL = "https://api.themoviedb.org/3/tv/{id}/season/{season_number}"
EPISODE_URL = "https://api.themoviedb.org/3/tv/{id}/season/{season_number}/episode/{episode_number}"
EXTERNAL_ID_URL = "https://api.themoviedb.org/3/tv/{id}/season/{season_number}/episode/{episode_number}/external_ids"
IMDB_URL = "http://www.omdbapi.com/?i={id}&plot=full&apikey={omdb_api}"
API_KEY = os.getenv('API_KEY')
OMDB_API = os.getenv('OMDB_API_KEY')


HEADERS = {
    "accept": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}

class Series:
  def __init__(self, Id):
    self.Id = Id
    self.Title = None
    self.Num_of_Seasons = None
    self.Num_of_Episodes = None
    self.seasons = []

  def construct_from_url(self):
    response = requests.get(SERIES_URL.format(id=self.Id), headers=HEADERS)
    data = json.loads(response.text)

    self.Title = data['name']
    self.Num_of_Seasons = data['number_of_seasons']
    self.Num_of_Episodes = data['number_of_episodes']

  def build_seasons(self):
   for season in range(self.Num_of_Seasons):
      response = requests.get(SEASON_URL.format(id=self.Id, season_number = season+1), headers=HEADERS)
      data = json.loads(response.text)
      new_season = Season(season+1, len(data['episodes']))
      
      for episode in data['episodes']:
        new_ep = Episode(episode['name'], self.Id, episode['season_number'], episode['episode_number'],episode['overview'],"https://media.themoviedb.org/t/p/w227_and_h127_face" +  episode['still_path'],episode['air_date'])
        new_season.Episodes.append(new_ep)
        new_ep.obtain_IMDB_id()
      self.seasons.append(new_season)

  def populate_scores(self, Epi_table):
    for season in self.seasons:
      for episode in season.Episodes:
        episode.obtain_IMDB_stats(Epi_table)


  def __str__(self):
    return f"SERIES TITLE: {self.Title}\nNUM_OF_SEASONS: {self.Num_of_Seasons}\nNUM_OF_EPISODES: {self.Num_of_Episodes}\n"




class Season:
  def __init__(self, Season_Num, Num_Episodes):
    self.Season_Num = Season_Num
    self.Num_Episodes = Num_Episodes
    self.Episodes = []

  def __str__(self):
    base_string = f"SEASON NUMBER: {self.Season_Num}\nNUM_OF_EPISODES: {self.Num_Episodes}\n"
    for episode in self.Episodes:
      base_string += str(episode)
    return base_string

class Episode:
  def __init__(self, name, id, season_number, episode_number, plot, pic ,air_date):
    self.name = name
    self.series_id = id
    self.season_number = season_number
    self.episode_number = episode_number
    self.imdb_id = None
    self.num_of_votes = None
    self.plot = plot
    self.rating = None
    self.pic_path = pic
    self.air_date = air_date

  def obtain_IMDB_id(self):
    response = requests.get(EXTERNAL_ID_URL.format(id=self.series_id, season_number = self.season_number, episode_number=self.episode_number), headers=HEADERS)
    data = json.loads(response.text)
    self.imdb_id = data['imdb_id']

  def obtain_IMDB_stats(self, Epi_table):
    episode_entry = Epi_table.obtain(self.imdb_id)
    self.rating = episode_entry.rating
    self.num_of_votes = episode_entry.votes



  def __str__(self):
    return f"EPISODE TITLE: {self.name}\n S:{self.season_number} E:{self.episode_number}\nPlot:{self.plot}\nRating:{self.rating}\nVote Count:{self.num_of_votes}\nMedia path: {self.pic_path}\nAir Date: {self.air_date}\n"


