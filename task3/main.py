import timeit


# Алгоритм Кнута-Морріса-Пратта
def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps

def kmp_search(main_string, pattern):
    M = len(pattern)
    N = len(main_string)

    if M == 0:
        return 0

    lps = compute_lps(pattern)

    i = 0  
    j = 0 

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1  

# Алгоритм Боєра-Мура
def build_shift_table(pattern):
    table = {}
    length = len(pattern)
    
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    
    table.setdefault(pattern[-1], length)
    return table

def boyer_moore_search(text, pattern):
    if not pattern:
        return 0

    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        bad_char = text[i + len(pattern) - 1]
        shift = shift_table.get(bad_char, len(pattern))
        i += shift

    return -1


# Алгоритм Рабіна-Карпа
def polynomial_hash(s, base=256, modulus=101):
    hash_value = 0
    n = len(s)
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1, modulus)
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(main_string, substring):
    substring_length = len(substring)
    main_string_length = len(main_string)

    if substring_length == 0:
        return 0
    if substring_length > main_string_length:
        return -1

    base = 256
    modulus = 101

    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1, modulus)

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i+substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1

def measure_time(func, text, pattern, repeats=10):
    def run_search():
        func(text, pattern)
    return timeit.timeit(run_search, number=repeats)


def benchmark_for_text(text, text_name):
    print("\n=== Результати для", text_name, "===")

    if text_name == "Стаття 1":
        existing_substring = "розгорнутий список"
    else:
        existing_substring = "двійковий пошук"

    missing_substring = "3475728432_АКІАВВІАУЦВІаІ"

    algorithms = [
        ("KMP", kmp_search),
        ("Boyer Moore", boyer_moore_search),
        ("Rabin Karp", rabin_karp_search),
    ]

    repeats = 10
    results = []

    for name, func in algorithms:
        t1 = measure_time(func, text, existing_substring, repeats)
        t2 = measure_time(func, text, missing_substring, repeats)
        results.append((name, t1, t2))
        print(name.ljust(11), "| існуючий:", f"{t1:.6f}", "c | вигаданий:", f"{t2:.6f}", "c")

    best_exist_name = None
    best_exist_time = None
    best_missing_name = None
    best_missing_time = None

    for name, t1, t2 in results:
        if best_exist_time is None or t1 < best_exist_time:
            best_exist_time = t1
            best_exist_name = name
        if best_missing_time is None or t2 < best_missing_time:
            best_missing_time = t2
            best_missing_name = name

    print("\nНайшвидший для існуючого підрядка в", text_name + ":", best_exist_name)
    print("Найшвидший для вигаданого підрядка в", text_name + ":", best_missing_name)

    return results


def main():
    with open("article1.txt", "r", encoding="utf-8") as f1:
        text1 = f1.read()

    with open("article2.txt", "r", encoding="utf-8") as f2:
        text2 = f2.read()

    results1 = benchmark_for_text(text1, "Стаття 1")
    results2 = benchmark_for_text(text2, "Стаття 2")

    print("\n=== Загальний підсумок по двох статтях ===")

    all_results = {}

    for name, t1, t2 in results1 + results2:
        if name not in all_results:
            all_results[name] = []
        all_results[name].append((t1, t2))

    avg_times = {}

    for name, ts in all_results.items():
        s1 = 0
        s2 = 0
        c = len(ts)
        for a, b in ts:
            s1 += a
            s2 += b
        avg_times[name] = (s1 / c, s2 / c)

    for name, (a1, a2) in avg_times.items():
        print(name.ljust(11), "| середній існуючий:", f"{a1:.6f}", "c | вигаданий:", f"{a2:.6f}", "c")

    best_exist_name = None
    best_exist_time = None
    best_missing_name = None
    best_missing_time = None

    for name, (a1, a2) in avg_times.items():
        if best_exist_time is None or a1 < best_exist_time:
            best_exist_time = a1
            best_exist_name = name
        if best_missing_time is None or a2 < best_missing_time:
            best_missing_time = a2
            best_missing_name = name

    print("\nНайшвидший для існуючого підрядка В цілому:", best_exist_name)
    print("Найшвидший для вигадого підрядка В цілому:", best_missing_name)


if __name__ == "__main__":
    main()




