from datetime import datetime
import time
import winsound

alarm_hour = int(input("Enter alarm hour(0-23): "))
alarm_min = int(input("Enter alarm minute(0-59): "))
while True:
    current_time = datetime.now()
    if current_time.hour == alarm_hour and current_time.minute == alarm_min:
        print("\nALARM!! Wake Up!")
        for i in range(5):
            winsound.Beep(1000,2000)
        break
    time.sleep(1)
    
    