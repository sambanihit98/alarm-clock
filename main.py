# ---------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------
# Alarm Clock
import time
import datetime
import pygame

print()

def set_alarm(alarm_time):
    print("Setting alarm to: " + str(alarm_time))
    sound_file = "minions-alarm.mp3"
    is_running = True

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alarm_time:
            print("WAKE UP!")
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                time.sleep(1)
                # Checks only once per second, CPU friendly!
                # time.sleep(1) doesn't make the music play,
                # it just keeps the program alive (without wasting CPU)
                # while the music plays in the background!

            is_running = False
        time.sleep(1)

if __name__ == "__main__":
    alarm_time = input("Enter alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)