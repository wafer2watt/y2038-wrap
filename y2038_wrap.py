# Add one second to the biggest signed 32-bit count, then read both counts as dates.
import ctypes
from datetime import datetime, timedelta, timezone

EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
YEAR = 365.2425 * 24 * 3600                 # seconds in an average Gregorian year

def as_date(seconds):
    return (EPOCH + timedelta(seconds=seconds)).strftime("%Y-%m-%d %H:%M:%S UTC")

last = ctypes.c_int32(2**31 - 1)            # 2,147,483,647: a 0, then 31 ones
nxt = ctypes.c_int32(last.value + 1)        # the same 32 bits, plus one

for label, n in (("last", last.value), ("plus 1", nxt.value)):
    bits = format(n & 0xFFFFFFFF, "032b")
    print(f"{label:>6}: {n:>14,}  {bits}  {as_date(n)}")

print(f"2**31 seconds = {2**31 / YEAR:.1f} years")
print(f"2**63 seconds = {2**63 / YEAR / 1e9:.1f} billion years")
