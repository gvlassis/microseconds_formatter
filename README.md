# microseconds_formatter

## Description
Convenient Python formatter from and to microseconds (floats are internally rounded to integers). It supports the dd:hh:mm:ss format, as well as a human-friendly adaptive format. It uses [test_functions](https://github.com/gvlassis/test_functions) for minimal testing.

## Getting Started
1) Install/update(-U) microseconds_formatter from GitHub

```bash
pip install -U git+https://github.com/gvlassis/microseconds_formatter
```

2) Convert from bigger to smaller units and vice versa via constants and functions respectively

```python
import microseconds_formatter

# big -> small
microseconds_in_six_hours = 6 * microseconds_formatter.MICROSECONDS_IN_HOURS
seconds_in_five_days = 5 * microseconds_formatter.SECONDS_IN_DAYS

# small -> big
print(microseconds_formatter.seconds(1_534_001)) # 2 seconds
print(microseconds_formatter.minutes(30.6*60*10**6)) # 31 minutes
```

3) Convert microseconds to the dd:hh:mm:ss format

```python
microseconds_formatter.dd_hh_mm_ss((3*3600+25*60+13)*10**6) # 00:03:25:13
```

4) Convert microseconds to the human-friendly adaptive format

```python
microseconds_formatter.adaptive((3*3600+25*60+13)*10**6) # 3h25m
microseconds_formatter.adaptive((4*24+6)*3600*10**6) # 4d6h
```

5) Run the tests

```bash
python ./microseconds_formatter/microseconds_formatter.py
```
