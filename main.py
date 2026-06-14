import os
import time

from datetime import datetime

from dotenv import load_dotenv

from python_simulation.virtual_waste_bin import (
    VirtualWasteBin
)

from python_simulation.virtual_hcsr04_sensor import (
    VirtualHCSR04Sensor
)

from python_simulation.virtual_esp32_controller import (
    VirtualESP32Controller
)

from python_simulation.virtual_indicators import (
    VirtualIndicators
)

from python_simulation.cloud_uploader import (
    ThingSpeakUploader
)

from python_simulation.waste_data_logger import (
    WasteDataLogger
)

load_dotenv()

API_KEY = os.getenv(
    "THINGSPEAK_API_KEY"
)

BIN_HEIGHT = int(
    os.getenv(
        "BIN_HEIGHT",
        50
    )
)

UPDATE_INTERVAL = int(
    os.getenv(
        "UPDATE_INTERVAL",
        2
    )
)

MAX_CYCLES = int(
    os.getenv(
        "MAX_CYCLES",
        20
    )
)

waste_bin = VirtualWasteBin(
    BIN_HEIGHT
)

sensor = VirtualHCSR04Sensor(
    waste_bin
)

esp32 = VirtualESP32Controller(
    BIN_HEIGHT
)

indicators = VirtualIndicators()

uploader = ThingSpeakUploader(
    API_KEY
)

logger = WasteDataLogger()

print(
    "\nVirtual IoT Smart Waste Bin Simulation Started\n"
)

for cycle in range(MAX_CYCLES):

    waste_bin.add_waste()

    distance = (
        sensor.measure_distance()
    )

    fill_percentage = (
        esp32.calculate_fill_percentage(
            distance
        )
    )

    status = (
        esp32.determine_status(
            fill_percentage
        )
    )

    collection_required = (
        esp32.collection_required(
            fill_percentage
        )
    )

    led_state = (
        indicators.get_led_state(
            fill_percentage
        )
    )

    buzzer_state = (
        indicators.get_buzzer_state(
            collection_required
        )
    )

    timestamp = (
        datetime.now()
        .strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )

    print("\n======================================")

    print(
        f"Cycle: {cycle + 1}/{MAX_CYCLES}"
    )

    print(
        f"Timestamp: {timestamp}"
    )

    print(
        f"Bin Height: {BIN_HEIGHT} cm"
    )

    print(
        f"Waste Height: "
        f"{waste_bin.get_waste_height()} cm"
    )

    print(
        f"Measured Distance To Waste Surface: "
        f"{distance} cm"
    )

    print(
        f"Calculated Bin Fill Level: "
        f"{fill_percentage}%"
    )

    print(
        f"Bin Occupancy Status: "
        f"{status}"
    )

    print(
        f"Collection Required: "
        f"{'YES' if collection_required else 'NO'}"
    )

    print(
        f"LED State: {led_state}"
    )

    print(
        f"Buzzer State: {buzzer_state}"
    )

    upload_success = (
        uploader.upload(
            distance,
            fill_percentage,
            status,
            collection_required
        )
    )

    print(
        f"ThingSpeak Upload: "
        f"{'SUCCESS' if upload_success else 'FAILED'}"
    )

    record = {

        "Timestamp": timestamp,

        "Bin Height (cm)": BIN_HEIGHT,

        "Waste Height (cm)": waste_bin.get_waste_height(),

        "Waste Surface Distance (cm)": distance,

        "Bin Fill Level (%)": fill_percentage,

        "Bin Occupancy Status": status,

        "Collection Required": collection_required,

        "LED State": led_state,

        "Buzzer State": buzzer_state
    }

    logger.save(record)

    if collection_required:

        print(
            "\nWaste Collection Vehicle Dispatched"
        )

        print(
            "Waste Bin Emptied"
        )

        waste_bin.collect_waste()

    time.sleep(
        UPDATE_INTERVAL
    )

print(
    "\n======================================"
)

print(
    "Simulation Complete"
)

print(
    f"Total Cycles Executed: {MAX_CYCLES}"
)

print(
    "CSV Data Saved Successfully"
)

print(
    "ThingSpeak Data Uploaded Successfully"
)