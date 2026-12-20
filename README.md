# HealthTech Appointment Queue

**Fairness and urgency, in the same waiting room.**

A small Python clinic queue: token numbers, priority (emergency → senior → normal), honest wait-time estimates, and no-show handling. Built from the clinic-operations problems I see in health-tech systems.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-7%20passing-brightgreen)](#tests)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## The problem

A waiting room runs on two promises at once: emergencies cannot wait, and everyone else deserves fairness. Pure first-come-first-served breaks the first promise; pure priority breaks the second — normal patients can wait all morning.

| Situation | What the queue must do |
|---|---|
| Emergency walks in | Seen next, whatever the token order |
| Senior citizen arrives | Ahead of normal queue, behind emergencies |
| Two normal patients | First come, first served — no exceptions |
| Patient doesn't respond | No-show marked, queue moves on, token retired |
| "How long will I wait?" | An honest estimate, not a shrug |

## Features

| Feature | Detail |
|---|---|
| Token numbers | Sequential, never reused — even after no-shows |
| Three priority levels | Emergency, senior, normal |
| Fair ordering | Priority first, arrival time within priority |
| Wait estimates | Queue position × average consult time |
| No-show handling | Retire the token, keep the room's trust |
| Day summary | Waiting / done / no-show counts at a glance |
| Zero dependencies | Pure Python standard library |

## Quick start

```python
from appointment_queue import AppointmentQueue

queue = AppointmentQueue(avg_consult_minutes=10)
queue.check_in("Arun", "normal")            # token 1
queue.check_in("Mrs. Lakshmi", "senior")    # token 2
queue.check_in("Walk-in emergency", "emergency")  # token 3

print([p.name for p in queue.waiting()])
# ['Walk-in emergency', 'Mrs. Lakshmi', 'Arun']

print(queue.estimated_wait(1))  # 20 minutes for Arun
called = queue.call_next()      # emergency first
queue.complete(called.token)
```

Run the demo:

```bash
python3 examples/demo.py
```

```
Token 1: Arun (normal)
Token 2: Mrs. Lakshmi (senior)
Token 3: Walk-in emergency (emergency)
Token 4: Divya (normal)
Token 5: Mr. Joseph (senior)

Call order:
  Token 3 Walk-in emergency - wait ~0 min
  Token 2 Mrs. Lakshmi - wait ~10 min
  Token 5 Mr. Joseph - wait ~20 min
  Token 1 Arun - wait ~30 min
  Token 4 Divya - wait ~40 min
```

## Design decisions

- **Sort by (priority, arrival).** Both promises kept: urgency wins, fairness holds within each level.
- **Tokens are never reused.** The moment two people hold token 7, the waiting room stops trusting the system.
- **Rough but honest wait estimates.** Patients plan tea and phone calls around a number; no number is worse than an approximate one.

More thinking in [notes.md](notes.md).

## Project structure

```
healthtech-appointment-queue/
├── appointment_queue.py        # tokens, priority queue, wait estimates
├── test_appointment_queue.py   # unit tests
├── examples/
│   └── demo.py                 # busy clinic morning demo
├── notes.md                    # design notes
└── README.md
```

## Tests

```bash
python3 -m unittest -v
```

7 tests: priority order, FIFO within priority, token sequence, wait estimates, call/complete flow, no-shows, invalid priority.

## Roadmap

- [ ] Multiple doctors sharing one queue
- [ ] "You are next" notifications
- [ ] Appointment slots mixed with walk-ins
- [ ] FastAPI version with a waiting-room display endpoint

## About

I build ERP, health-tech and AI workflow systems for businesses in India and the GCC. This repo is a small, clean slice of that world — one real problem, solved properly.

**Geetha K S** · Founder @ Kripra's Digital AI · CTO @ Krishvi International
[GitHub](https://github.com/Geetz-Tech) · [Kripra's Digital AI](https://kriprasdigitalai.com)

## License

MIT — see [LICENSE](LICENSE).
