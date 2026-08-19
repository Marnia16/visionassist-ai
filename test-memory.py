import time
from memory import store_object, recall_object, clear_db

clear_db()  # start fresh each test run

# Simulate detections that Person 1 / Person 2 would normally send
store_object("keys", "table", ["laptop"])
store_object("bottle", "desk", ["phone"])
store_object("keys", "shelf", ["backpack"])  # more recent keys sighting
time.sleep(65)
# Test recall
print(recall_object("keys"))     # should return SHELF (most recent), not table
print(recall_object("bottle"))   # should return desk beside phone
print(recall_object("wallet"))   # should say "haven't seen yet"
# No nearby object
store_object("umbrella", "chair", [])
print(recall_object("umbrella"))  # should NOT crash, no "beside your X" phrase

# Case sensitivity check
print(recall_object("KEYS"))  # should still work (lowercase conversion)