class Song:
    # Class attributes
    count = 0
    genres = set()
    artists = set()
    genre_count = {}
    artist_count = {}
    
    def __init__(self, name, artist, genre):
        """Initialize a Song instance and update class tracking attributes."""
        self.name = name
        self.artist = artist
        self.genre = genre
        
        # Call class methods to update tracking
        self.add_song_to_count()
        self.add_to_genres()
        self.add_to_artists()
        self.add_to_genre_count()
        self.add_to_artists_count()
    
    @classmethod
    def add_song_to_count(cls):
        """Increment the total song count by one."""
        cls.count += 1
    
    def add_to_genres(self):
        """Add genre to the genres set if not already present."""
        Song.genres.add(self.genre)
    
    def add_to_artists(self):
        """Add artist to the artists set if not already present."""
        Song.artists.add(self.artist)
    
    def add_to_genre_count(self):
        """Update genre_count dictionary, incrementing the genre or adding it with count 1."""
        if self.genre in Song.genre_count:
            Song.genre_count[self.genre] += 1
        else:
            Song.genre_count[self.genre] = 1
    
    def add_to_artists_count(self):
        """Update artist_count dictionary, incrementing the artist or adding it with count 1."""
        if self.artist in Song.artist_count:
            Song.artist_count[self.artist] += 1
        else:
            Song.artist_count[self.artist] = 1
