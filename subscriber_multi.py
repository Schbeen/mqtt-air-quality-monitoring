import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    print(f"\nTopic : {msg.topic}")
    print(f"Data  : {msg.payload.decode()}")
    print(f"QoS   : {msg.qos}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.on_message = on_message

client.connect("localhost", 1883)

client.subscribe("airquality/room1/status", qos=1)
client.subscribe("airquality/room2/status", qos=1)
client.subscribe("airquality/outdoor/status", qos=1)

print("Subscriber multiple topic aktif...")

client.loop_forever()