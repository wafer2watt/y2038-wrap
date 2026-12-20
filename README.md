# y2038-wrap

A small Python script that shows the Year 2038 problem: it adds one second to the biggest signed 32-bit count of
Unix time (2,147,483,647, which is 03:14:07 UTC on 19 January 2038) and reads both counts as dates. The extra second
wraps the count to -2,147,483,648, which reads as 20:45:52 UTC on 13 December 1901.

Run it with Python 3 (no packages needed):

```
python3 y2038_wrap.py
```

Output, as printed on our run (`y2038_wrap.out`):

```
  last:  2,147,483,647  01111111111111111111111111111111  2038-01-19 03:14:07 UTC
plus 1: -2,147,483,648  10000000000000000000000000000000  1901-12-13 20:45:52 UTC
2**31 seconds = 68.1 years
2**63 seconds = 292.3 billion years
```

`ctypes.c_int32` keeps the value inside 32 bits the way a C `int32_t` does, so the plus-one wraps instead of growing.

From Wafer to Watt: https://www.youtube.com/@wafer2watt
