# 1-TELEFON RAQAM FORMATLASH (🇺🇿 +998)
import re

def format_phone(raqam):
    digits = re.sub(r"\D", "", raqam)

    if digits.startswith("998"):
        digits = digits[3:]
    if len(digits) != 9:
        return "Noto‘g‘ri raqam ❌"

    return f"+998 {digits[:2]} {digits[2:5]} {digits[5:7]} {digits[7:]}"


raqam = input("Telefon raqam kiriting: ")
print(format_phone(raqam))

# 2-EMAIL VALIDATORI
import re

def email_valid(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None

email = input("Email kiriting: ")

if email_valid(email):
    print("Email to‘g‘ri ✅")
else:

# 3-VALYUTA KONVERTORI 💱
  kurslar = {
    "USD": 12500,
    "EUR": 13500,
    "RUB": 140,
    "UZS": 1
}

miqdor = float(input("Miqdorni kiriting: "))
from_val = input("Qaysi valyutadan: ").upper()
to_val = input("Qaysi valyutaga: ").upper()

if from_val in kurslar and to_val in kurslar:
    uzs = miqdor * kurslar[from_val]
    natija = uzs / kurslar[to_val]
    print(f"Natija: {natija:.2f} {to_val}")
else:
    print("Valyuta topilmadi ❌")

# 4-TO‘LOV TIZIMI SIMULYATORI 💳
  class BankHisob:
    def __init__(self):
        self.balans = 0
        self.tarix = []

    def kiritish(self, summa):
        self.balans += summa
        self.tarix.append(f"+ {summa}")

    def chiqarish(self, summa):
        if summa <= self.balans:
            self.balans -= summa
            self.tarix.append(f"- {summa}")
        else:
            print("Yetarli mablag‘ yo‘q ❌")

    def korsat(self):
        print("Balans:", self.balans)

    def tarix_korish(self):
        print("Operatsiyalar:")
        for t in self.tarix:
            print(t)

# Ishlatish
hisob = BankHisob()
hisob.kiritish(500000)
hisob.chiqarish(200000)
hisob.korsat()
hisob.tarix_korish()

# 5-KITOB KUTUBXONASI 📚
class Kutubxona:
    def __init__(self):
        self.kitoblar = {}

    def qoshish(self, nom):
        self.kitoblar[nom] = "mavjud"

    def qidirish(self, nom):
        return self.kitoblar.get(nom, "Topilmadi")

    def ijaraga_berish(self, nom):
        if self.kitoblar.get(nom) == "mavjud":
            self.kitoblar[nom] = "ijarada"
        else:
            print("Kitob mavjud emas ❌")

    def qaytarish(self, nom):
        if nom in self.kitoblar:
            self.kitoblar[nom] = "mavjud"

# Ishlatish
k = Kutubxona()
k.qoshish("Python Asoslari")
print(k.qidirish("Python Asoslari"))
k.ijaraga_berish("Python Asoslari")
print(k.qidirish("Python Asoslari"))
k.qaytarish("Python Asoslari")

    print("Email noto‘g‘ri ❌")
