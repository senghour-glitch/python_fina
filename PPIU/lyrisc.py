import sys
import time
from time import sleep

def printlyrics():
    lines = [
        ("I wanna da-", 0.06),
        ("I wanna dance in the lights", 0.05),
        ("I wanna ro-", 0.07),
        ("I wanna rock your body", 0.08),
        ("I wanna go", 0.08),
        ("I wanna go for a ride", 0.068),
        ("Hop in the music and", 0.07),
        ("Rock your body", 0.08),
        ("Rock that body", 0.069),
        ("come on, come on", 0.035),
        ("Rock that body", 0.05),
        ("(Rock your body)", 0.03),
        ("Rock that body", 0.049),
        ("come on, come on", 0.035),
        ("Rock that body", 0.08),
    ]

    # Match delays length to lines length
    delays = [0.06, 0.05, 0.07, 0.08, 0.068, 0.07, 0.08, 0.069, 0.035, 0.05, 0.03, 0.049, 0.035, 0.08, 0.06]

    for i, (line, chardelay) in enumerate(lines):
        for char in line:
            print(char, end='')
            sleep(chardelay)
        print('')
        time.sleep(delays[i])

printlyrics()
