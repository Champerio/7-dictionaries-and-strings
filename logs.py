logs = """
127.0.0.1 -- [10/Oct/2024:13:55:36] "GET /api/users HTTP/1.1" 200 512 -
192.168.1.10 -- [10/Oct/2024:13:56:01] "GET /missing HTTP/1.1" 404 128 -
127.0.0.1 -- [10/Oct/2024:13:57:02] "GET /api/users HTTP/1.1" 200 512 -
192.168.1.20 -- [10/Oct/2024:13:58:10] "GET /home HTTP/1.1" 200 256 -
192.168.1.30 -- [10/Oct/2024:13:59:15] "GET /login HTTP/1.1" 200 300 -
192.168.1.40 -- [10/Oct/2024:14:00:20] "GET /home HTTP/1.1" 200 256 -
"""

ips = {}
codes = {}
paths = {}
total = 0
size = 0

for line in logs.strip().splitlines(): # strip уберет лишние пробелы, а splitlines разобьет строку на список отдельных строчек
    words = line.split()

    # Считаем слова с нуля. Для первой строки получим:
    ip = words[0]       # 127.0.0.1
    path = words[4]     # /api/users
    code = words[6]     # 200
    size += int(words[7])  # прибавляем 512 байт
    total += 1 # счетчик запросов

    # Если видим адрес впервые, начинаем счёт с нуля.
    if ip not in ips:
        ips[ip] = 0 # присваивеам значение 0 выбранному айпи
    ips[ip] += 1 

    # Так же считаем коды и пути.
    if code not in codes:
        codes[code] = 0
    codes[code] += 1

    if path not in paths:
        paths[path] = 0
    paths[path] += 1


# Ставим число первым, чтобы питон сортировал по количеству
def rating(data):
    result = []
    for name in data:
        result.append([data[name], name]) # Добавляем в список result новую переменную, например 2, 127.0.0.1
    result.sort(reverse=True)  # От большего к меньшему
    return result


print("Топ-5 IP-адресов")
for count, ip in rating(ips)[:5]: # count = 2 ip = 127...
    percent = count / total * 100 # колво запросов на тотал запросов на 100
    print(f"{ip} - запросов: {count} - {percent:.1f}%")

print("Все коды ответа")
for count, code in rating(codes):
    percent = count / total * 100
    print(f"{code} - запросов: {count} - {percent:.1f}%")

print("Топ-3 путей")
for count, path in rating(paths)[:3]:
    print(f"{path} - запросов: {count}")

print("Всего байт:", size)