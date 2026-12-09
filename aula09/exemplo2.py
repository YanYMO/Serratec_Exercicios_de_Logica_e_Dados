times = ("flamnego", "vasco", "botafogo", "fluminense", "américa", "serrano")

print(times)
print(sorted(times))
print(tuple(reversed(times)))
print(sorted(times, reverse=True))

times2 = (
    (1, "flamnego"), 
    (2, "vasco"), 
    (3, "botafogo"), 
    (4, "fluminense"), 
    (5, "américa"), 
    (6, "serrano"))

print(sorted(times2, key=lambda time:time[1], reverse=False))