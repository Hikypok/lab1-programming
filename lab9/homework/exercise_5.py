def analyze_logs(filename: str) -> None:
    unique_ips: set[str] = set()  # Множество для уникальных IP
    ip_counts: dict[str, int] = {}  # Словарь для подсчета статусов 200
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                # Ожидаемый формат: [IP] [STATUS]
                parts = line.strip().split()
                if len(parts) >= 2:
                    ip = parts[0].strip("[]")
                    status = parts[1].strip("[]")
                    unique_ips.add(ip)  # Добавляем в множество (дубликаты игнорируются)
                    if status == "200":
                        ip_counts[ip] = ip_counts.get(ip, 0) + 1
    except FileNotFoundError:
        print("Файл логов не найден!")
        return
    print(f"Уникальные IP: {len(unique_ips)}")
    print(f"Запросы со статусом 200:")
    for ip, count in ip_counts.items():
        print(f"  {ip}: {count}")


analyze_logs("log.txt")
