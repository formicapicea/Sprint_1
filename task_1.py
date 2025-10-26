times = '1h 45m,360s,25m,30m 120s,2h 60s'
times_list = times.split(',')
total_minutes = 0


for time in times_list:
    time_pieces = time.split()
    seconds = 0
    for time_piece in time_pieces:
        if time_piece[-1] == 'h':
            seconds += int(time_piece[:-1]) * 3600
        elif time_piece[-1] == 'm':
            seconds += int(time_piece[:-1]) * 60
        elif time_piece[-1] == 's':
            seconds += int(time_piece[:-1])
    total_minutes += seconds / 60

print(total_minutes)
