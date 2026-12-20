"""Demo: a busy clinic morning."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from appointment_queue import AppointmentQueue

queue = AppointmentQueue(avg_consult_minutes=10)
for name, priority in [("Arun", "normal"), ("Mrs. Lakshmi", "senior"),
                       ("Walk-in emergency", "emergency"),
                       ("Divya", "normal"), ("Mr. Joseph", "senior")]:
    patient = queue.check_in(name, priority)
    print(f"Token {patient.token}: {name} ({priority})")

print("\nCall order:")
for patient in queue.waiting():
    wait = queue.estimated_wait(patient.token)
    print(f"  Token {patient.token} {patient.name} - wait ~{wait} min")

called = queue.call_next()
print(f"\nNow seeing token {called.token}: {called.name}")
queue.complete(called.token)
next_patient = queue.call_next()
print(f"Token {next_patient.token} did not respond - marked no-show")
queue.mark_no_show(next_patient.token)
print("Summary:", queue.summary())
