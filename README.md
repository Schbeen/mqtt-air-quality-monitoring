# Air Quality Monitoring menggunakan MQTT

## Deskripsi

Proyek ini merupakan simulasi sistem Air Quality Monitoring menggunakan protokol MQTT dengan data dummy Air Quality Index (AQI). Sistem terdiri dari satu publisher dan beberapa subscriber untuk mendemonstrasikan konsep Publish-Subscribe, Quality of Service (QoS), Multiple Topics, serta penggunaan wildcard `+` dan `#`.

## Struktur Folder

```text
MQTT-AirQuality/
│
├── publisher.py
├── subscriber_basic.py
├── subscriber_multi.py
├── subscriber_plus.py
├── subscriber_hash.py
└── README.md
```

## Kebutuhan Sistem

* Python 3.x
* Mosquitto MQTT Broker
* Library paho-mqtt

Install library MQTT:

```bash
pip install paho-mqtt
```

## Menjalankan Mosquitto Broker

Pastikan Mosquitto Broker sudah berjalan pada port 1883.

Jika broker belum berjalan:

```bash
mosquitto -v
```

Jika muncul pesan bahwa port 1883 sudah digunakan, berarti broker telah aktif dan siap digunakan.

---

# Skenario 1 - Publisher dan Subscriber Dasar

Buka terminal pertama:

```bash
python subscriber_basic.py
```

Buka terminal kedua:

```bash
python publisher.py
```

Subscriber akan menerima data dari topic:

```text
airquality/room1/status
```

---

# Skenario 2 - Pengujian QoS

Pada file `subscriber_basic.py` ubah nilai:

```python
QOS_LEVEL = 0
```

menjadi:

```python
QOS_LEVEL = 1
```

atau:

```python
QOS_LEVEL = 2
```

Lakukan pengujian untuk masing-masing QoS.

Jalankan kembali:

```bash
python subscriber_basic.py
python publisher.py
```

---

# Skenario 3 - Multiple Topics

Subscriber menerima beberapa topic sekaligus:

```text
airquality/room1/status
airquality/room2/status
airquality/outdoor/status
```

Jalankan:

```bash
python subscriber_multi.py
```

Kemudian:

```bash
python publisher.py
```

---

# Skenario 4 - Wildcard +

Subscriber menggunakan wildcard:

```text
airquality/+/status
```

Jalankan:

```bash
python subscriber_plus.py
```

Kemudian:

```bash
python publisher.py
```

Subscriber akan menerima semua topic yang memiliki pola:

```text
airquality/<lokasi>/status
```

---

# Skenario 5 - Wildcard

Subscriber menggunakan wildcard:

```text
airquality/#
```

Jalankan:

```bash
python subscriber_hash.py
```

Kemudian:

```bash
python publisher.py
```

Subscriber akan menerima seluruh topic dan subtopic yang berada di bawah hirarki:

```text
airquality/
```

---

## Daftar Topic

Topic utama:

```text
airquality/room1/status
airquality/room2/status
airquality/outdoor/status
```

Subtopic detail:

```text
airquality/room1/detail/aqi
airquality/room2/detail/aqi
airquality/outdoor/detail/aqi
```

---

## Kategori AQI

| AQI       | Status    |
| --------- | --------- |
| 0 - 50    | Good      |
| 51 - 100  | Moderate  |
| 101 - 150 | Sensitive |
| 151 - 200 | Unhealthy |
| > 200     | Hazardous |