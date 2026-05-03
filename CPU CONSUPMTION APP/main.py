import matplotlib.pyplot as plt
import psutil as p
app_name_list = []
app_name_percentage_list = []
count= 0
for process in p.process_iter():
    count += 1
    if count <= 10:
        name = process.name()        
        cpu_usage = p.cpu_percent()
        print('name : ', name,'-- cpu usage : ', cpu_usage)
        app_name_list.append(name)
        app_name_percentage_list.append(cpu_usage)

plt.figure(figsize=(15, 7))
plt.xlabel('Application Name')
plt.ylabel('CPU Usage Percentage')
plt.bar(app_name_list, app_name_percentage_list, width=0.6, color = ('blue', 'orange', 'green', 'red', 'purple','black','gold', 'cyan'))
plt.show()
