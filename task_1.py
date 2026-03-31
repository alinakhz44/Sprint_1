# '1h 45m,360s,25m,30m 120s,2h 60s'
data = '1h 45m,360s,25m,30m 120s,2h 60s'
time_list = data.split(',')
total_minutes = 0

for i in time_list:
    elements = i.split()
    for element in elements:
        if 'h' in element:
            hours = int(element.replace('h', ''))
            total_minutes += hours * 60
        elif 'm' in element:
            minutes = int(element.replace('m', ''))
            total_minutes += minutes
        elif 's' in element:
            seconds = int(element.replace('s', ''))
            total_minutes += seconds // 60
            
print(total_minutes)