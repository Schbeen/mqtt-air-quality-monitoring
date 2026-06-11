import paho.mqtt.client as mqtt
import random
import time

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.connect("localhost", 1883)
client.loop_start()

def get_status(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Sensitive"
    elif aqi <= 200:
        return "Unhealthy"
    else:
        return "Hazardous"

while True:
    room1 = random.randint(0, 300)
    room2 = random.randint(0, 300)
    outdoor = random.randint(0, 300)

    data = {
        "airquality/room1/status": f"AQI={room1}, Status={get_status(room1)}",
        "airquality/room2/status": f"AQI={room2}, Status={get_status(room2)}",
        "airquality/outdoor/status": f"AQI={outdoor}, Status={get_status(outdoor)}",
        "airquality/room1/detail/aqi": str(room1),
        "airquality/room2/detail/aqi": str(room2),
        "airquality/outdoor/detail/aqi": str(outdoor)
    }

    print("\n=== Data Terkirim ===")

    for topic, message in data.items():
        result = client.publish(topic, message, qos=1)
        result.wait_for_publish()

        print(f"{topic} : {message}")

    print("=" * 50)

    time.sleep(2)