string = '1h 45m,360s,25m,30m 120s,2h 60s'
time = string.split(',')
all_min = 0
for i in range(len(time)):
    new_time = time[i].split(' ')
    for s in new_time:
        if s[-1] == 'h':
            all_min += int(s.replace('h', ''))*60
        elif s[-1] == 'm':
            all_min += int(s.replace('m', ''))
        else:
            all_min += int(s.replace('s', ''))//60

print(all_min)
