#import time
from threading import Event             # understand the ins and outs of this library
from delta_time import delta_time

def timer(del_t : delta_time):
    '''
    sets a timer for del_t time
    makes some noise later.
    '''
    # I want this to not hog my processor.
    print(f"Starting timer for {del_t}")
    Event().wait(del_t.to_seconds())
    print("Done")
    
    # Does this need to return anything? error messages?
    

def stopwatch(t):
    pass
