class MusicTracker():
    def __init__(self):
        self.tracks = []

    def add_track(self, track):
        if not track["Artist"]:
            raise Exception("You must include an artist.")
        elif not track["Title"]:
            raise Exception("You must include a title.")
        self.tracks.append(track)

    def view_tracks(self):
        if self.tracks == []:
            return "There are currently no tracks!"
        track_list = []
        for track in self.tracks:
            track_list.append(f"{track["Title"]} by {track["Artist"]}")
        return track_list
