import unittest
from datetime import datetime, timedelta

from appointment_queue import AppointmentQueue


class TestAppointmentQueue(unittest.TestCase):
    def setUp(self):
        self.queue = AppointmentQueue(avg_consult_minutes=10)
        base = datetime(2026, 12, 20, 9, 0)
        self.queue.check_in("Arun", "normal", base)
        self.queue.check_in("Mrs. Lakshmi", "senior", base + timedelta(minutes=5))
        self.queue.check_in("Emergency case", "emergency",
                            base + timedelta(minutes=10))
        self.queue.check_in("Divya", "normal", base + timedelta(minutes=12))

    def test_priority_order(self):
        names = [p.name for p in self.queue.waiting()]
        self.assertEqual(names, ["Emergency case", "Mrs. Lakshmi",
                                 "Arun", "Divya"])

    def test_first_come_within_same_priority(self):
        normal = [p.name for p in self.queue.waiting()
                  if p.priority == "normal"]
        self.assertEqual(normal, ["Arun", "Divya"])

    def test_tokens_are_sequential(self):
        patient = self.queue.check_in("New patient")
        self.assertEqual(patient.token, 5)

    def test_estimated_wait(self):
        self.assertEqual(self.queue.estimated_wait(3), 0)    # emergency
        self.assertEqual(self.queue.estimated_wait(4), 30)   # Divya, 4th

    def test_call_next_and_complete(self):
        called = self.queue.call_next()
        self.assertEqual(called.name, "Emergency case")
        self.queue.complete(called.token)
        self.assertEqual(self.queue.summary()["done"], 1)

    def test_no_show_leaves_queue(self):
        called = self.queue.call_next()
        self.queue.mark_no_show(called.token)
        self.assertNotIn(called, self.queue.waiting())
        self.assertEqual(self.queue.summary()["no_show"], 1)

    def test_invalid_priority_rejected(self):
        with self.assertRaises(ValueError):
            self.queue.check_in("Someone", "vip")


if __name__ == "__main__":
    unittest.main()
