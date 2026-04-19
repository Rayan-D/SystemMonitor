import psutil
import time

try:
    with open("Log.txt", "a") as file:

        while True:

            cpu = psutil.cpu_percent(interval=1)
            mem = psutil.virtual_memory().percent

            log_line = f"CPU = {cpu}% | Memory = {mem}%"

            print(log_line)
            file.write(log_line + "\n")
            

            if cpu > 80:
                print("ALERT: High CPU usage detected")
        
            if mem > 85:
                print("ALERT: High memory usage detected")

            time.sleep(2)

except KeyboardInterrupt:
    print("\nProgram stopped by user")