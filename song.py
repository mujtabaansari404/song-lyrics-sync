import time, sys
from playsound import playsound
import threading

def typewriter(text, speed=0.05):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def playMusic():
    playsound() # add song path inside the brackets

lyrics = [
    "So many adventures couldn't happen today",
    "So many songs we forgot to play",
    "So many dreams swinging out of the blue",
    "We'll let them come true",
    "Forever young",
    "I want to be forever young",
]
delays = [1.20,1.20,2.80,1.20,1.50,2.50]

print("\n 🎵 forever-young..")

music_thread = threading.Thread(target=playMusic)
music_thread.start()
time.sleep(5)
for i , line in enumerate(lyrics):
    typewriter(line)
    time.sleep(delays[i])
