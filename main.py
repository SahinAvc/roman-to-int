print(
    "S\t0.5 (yarım) (Latince: Semis)\n"
    "I\t1 (bir) (Latince: mono)\n"
    "V\t5 (beş) (Latince: penta)\n"
    "X\t10 (on) (Latince: deka)\n"
    "L\t50 (elli) (Latince: quinquaginta)\n"
    "C\t100 (yüz) (Latince: Centum)\n"
    "D\t500 (beş yüz) (Latince: quingenti)\n"
    "M\t1000 (bin) (Latince: Mille)"
)

roma = input("Roma rakamları ile bir sayı giriniz: ")

def roman_to_int(s: str) -> int:
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    for i in range(len(s)):
        current = values[s[i]]
        if i + 1 < len(s) and current < values[s[i + 1]]:
            total -= current
        else:
            total += current
    return total

sonuc = roman_to_int(roma)
print(f"Girdiğiniz roma rakamının karşılığı: {sonuc}")