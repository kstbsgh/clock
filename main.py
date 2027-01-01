import time

class delta_time:
    def __init__(self, time_string):
        '''
        Only handles hours, minutes and seconds for now.

        Example:
        time_string = '5h23m12s'
        
        Assuming that the order of h, m and s is the same in time_string
        '''

        t_dict = {'h':0, 'm':0, 's':0}

        self.time_string = time_string
    
        _num = ''                               # a stack which will be cleared when we hit h,m or s.
        for idx, ch in enumerate(time_string):
            if ch.isdigit():                    # look into how str.isdigit() is implemented in C.
                _num += ch
            else:
                assert ch in t_dict.keys(), f"{ch} is not in {h,m,s}."
                t_dict[ch] = int(_num)

                _num = ""

        # rounding off the time properly: 61s -> 1m1s
        # this ensures that we can redefine __eq__ safely, because 61s and 1m1s should be equal
        
        def _overflow_handle(delta_hours, delta_minutes, delta_seconds):           # should this be made a class method instead?
            
            if delta_seconds > 60:
                delta_minutes += delta_seconds // 60
                delta_seconds %= 60

            if delta_minutes > 60:
                delta_hours += delta_minutes // 60
                delta_minutes %= 60

            return {'h': delta_hours, 'm': delta_minutes, 's':delta_seconds}
        
        self.t_dict = _overflow_handle(t_dict['h'], t_dict['m'], t_dict['s']) 

        self.h = self.t_dict['h']
        self.m = self.t_dict['m']
        self.s = self.t_dict['s']
        
        self.rationalised_time_string = f"{self.h}h{self.m}m{self.s}s"
    def __repr__(self):
        return self.rationalised_time_string    # TODO make the __str__ so that the 61s -> 1m1s and not 0h1m1s
    def __eq__(self, other):
        return (self.h == other.h) and (self.m == other.m) and (self.s == other.s)


def timer(del_t : delta_time):
    '''
    sets a timer for del_t time
    makes some noise later.
    For now, I am going with time.perf_counter()
    I will look into how this works and if there are any reasons to change it later.
    '''
    init_time = time.perf_counter()
    # I want this to be so that there is only one check per second, and this doesnt hog my processor.
    

def stopwatch(t):
    pass
