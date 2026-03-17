import test_functions

MICROSECONDS_IN_MILLISECONDS = 1000

MILLISECONDS_IN_SECONDS = 1000
MICROSECONDS_IN_SECONDS = MICROSECONDS_IN_MILLISECONDS * MILLISECONDS_IN_SECONDS

SECONDS_IN_MINUTES = 60
MILLISECONDS_IN_MINUTES = MILLISECONDS_IN_SECONDS * SECONDS_IN_MINUTES
MICROSECONDS_IN_MINUTES = MICROSECONDS_IN_MILLISECONDS * MILLISECONDS_IN_MINUTES

MINUTES_IN_HOURS = 60
SECONDS_IN_HOURS = SECONDS_IN_MINUTES * MINUTES_IN_HOURS
MILLISECONDS_IN_HOURS = MILLISECONDS_IN_SECONDS * SECONDS_IN_HOURS
MICROSECONDS_IN_HOURS = MICROSECONDS_IN_MILLISECONDS * MILLISECONDS_IN_HOURS

HOURS_IN_DAYS = 24
MINUTES_IN_DAYS = MINUTES_IN_HOURS * HOURS_IN_DAYS
SECONDS_IN_DAYS = SECONDS_IN_MINUTES * MINUTES_IN_DAYS
MILLISECONDS_IN_DAYS = MILLISECONDS_IN_SECONDS * SECONDS_IN_DAYS
MICROSECONDS_IN_DAYS = MICROSECONDS_IN_MILLISECONDS * MILLISECONDS_IN_DAYS

def milliseconds(microseconds=0):
    microseconds = round(microseconds)

    return round(microseconds / MICROSECONDS_IN_MILLISECONDS)

def seconds(microseconds=0):
    microseconds = round(microseconds)

    return round(microseconds / MICROSECONDS_IN_SECONDS)

def minutes(microseconds=0):
    microseconds = round(microseconds)

    return round(microseconds / MICROSECONDS_IN_MINUTES)

def hours(microseconds=0):
    microseconds = round(microseconds)

    return round(microseconds / MICROSECONDS_IN_HOURS)

def days(microseconds=0):
    microseconds = round(microseconds)

    return round(microseconds / MICROSECONDS_IN_DAYS)

def milliseconds_microseconds(microseconds=0):
    microseconds = round(microseconds)

    milliseconds_ = microseconds // MICROSECONDS_IN_MILLISECONDS
    microseconds = microseconds % MICROSECONDS_IN_MILLISECONDS

    return milliseconds_, microseconds

def seconds_milliseconds_microseconds(microseconds=0):
    microseconds = round(microseconds)

    seconds_ = microseconds // MICROSECONDS_IN_SECONDS
    microseconds = microseconds % MICROSECONDS_IN_SECONDS

    milliseconds_, microseconds = milliseconds_microseconds(microseconds)

    return seconds_, milliseconds_, microseconds

def minutes_seconds_milliseconds_microseconds(microseconds=0):
    microseconds = round(microseconds)

    minutes_ = microseconds // MICROSECONDS_IN_MINUTES
    microseconds = microseconds % MICROSECONDS_IN_MINUTES

    seconds_, milliseconds_, microseconds = seconds_milliseconds_microseconds(microseconds)

    return minutes_, seconds_, milliseconds_, microseconds

def hours_minutes_seconds_milliseconds_microseconds(microseconds=0):
    microseconds = round(microseconds)

    hours_ = microseconds // MICROSECONDS_IN_HOURS
    microseconds = microseconds % MICROSECONDS_IN_HOURS
    
    minutes_, seconds_, milliseconds_, microseconds = minutes_seconds_milliseconds_microseconds(microseconds)
    
    return hours_, minutes_, seconds_, milliseconds_, microseconds

def days_hours_minutes_seconds_milliseconds_microseconds(microseconds=0):
    microseconds = round(microseconds)

    days_ = microseconds // MICROSECONDS_IN_DAYS
    microseconds = microseconds % MICROSECONDS_IN_DAYS
    
    hours_, minutes_, seconds_, milliseconds_, microseconds = hours_minutes_seconds_milliseconds_microseconds(microseconds)

    return days_, hours_, minutes_, seconds_, milliseconds_, microseconds

def dd_hh_mm_ss(microseconds=0):
    microseconds = round(microseconds)

    # Round to the nearest second
    microseconds = seconds(microseconds) * MICROSECONDS_IN_SECONDS
    days_, hours_, minutes_, seconds_, milliseconds_, microseconds = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
    assert milliseconds_ == microseconds == 0
    return f"{days_:02}:{hours_:02}:{minutes_:02}:{seconds_:02}"

