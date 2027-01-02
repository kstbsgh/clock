# Timer implementation

I want the timer to take as few resources as possible. I also would like to take the simplest route, one which has the fewest possible external or legacy dependencies. 

[This GeeksforGeeks](https://www.geeksforgeeks.org/python/how-to-make-a-python-program-wait/) talks about different ways for making a Python program wait. 

I don't really know what a thread or a process is yet, but this seems good to me now. I will revisit this when I understand more about how an OS works.

Look into all the methods listed in the GfG page, and see which one would be the most appropriate. (sched vs thread vs time.sleep)

Another way is to use time.perf\_counter, to create start and end times, but I am not sure how to use that efficiently, or if that is even possible
