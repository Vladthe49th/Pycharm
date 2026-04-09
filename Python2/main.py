from dataclasses import dataclass
from pathlib import Path


def start(things: list):
    for item in things:
        if hasattr(item, "play") and callable(getattr(item, "play")):
            item.play()
        else:
            print(f"{type(item).__name__} doesn`t have this option...")




@dataclass
class Song:
    title: str
    artist: str

    def play(self):
        print(f"The song {self.title} by artist {self.artist} is playing")


@dataclass
class Video:
    title: str

    def play(self):
        print(f"A video called: {self.title} is playing")


@dataclass
class Game:
    title: str

    def play(self):
        print(f"Also loading a game! It seems to be {self.title}!")


class Cat:
    def play(self):
        print("A cat is eating Whiskas")



things = [
    Song("Pumped up Kicks", "School shooter?"),
    Video("How to cook meth in 3 minutes by W.White"),
    Game("Doom Eternal"),
    Cat(),
    {"status": "online"},
    10,
    Path("file.txt")
]

start(things)