def adaptive(microseconds=0):
    microseconds = round(microseconds)

    days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)

    if days_ > 0:
        # Round to the nearest hour
        microseconds = hours(microseconds) * MICROSECONDS_IN_HOURS
        days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
        assert minutes_ == seconds_ == milliseconds_ == microseconds_ == 0
        return f"{days_}d{hours_}h" if hours_ else f"{days_}d"
    elif hours_ > 0: # days_ == 0
        # Round to the nearest minute
        microseconds = minutes(microseconds) * MICROSECONDS_IN_MINUTES
        days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
        assert seconds_ == milliseconds_ == microseconds_ == 0
        if days_ == 1:
            assert hours_ == minutes_ == 0
            return "1d"
        else:
            return f"{hours_}h{minutes_}m" if minutes_ else f"{hours_}h"
    elif minutes_ > 0: # days_ == hours_ == 0
        # Round to the nearest second
        microseconds = seconds(microseconds) * MICROSECONDS_IN_SECONDS
        days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
        assert milliseconds_ == microseconds_ == 0
        if hours_ == 1:
            assert minutes_ == seconds_ == 0
            return "1h"
        else:
            return f"{minutes_}m{seconds_}s" if seconds_ else f"{minutes_}m"
    elif seconds_ > 0: # days_ == hours_ == minutes_ == 0
        digits = len(str(seconds_))
        if digits == 2:
            # Round to the nearest millisecond hundredth
            microseconds_in_hundred_milliseconds = MICROSECONDS_IN_MILLISECONDS*100
            microseconds = round(microseconds / microseconds_in_hundred_milliseconds) * microseconds_in_hundred_milliseconds
            days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
            padded = f"{milliseconds_:03}"
            assert int(padded[1]) ==  int(padded[2]) == microseconds_ == 0
            if minutes_ == 1:
                assert seconds_ == milliseconds_ == 0
                return "1m"
            else:
                return f"{seconds_}.{padded[0]}s" if int(padded[0]) else f"{seconds_}s"
        else: # digits == 1
            # Round to the nearest millisecond tenth
            microseconds_in_ten_milliseconds = MICROSECONDS_IN_MILLISECONDS*10
            microseconds = round(microseconds / microseconds_in_ten_milliseconds) * microseconds_in_ten_milliseconds
            days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
            padded = f"{milliseconds_:03}"
            assert int(padded[2]) == microseconds_ == 0
            if seconds_ == 10:
                assert milliseconds_ == 0
                return "10s"
            else:
                return f"{seconds_}.{padded[0]}{padded[1]}s" if int(padded[0]) or int(padded[1]) else f"{seconds_}s"
    elif milliseconds_ > 0: # days_ == hours_ == minutes_ == seconds_ == 0
        digits = len(str(milliseconds_))
        if digits == 3:
            # Round to the nearest millisecond
            microseconds = milliseconds(microseconds) * MICROSECONDS_IN_MILLISECONDS
            days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
            assert microseconds_ == 0
            if seconds_ == 1:
                assert milliseconds_ == 0
                return "1s"
            else:
                return f"{milliseconds_}ms"
        elif digits == 2:
            # Round to the nearest microsecond hundredth
            microseconds = round(microseconds / 100) * 100
            days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
            padded = f"{microseconds_:03}"
            assert int(padded[1]) ==  int(padded[2]) == 0
            if milliseconds_ == 100:
                assert microseconds_ == 0
                return "100ms"
            else:
                return f"{milliseconds_}.{padded[0]}ms" if int(padded[0]) else f"{milliseconds_}ms"
        else: # digits == 1
            # Round to the nearest microsecond tenth
            microseconds = round(microseconds / 10) * 10
            days_, hours_, minutes_, seconds_, milliseconds_, microseconds_ = days_hours_minutes_seconds_milliseconds_microseconds(microseconds)
            padded = f"{microseconds_:03}"
            assert int(padded[2]) == 0
            if milliseconds_ == 10:
                assert microseconds_ == 0
                return "10ms"
            else:
                return f"{milliseconds_}.{padded[0]}{padded[1]}ms" if int(padded[0]) or int(padded[1]) else f"{milliseconds_}ms"
    else: # days_ == hours_ == minutes_ == seconds_ == milliseconds_ == 0
        assert microseconds == microseconds_
        return f"{microseconds_}μs"

