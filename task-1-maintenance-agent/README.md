# Task 1: Intelligent Maintenance Agent

The agent accepts a maintenance complaint, applies documented keyword rules, creates a validated structured result, and stores it in SQLite.

## Classification

- **Electrical:** wiring, motors, power, overheating, smoke, sparks
- **Mechanical:** belts, bearings, gears, pumps, vibration, noise
- **Sensor:** sensors, temperature readings, displays, calibration
- **Unknown:** no clear or conflicting match

Priority is **High** for stopped equipment or safety hazards, **Medium** for reduced/intermittent operation or abnormal noise/vibration, and **Low** otherwise.

## Run

```powershell
cd task-1-maintenance-agent
python main.py "Motor wiring is damaged"
python main.py "Conveyor belt is making noise"
python main.py "Temperature sensor is not responding"
python main.py "Machine stopped due to overheating"
python main.py --list
```
