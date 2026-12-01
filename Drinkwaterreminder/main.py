import time
from plyer import notification
while True:
    print("please drink some water!")
    notification.notify(title="plz drink some water",
                        message ="you need to drink some water",)
    time.sleep(60*60)