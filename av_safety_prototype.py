#!/usr/bin/env python3
"""
Autonomous Vehicle Safety Monitoring Prototype
----------------------------------------------
Simulates a safety-critical monitoring and emergency braking system
for an autonomous vehicle.

Features:
- Simulated sensor inputs (distance to obstacle, collision risk)
- Real-time risk analysis
- Automatic emergency braking decision
- Simple terminal dashboard

Author: Tung Anh Bao NGUYEN
Student ID: s224516098
"""

import random
import time
import threading
from datetime import datetime

# -----------------------------
# Global parameters
# -----------------------------
SAFE_DISTANCE = 50         # metres: distance below which the vehicle is too close to an obstacle
RISK_THRESHOLD = 80        # %: collision risk above which braking is triggered
SLEEP_INTERVAL = 1.0       # seconds: update rate
LOG_FILE = "event_log.txt" # file to record high-risk events


# =========================================================
# Sensor Simulator
# =========================================================
class SensorSimulator:
    """
    Simulate sensor readings: distance (m) and collision risk (%)
    """
    def __init__(self):
        self.distance = 100
        self.collision_risk = 0

    def update(self):
        """Generate new random sensor data each cycle"""
        self.distance = random.randint(10, 120)          # metres
        self.collision_risk = random.randint(0, 100)     # %

    def get_data(self):
        """Return current sensor data as a tuple"""
        return self.distance, self.collision_risk


# =========================================================
# Risk Detection Module
# =========================================================
class RiskDetectionModule:
    """
    Analyse sensor data to detect potential collisions
    """
    def __init__(self, safe_distance: int, risk_threshold: int):
        self.safe_distance = safe_distance
        self.risk_threshold = risk_threshold

    def analyse(self, distance: int, collision_risk: int) -> bool:
        """
        Return True if emergency braking is required
        """
        too_close = distance < self.safe_distance
        high_risk = collision_risk > self.risk_threshold
        return too_close and high_risk


# =========================================================
# Braking Control Module
# =========================================================
class BrakingControlModule:
    """
    Decide and execute emergency braking
    """
    def __init__(self, log_file: str):
        self.log_file = log_file

    def trigger_emergency_brake(self, distance: int, risk: int):
        """
        Simulate emergency braking and log the event
        """
        msg = (f"{datetime.now():%Y-%m-%d %H:%M:%S} | "
               f"Emergency Brake Activated! "
               f"Distance={distance}m, Risk={risk}%")
        print("⚠ " + msg)
        self._log_event(msg)

    def _log_event(self, message: str):
        """Write the high-risk event to a log file"""
        with open(self.log_file, "a") as f:
            f.write(message + "\n")


# =========================================================
# Dashboard
# =========================================================
class Dashboard:
    """
    Simple terminal-based dashboard to display system status
    """
    @staticmethod
    def display(distance: int, risk: int, status: str):
        print(f"Distance: {distance:>3} m | Collision risk: {risk:>3}% | Status: {status}")


# =========================================================
# Main Monitoring System
# =========================================================
class AutonomousVehicleSafetySystem:
    """
    Integrates all modules: sensors, risk detection, braking, and dashboard.
    """
    def __init__(self):
        self.sensor = SensorSimulator()
        self.detector = RiskDetectionModule(SAFE_DISTANCE, RISK_THRESHOLD)
        self.brake = BrakingControlModule(LOG_FILE)

    def run(self):
        """
        Main monitoring loop: update sensors, analyse risk,
        display dashboard and trigger braking when needed.
        """
        print("=== Autonomous Vehicle Safety Monitoring Prototype ===\n")
        print("Press Ctrl+C to stop.\n")

        while True:
            self.sensor.update()
            distance, risk = self.sensor.get_data()

            if self.detector.analyse(distance, risk):
                self.brake.trigger_emergency_brake(distance, risk)
                Dashboard.display(distance, risk, "Emergency Brake Activated")
            else:
                Dashboard.display(distance, risk, "Monitoring - All clear")

            time.sleep(SLEEP_INTERVAL)


# =========================================================
# Entry Point
# =========================================================
if __name__ == "__main__":
    try:
        system = AutonomousVehicleSafetySystem()
        system.run()
    except KeyboardInterrupt:
        print("\nSystem stopped by user.")
