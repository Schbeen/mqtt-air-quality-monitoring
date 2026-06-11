import paho.mqtt.client as mqtt

QOS_LEVEL = 2

def on_message(client, userdata, msg):
    print(f"\nTopic : {msg.topic}")
    print(f"Data  : {msg.payload.decode()}")
    print(f"QoS   : {msg.qos}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.on_message = on_message

client.connect("localhost", 1883)

client.subscribe("airquality/room1/status", qos=QOS_LEVEL)

print(f"Subscriber basic aktif dengan QoS {QOS_LEVEL}...")

client.loop_forever()