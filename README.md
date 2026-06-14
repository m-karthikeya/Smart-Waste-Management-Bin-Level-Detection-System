# Smart Waste Management & Bin Level Detection System

## Overview

This project is a Virtual IoT Simulation of a Smart Waste Management & Bin Level Detection System inspired by real-world smart city waste monitoring solutions.

The system simulates how an ESP32 microcontroller and HC-SR04 ultrasonic sensor work together to monitor waste levels inside a garbage bin, calculate fill percentage, trigger alerts when the bin becomes full, and upload data to a cloud dashboard.

Since physical hardware was not available, the project recreates the complete IoT workflow through software simulation while preserving the same logic and architecture used in actual IoT deployments.

The project also includes a Digital Twin Visualization module that visually demonstrates how the virtual HC-SR04 sensor, ESP32 controller, alert system, and waste bin interact.

---

## Problem Statement

Traditional waste collection follows fixed schedules regardless of whether bins are empty, partially filled, or overflowing.

This approach leads to:

* Unnecessary collection trips
* Increased fuel consumption
* Higher operational costs
* Overflowing bins in busy areas
* Inefficient use of waste collection resources

Smart waste management systems solve these problems by monitoring waste levels in real time and scheduling collection only when required.

---

## Objectives

* Simulate a real IoT waste monitoring system
* Measure waste level using a virtual HC-SR04 ultrasonic sensor
* Calculate waste fill percentage
* Determine bin occupancy status
* Generate collection alerts
* Upload data to ThingSpeak cloud dashboard
* Store monitoring records in CSV format
* Create a Digital Twin visualization using real simulation data

---

## System Workflow

```text
Virtual Waste Bin
        |
        v
Virtual HC-SR04 Sensor
        |
        v
Virtual ESP32 Controller
        |
        v
Fill Level Calculation
        |
        v
Status Classification
        |
        v
Alert Generation
        |
        v
ThingSpeak Dashboard
        |
        v
Waste Collection Decision
```

---

## Technologies Used

### Programming

* Python

### IoT Components Simulated

* ESP32
* HC-SR04 Ultrasonic Sensor
* LED Indicators
* Buzzer

### Cloud Platform

* ThingSpeak

### Visualization

* Matplotlib

### Data Processing

* Pandas

### Environment Management

* Python Dotenv

---

## Simulated Hardware Components

### HC-SR04 Ultrasonic Sensor

Measures the distance between the sensor and the waste surface.

### ESP32

Processes sensor readings, calculates fill percentage, determines occupancy status, and controls alerts.

### LED Indicator

Provides visual status indication.

| State  | Meaning          |
| ------ | ---------------- |
| GREEN  | Bin Empty        |
| YELLOW | Partially Filled |
| RED    | Full             |

### Buzzer

Activated when the waste bin reaches the full threshold.

---

## Bin Status Classification

| Fill Percentage | Status           |
| --------------- | ---------------- |
| 0% - 20%        | EMPTY            |
| 20% - 70%       | PARTIALLY FILLED |
| >= 70%          | FULL             |

---

## Alert Logic

```text
IF Fill Percentage >= 70%

    Collection Required = True

    LED = RED

    Buzzer = ACTIVE

ELSE

    Collection Required = False
```

---

## Project Structure

```text
Smart-Waste-Management-Bin-Level-Detection-System/

│
├── data/
│   └── sample_bin_log.csv
│
├── images/
│   ├── thingspeak_dashboard.png
│   └── virtual_iot_digital_twin.png
│
├── python_simulation/
│   ├── cloud_uploader.py
│   ├── virtual_esp32_controller.py
│   ├── virtual_hcsr04_sensor.py
│   ├── virtual_indicators.py
│   ├── virtual_waste_bin.py
│   └── waste_data_logger.py
│
├── visualization/
│   ├── __init__.py
│   ├── digital_twin_data.py
│   ├── digital_twin_bin.py
│   ├── digital_twin_sensor.py
│   ├── digital_twin_esp32.py
│   ├── digital_twin_statistics.py
│   └── generate_digital_twin_image.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/m-karthikeya/Smart-Waste-Management-Bin-Level-Detection-System.git
```

Move into the project directory:

```bash
cd Smart-Waste-Management-Bin-Level-Detection-System
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a file named:

```text
.env
```

Example:

```env
THINGSPEAK_API_KEY=YOUR_THINGSPEAK_WRITE_API_KEY
BIN_HEIGHT=50
UPDATE_INTERVAL=15
MAX_CYCLES=20
```

---

## Running the Simulation

Execute:

```bash
python main.py
```

The simulation will:

1. Simulate waste accumulation
2. Generate virtual HC-SR04 readings
3. Calculate fill percentage
4. Determine occupancy status
5. Trigger alerts
6. Upload data to ThingSpeak
7. Generate CSV logs

---

## Generating the Digital Twin Visualization

Run:

```bash
python -m visualization.generate_digital_twin_image
```

Output:

```text
images/virtual_iot_digital_twin.png
```

---

## Data Logging

Simulation results are stored in CSV format.

Example fields:

* Timestamp
* Waste Surface Distance (cm)
* Waste Height (cm)
* Bin Fill Level (%)
* Bin Occupancy Status
* Collection Required
* LED State
* Buzzer State

---

## ThingSpeak Dashboard

The dashboard visualizes:

* Waste Surface Distance
* Bin Fill Percentage
* Bin Occupancy Status
* Alert Status

Features:

* Real-time monitoring
* Historical trend analysis
* Alert visualization
* Cloud data storage

---

## Digital Twin Visualization

The Digital Twin module uses real simulation data to create a visual representation of:

* HC-SR04 ultrasonic sensor
* Waste bin
* Waste level
* ESP32 controller
* LED status
* Buzzer status
* Collection decision
* System analytics

---

## Visual Showcase

### ThingSpeak Cloud Dashboard

Displays real-time IoT monitoring data generated during simulation.

![ThingSpeak Dashboard](images/thingspeak_dashboard.png)

---

### Digital Twin Visualization

Visual representation of the simulated HC-SR04 sensor, ESP32 controller, waste bin fill level, alert indicators, and collection decision logic generated using real project data.

![Digital Twin Visualization](images/virtual_iot_digital_twin.png)

---

## Sample Output

```text
[2026-06-14 13:53:07]

Distance: 13 cm

Fill: 74.0%

Status: FULL

Alert: ALERT

ThingSpeak updated
```

---

## Industry Applications

This system can be adapted for:

* Smart Cities
* Municipal Corporations
* Airport Waste Management
* Railway Stations
* Shopping Malls
* Universities
* Smart Campuses
* Industrial Parks
* Waste Collection Companies

---

## Future Improvements

* Multi-bin monitoring
* MQTT integration
* Node-RED dashboard
* Mobile application support
* Route optimization for collection vehicles
* Predictive waste generation analytics
* GPS-enabled smart bins
* AI-based collection scheduling

---

## Author

Karthikeya

GitHub: https://github.com/m-karthikeya
