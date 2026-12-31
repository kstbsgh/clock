import time

class delta_time:
    def __init__(self, time_string):
        '''
        Only handles hours, minutes and seconds for now.

        Example:
        time_string = '5h23m12s'
        
        Assuming that the order of h, m and s is the same in time_string
        '''
        delta_hours = 0
        delta_minutes = 0
        delta_seconds = 0               # TODO we could instead store this in a list or dict

        time_string = time_string
    
        _num = ''                               # a stack which will be cleared when we hit h,m or s.
        for idx, ch in enumerate(time_string):
            if ch.isdigit():                # look into how str.isdigit() is implemented in C.
                _num += ch
            else:
                if ch == 'h':
                    delta_hours = int(_num)
                elif ch == 'm':
                    delta_minutes = int(_num)
                elif ch == 's':
                    delta_seconds = int(_num)

                _num = ""

        # rounding off the time properly: 61s -> 1m1s
        # this ensures that we can redefine __eq__ safely, because 61s and 1m1s should be equal

        if delta_seconds > 60:
            delta_minutes += delta_seconds // 60
            delta_seconds %= 60

        if delta_minutes > 60:
            delta_hours += delta_minutes // 60
            delta_minutes %= 60
        self.delta_hours = delta_hours
        self.delta_minutes = delta_minutes
        self.delta_seconds = delta_seconds
        
        self.rationalised_time_string = f"{self.delta_hours}h{self.delta_minutes}m{self.delta_seconds}s"
    def __repr__(self):
        return self.rationalised_time_string    # TODO make the __str__ so that the 61s -> 1m1s and not 0h1m1s
    def __eq__(self, other):
        return (self.delta_hours == other.delta_hours) and (self.delta_minutes == other.delta_minutes) and (self.delta_seconds == other.delta_seconds)


def timer(t):
    pass
def stopwatch(t):
    pass
