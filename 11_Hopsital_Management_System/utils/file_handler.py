import json
import os

# Get the current project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Existing data folder path
DATA_DIR = os.path.join(BASE_DIR, "data")


def read_file(path):

    if not os.path.exists(path):
        return []

    try:
        with open(path, "r") as f:
            content = f.read().strip()

            if not content:
                return []

            return json.loads(content)

    except json.JSONDecodeError:
        print("Warning: JSON file is corrupted. Resetting file...")
        return []


def write_file(path, data):

    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as f:
        json.dump(data, f, indent=4)


# File paths
PATIENT_FILE = os.path.join(DATA_DIR, "patients.json")
DOCTOR_FILE = os.path.join(DATA_DIR, "doctors.json")
APPOINTMENT_FILE = os.path.join(DATA_DIR, "appointments.json")