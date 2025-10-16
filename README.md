# Question 1: Are Django signals executed synchronously or asynchronously?
"""
Answer:
By default, Django signals are synchronous. This means the signal handler executes
immediately when the event is triggered and blocks the caller until it finishes.
"""

# Question 2: Do Django signals run in the same thread as the caller?
"""
Answer:
Yes, Django signals run in the same thread as the caller by default. The signal
handler does not create a new thread unless explicitly done using threading.
"""

# Question 3: Do Django signals run in the same database transaction as the caller?
"""
Answer:
Yes, by default Django signals execute inside the same database transaction.
You can use transaction.on_commit() to perform actions after the transaction commits.
"""

//TASK GIVEN:
"""
Task:
Create a Rectangle class that:
- Initializes with length and width
- Can be iterated over
- Iteration yields {'length': value} first, then {'width': value}
"""
