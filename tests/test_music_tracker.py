from lib.music_tracker import MusicTracker
import pytest

def test_add_track_with_populated_song_adds_to_property():
    tracker = MusicTracker()
    tracker.add_track({"Title": "Remember the Time", "Artist": "Michael Jackson"})
    assert tracker.tracks == [{"Title": "Remember the Time", "Artist": "Michael Jackson"}]

def test_add_track_with_no_artist_raises_exception():
    tracker = MusicTracker()
    with pytest.raises(Exception) as e:
        tracker.add_track({"Title": "Remember the Time", "Artist": ""}) 
        
    assert str(e.value) == "You must include an artist."

def test_add_track_with_no_title_raises_exception():
    tracker = MusicTracker()
    with pytest.raises(Exception) as e:
        tracker.add_track({"Title": "", "Artist": "Michael Jackson"})
    
    assert str(e.value) == "You must include a title."

def test_view_tracks_with_populated_tracks_property():
    tracker = MusicTracker()
    tracker.add_track({"Title": "Remember the Time", "Artist": "Michael Jackson"})
    tracker.add_track({"Title": "Perfect Man", "Artist": "Destiny's Child"})
    tracker.add_track({"Title": "It Takes A Fool", "Artist": "Jalen Ngonda"})
    assert tracker.view_tracks() == ["Remember the Time by Michael Jackson", "Perfect Man by Destiny's Child", "It Takes A Fool by Jalen Ngonda"]

def test_view_tracks_with_empty_tracks_property():
    tracker = MusicTracker()
    assert tracker.view_tracks() == "There are currently no tracks!"