def microseconds_in(days_=0, hours_=0, minutes_=0, seconds_=0, milliseconds_=0, microseconds_=0):
    return (
           days_ * MICROSECONDS_IN_DAYS +
           hours_ * MICROSECONDS_IN_HOURS +
           minutes_ * MICROSECONDS_IN_MINUTES +
           seconds_ * MICROSECONDS_IN_SECONDS +
           milliseconds_ * MICROSECONDS_IN_MILLISECONDS +
           microseconds_
    )

def test_adaptive():
    return test_functions.test_tuples(
        [
            ("120d", adaptive(microseconds_in(120))),
            ("120d10h", adaptive(microseconds_in(120,10))),
            ("120d23h", adaptive(microseconds_in(120,23))),
            ("120d23h", adaptive(microseconds_in(120,23,0,35))),
            ("121d", adaptive(microseconds_in(120,23,40))),
            ("120d14h", adaptive(microseconds_in(120,14,29,59,999,999))),
            ("120d15h", adaptive(microseconds_in(120,14,30,0,0,1))),
            ("23h45m", adaptive(microseconds_in(0,23,45))),
            ("23h45m", adaptive(microseconds_in(0,23,45,23))),
            ("23h46m", adaptive(microseconds_in(0,23,45,34))),
            ("23h59m", adaptive(microseconds_in(0,23,59,0,999))),
            ("23h59m", adaptive(microseconds_in(0,23,59,0,999,999))),
            ("1d", adaptive(microseconds_in(0,23,59,59,999,999))),
            ("1d", adaptive(microseconds_in(0,23,59,59))),
            ("15h", adaptive(microseconds_in(0,15))),
            ("50m10s", adaptive(microseconds_in(0,0,50,10))),
            ("50m10s", adaptive(microseconds_in(0,0,50,10))),
            ("50m11s", adaptive(microseconds_in(0,0,50,10,999))),
            ("50m10s", adaptive(microseconds_in(0,0,50,10,499,999))),
            ("50m11s", adaptive(microseconds_in(0,0,50,10,500,1))),
            ("59m59s", adaptive(microseconds_in(0,0,59,59))),
            ("1h", adaptive(microseconds_in(0,0,59,59,900))),
            ("52m", adaptive(microseconds_in(0,0,51,59,820))),
            ("41m", adaptive(microseconds_in(0,0,41))),
            ("59.9s", adaptive(microseconds_in(0,0,0,59,900))),
            ("1m", adaptive(microseconds_in(0,0,0,59,990))),
            ("1m", adaptive(microseconds_in(0,0,0,59,999))),
            ("27s", adaptive(microseconds_in(0,0,0,27))),
            ("27s", adaptive(microseconds_in(0,0,0,27,5))),
            ("27s", adaptive(microseconds_in(0,0,0,27,0,5))),
            ("28.6s", adaptive(microseconds_in(0,0,0,28,599,999))),
            ("28.5s", adaptive(microseconds_in(0,0,0,28,540))),
            ("500ms", adaptive(microseconds_in(0,0,0,0,500))),
            ("999ms", adaptive(microseconds_in(0,0,0,0,999))),
            ("999ms", adaptive(microseconds_in(0,0,0,0,999,380))),
            ("1s", adaptive(microseconds_in(0,0,0,0,999,660))),
            ("21ms", adaptive(microseconds_in(0,0,0,0,21))),
            ("21.5ms", adaptive(microseconds_in(0,0,0,0,21,451))),
            ("99ms", adaptive(microseconds_in(0,0,0,0,99))),
            ("99.9ms", adaptive(microseconds_in(0,0,0,0,99,900))),
            ("100ms", adaptive(microseconds_in(0,0,0,0,99,990))),
            ("7ms", adaptive(microseconds_in(0,0,0,0,7))),
            ("7.06ms", adaptive(microseconds_in(0,0,0,0,7,56))),
            ("7.57ms", adaptive(microseconds_in(0,0,0,0,7,566))),
            ("9.91ms", adaptive(microseconds_in(0,0,0,0,9,912))),
            ("9.99ms", adaptive(microseconds_in(0,0,0,0,9,994))),
            ("10ms", adaptive(microseconds_in(0,0,0,0,9,997))),
            ("789μs", adaptive(microseconds_in(0,0,0,0,0,789))),
            ("89μs", adaptive(microseconds_in(0,0,0,0,0,89))),
            ("0μs", adaptive(microseconds_in())),
            ("10ms", adaptive(10010.0)),
            ("10.1ms", adaptive(10100.1)),
            ("11ms", adaptive(10949.9)),
            ("11ms", adaptive(10950.1)),
            ("10s", adaptive(10010000.2)),
        ]
    )

if __name__ == "__main__":
    exit(not test_functions.test_functions([test_adaptive]))
