"""Clinic appointment queue with tokens and priority.

A clinic waiting room runs on fairness and urgency at the same time.
Emergencies go first, seniors should not wait behind everyone, and
everyone else wants an honest estimate of how long they will wait.
This module models that queue with token numbers.
"""
from dataclasses import dataclass, field
from datetime import datetime

# Lower number = seen sooner.
PRIORITY = {"emergency": 0, "senior": 1, "normal": 2}


@dataclass
class Patient:
    token: int
    name: str
    priority: str
    arrived_at: datetime
    status: str = "waiting"    # waiting / in_consult / done / no_show


class AppointmentQueue:
    def __init__(self, avg_consult_minutes=10):
        self.avg_consult_minutes = avg_consult_minutes
        self.patients = []
        self._next_token = 1

    def check_in(self, name, priority="normal", arrived_at=None):
        priority = priority.lower()
        if priority not in PRIORITY:
            raise ValueError(f"priority must be one of {tuple(PRIORITY)}")
        patient = Patient(self._next_token, name, priority,
                          arrived_at or datetime.now())
        self._next_token += 1
        self.patients.append(patient)
        return patient

    def waiting(self):
        """Waiting patients in the order they will be called.

        Priority first, then arrival time - so within the same
        priority, first come is still first served.
        """
        return sorted(
            (p for p in self.patients if p.status == "waiting"),
            key=lambda p: (PRIORITY[p.priority], p.arrived_at, p.token))

    def call_next(self):
        queue = self.waiting()
        if not queue:
            return None
        patient = queue[0]
        patient.status = "in_consult"
        return patient

    def complete(self, token):
        patient = self._find(token)
        patient.status = "done"
        return patient

    def mark_no_show(self, token):
        """Patient did not respond when called. Token is retired, not
        reused - reusing numbers confuses the whole waiting room."""
        patient = self._find(token)
        patient.status = "no_show"
        return patient

    def estimated_wait(self, token):
        """Minutes until this patient is likely called."""
        queue = self.waiting()
        for position, patient in enumerate(queue):
            if patient.token == token:
                return position * self.avg_consult_minutes
        raise KeyError(f"token not waiting: {token}")

    def summary(self):
        counts = {}
        for patient in self.patients:
            counts[patient.status] = counts.get(patient.status, 0) + 1
        return {"total": len(self.patients), **counts}

    def _find(self, token):
        for patient in self.patients:
            if patient.token == token:
                return patient
        raise KeyError(f"unknown token: {token}")


if __name__ == "__main__":
    queue = AppointmentQueue(avg_consult_minutes=10)
    queue.check_in("Arun", "normal")
    queue.check_in("Mrs. Lakshmi", "senior")
    queue.check_in("Walk-in emergency", "emergency")
    queue.check_in("Divya", "normal")
    print("Call order:", [(p.token, p.name) for p in queue.waiting()])
    print("Divya waits about", queue.estimated_wait(4), "minutes")
    called = queue.call_next()
    print("Now seeing:", called.token, called.name)
    queue.complete(called.token)
    queue.mark_no_show(queue.call_next().token)
    print("Summary:", queue.summary())
