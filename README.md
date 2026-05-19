# Arduino Temperature & Light Monitor

A complete sensor monitoring system built in Tinkercad that reads temperature (TMP36) and light (photoresistor) levels, exports CSV data, and visualizes it with Python.

## Overview

This project demonstrates a full sensor-to-visualization pipeline:
- Hardware simulation in Tinkercad (no physical components needed)
- Arduino C++ code for sensor reading and serial output
- Data export to CSV format
- Python analysis with statistics and graphs

## Technologies Used

| Category | Technologies |
|----------|--------------|
| Simulation | Tinkercad Circuits |
| Embedded | Arduino C++ |
| Data Analysis | Python, Matplotlib |
| Version Control | Git, GitHub |

## What It Does

1. Reads temperature (TMP36 sensor) every 2 seconds
2. Reads light intensity (photoresistor) simultaneously  
3. Outputs data as CSV format: `temperature,light`
4. Exports data to CSV file
5. Generates temperature vs time and light vs time graphs

## Testing Performed

The sensors were tested across their full operational ranges:
- Temperature: -40°C to +125°C (TMP36 range)
- Light: 0 (dark) to 1023 (bright)

## Repository Structure

arduino-temperature-light-monitor/
├── tinkercad_code.ino # Arduino sketch for Tinkercad
├── sensor_data.csv # Raw sensor data collected
├── visualize_data.py # Python visualization script
└── README.md # This file


## How to Run

### Prerequisites
- Tinkercad account (free)
- Python 3.x with matplotlib

### Steps

1. Open the Tinkercad Circuit
   [https://www.tinkercad.com/things/4kzPPVb5YaP-light-and-temp-sensor]

2. Run Simulation
   - Click "Start Simulation"
   - Open Serial Monitor
   - Adjust temperature and light sliders to see real-time changes

3. Export Data
   - Copy Serial Monitor output
   - Save as `sensor_data.csv`

4. Generate Visualization
   ```bash
   python visualize_data.py