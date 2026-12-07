# Music Tracker Class Design Recipe

## 1. Describe the Problem

As a user
So that I can keep track of my music listening
I want to add tracks I've listened to and see a list of them.

## 2. Design the Class Interface

```python

class MusicTracker:
    def __init__(self):
        # Parameters:
        #   tracks: list of objects, where each object contains a title and artist
        # Side effects:
        #   Sets the tracks property of the self object
        pass 

    def add_track(self, track):
        # Parameters:
        #   track: object representing a song with title and artist properties
        # Returns:
        #   Nothing
        # Side-effects
        #   Saves the song to the self object (tracks property)
        pass

    def view_tracks(self):
        # Returns:
        #   A list of tracks
        # Side-effects:
        #   None
        pass 
```

## 3. Create Examples as Tests

``` python
"""
Given a title and artist
#add_track adds the song to the songs property
"""
tracker = MusicTracker()
tracker.add_track({"Title": "Remember the Time", "Artist": "Michael Jackson"})
tracker.tracks() # => [{"Title": "Remember the Time", "Artist": "Michael Jackson"}]

"""
Given a title and no artist
#add_track raises an exception
"""
tracker = MusicTracker()
tracker.add_track({"Title": "Remember the Time", "Artist": ""}) # raises an error with the message "You must include an artist."

"""
Given an artist and no title
#add_track raises an exception
"""
tracker = MusicTracker()
tracker.add_track({"Title": "", "Artist": "Michael Jackson"}) # raises an error with the message "You must include a title."

"""
Given tracks property is populated
#view_tracks returns a list of songs
"""
tracker = MusicTracker()
tracker.add_track({"Title": "Remember the Time", "Artist": "Michael Jackson"})
tracker.add_track({"Title": "Perfect Man", "Artist": "Destiny's Child"})
tracker.add_track({"Title": "It Takes A Fool", "Artist": "Jalen Ngonda"})
tracker.view_tracks() # => ["Remember the Time by Michael Jackson", "Perfect Man by Destiny's Child", "It Takes A Fool by Jalen Ngonda"]

"""
Given tracks property is not populated
#view_tracks returns a string informing user
"""
tracker = MusicTracker()
tracker.view_tracks() # => "There are currently no tracks!"
```

## 4. Implement the Behaviour

``` python
from lib.music_tracker import MusicTracker
import pytest

"""
Given a title and artist
#add_track adds the song to the songs property
"""
def test_add_track_with_populated_song_adds_to_property():
    tracker = MusicTracker()
    tracker.add_track({"Title": "Remember the Time", "Artist": "Michael Jackson"})
    assert tracker.tracks == [{"Title": "Remember the Time", "Artist": "Michael Jackson"}]

"""
Given a title and no artist
#add_track raises an exception
"""
def test_add_track_with_no_artist_raises_exception():
    tracker = MusicTracker()
    with pytest.raises(Exception) as e:
        tracker.add_track({"Title": "Remember the Time", "Artist": ""}) 
        
    assert str(e.value) == "You must include an artist."

"""
Given an artist and no title
#add_track raises an exception
"""
def test_add_track_with_no_title_raises_exception():
    tracker = MusicTracker()
    with pytest.raises(Exception) as e:
        tracker.add_track({"Title": "", "Artist": "Michael Jackson"})
    
    assert str(e.value) == "You must include a title."

"""
Given tracks property is populated
#view_tracks returns a list of songs
"""
def test_view_tracks_with_populated_tracks_property():
    tracker = MusicTracker()
    tracker.add_track({"Title": "Remember the Time", "Artist": "Michael Jackson"})
    tracker.add_track({"Title": "Perfect Man", "Artist": "Destiny's Child"})
    tracker.add_track({"Title": "It Takes A Fool", "Artist": "Jalen Ngonda"})
    assert tracker.view_tracks() == ["Remember the Time by Michael Jackson", "Perfect Man by Destiny's Child", "It Takes A Fool by Jalen Ngonda"]

"""
Given tracks property is not populated
#view_tracks returns a string informing user
"""
def test_view_tracks_with_empty_tracks_property():
    tracker = MusicTracker()
    assert tracker.view_tracks() == "There are currently no tracks!"
```
