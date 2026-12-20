# Notes

Design choices:

1. Priority, then arrival time. Pure priority queues starve normal
   patients all morning; pure FIFO makes emergencies wait. Sorting
   by (priority, arrival) keeps both promises.
2. Tokens are never reused, even after a no-show. The moment two
   people hold token 7, the waiting room stops trusting the system.
3. Wait estimate is position x average consult time. It is a rough
   number, but an honest rough number beats no number - patients
   plan tea and phone calls around it.

Next: multiple doctors sharing one queue, and SMS-style "you are
next" notifications.
