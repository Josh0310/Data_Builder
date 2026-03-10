




    

class IMDB_Entry:
  def __init__(self, Id, rating, votes):
    self.Id = Id
    self.rating = rating
    self.votes = votes

  def __str__(self):
    return f"ENTRY ID: {self.Id}\nRating: {self.rating}\nVotes: {self.votes}\n"

class IMDB_Table:
    def __init__(self, size):
       self.size = size
       self.entries = [None] * size

    def hash_function(self, value):
       return int(value[2:])
       
    def add(self, entry):
       index = self.hash_function(entry.Id)
       self.entries[index] = entry

    def obtain(self, id):
       index = self.hash_function(id)
       return self.entries[index]