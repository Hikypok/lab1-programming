ips = ["192.168.1.1", "10.0.0.5", "192.168.1.1", "172.16.0.1", "10.0.0.5", "8.8.8.8"]

# Через множества избавляюсь от дубликатов:
unique_ips = set(ips)

# Сортировка:
sorted_ips = sorted(unique_ips, key=lambda ip: tuple(map(int, ip.split("."))))
# ip.split(".") - разделяю по октетам
# map(int, ip.split("."))) - делаю элементы типа int
# tuple(map(int, ip.split(".")))) - и создаю кортеж
print(f"Уникальные IP:")
for ip in sorted_ips:
    print(ip)
