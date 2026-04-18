from microbit import *
import music

# Still D.R.E. - Dr. Dre ft. Snoop Dogg
# Iconic piano riff arranged for micro:bit

# Note format: "NOTE OCTAVE:DURATION"
# The main repeating piano hook

still_dre = [
    # Bar 1
    "E4:2", "E4:2", "G4:2", "E4:2",
    "D4:2", "E4:2", "G4:2", "A4:2",
    # Bar 2
    "G4:2", "E4:2", "D4:2", "E4:2",
    "G4:2", "E4:2", "D4:2", "C4:2",
    # Bar 3
    "E4:2", "E4:2", "G4:2", "E4:2",
    "D4:2", "E4:2", "G4:2", "A4:2",
    # Bar 4
    "G4:2", "E4:2", "D4:2", "C4:2",
    "B3:2", "C4:2", "D4:2", "C4:2",
]

display.scroll("Still DRE", delay=80)

while True:
    display.show(Image.MUSIC_QUAVER)
    music.play(still_dre, pin=pin0, tempo=220)
    sleep(500)

    # Press A to replay, press B to stop
    if button_b.was_pressed():
        display.show(Image.ASLEEP)
        music.stop()
        break
