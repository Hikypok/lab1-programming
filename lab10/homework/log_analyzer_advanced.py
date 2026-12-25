from collections import Counter


def analyze_logs(filename: str = "app.log", report_file: str = "report.txt") -> None:
    """Анализирует лог-файл и формирует текстовый отчет. Подсчитывает уровни ошибок и находит IP с наибольшим числом сбоев."""
    levels: Counter[str] = Counter()  # Словарь для подсчета уровней
    error_ips: Counter[str] = Counter()  # Словарь для подсчета ошибок по IP
    unique_ips: set[str] = set()  # Множество уникальных адресов
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) < 4:
                    continue  # Пропускаем некорректные строки
                # Извлекаем уровень (обычно в квадратных скобках)
                level_part = parts[2]
                level = level_part.strip("[]")
                # Извлекаем IP (следующий элемент после уровня)
                ip = parts[3]
                levels[level] += 1
                unique_ips.add(ip)
                # Считаем только ошибки для поиска проблемного IP
                if level == "ERROR":
                    error_ips[ip] += 1
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден!")
        return
    # Формирование отчета
    report_lines = [
        "=== ОТЧЕТ ПО АНАЛИЗУ ЛОГОВ ===",
        f"Всего записей: {sum(levels.values())}",
        f"Ошибок (ERROR): {levels.get('ERROR', 0)}",
        f"Предупреждений (WARNING): {levels.get('WARNING', 0)}",
        f"Информационных (INFO): {levels.get('INFO', 0)}",
        f"Уникальных IP-адресов: {len(unique_ips)}",
        "",
    ]
    if error_ips:
        worst_ip, count = error_ips.most_common(1)[0]
        report_lines.append(f"Самый проблемный IP: {worst_ip} ({count} ошибок)")
    # Вывод в консоль и сохранение в файл
    report_text = "\n".join(report_lines)
    print(report_text)
    with open(report_file, "w", encoding="utf-8") as f:
        f.write(report_text)
    print(f"\nОтчет успешно сохранен в {report_file}")


analyze_logs()
