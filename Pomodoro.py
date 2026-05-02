import time
from concurrent.futures import wait


time_running = int(input("How long do you want to focus? "))
running_interval = int(input("For many intervals do you want to focus? "))
time_break = int(input("How long do you want to take a break? "))
running_interval_counter = 0
counter = 0
counter_break = 0


while running_interval_counter < running_interval:
    counter = 0
    counter_break = 0
    print("Interval " + str(running_interval_counter + 1) + " of " + str(running_interval))
    print("Focus Time!")
    while counter < time_running:
        print("Time left: " + str(time_running - counter) + " seconds")
        counter += 1
        time.sleep(1)
    else:
        print("Break Time!")
        while counter_break < time_break:
            print("Break time left:" + str(time_break - counter_break) + " seconds")
            counter_break += 1
            time.sleep(1)
    running_interval_counter += 1
print("Time's up!")
