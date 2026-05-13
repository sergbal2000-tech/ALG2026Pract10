from PIL import Image

otkr = { "День рождения": "DR.jpg", "Новый год": "NOV.jpg"}

print("праздники:")
for hol in otkr.keys():
    print(f"- {hol}")

a = input("Выберите праздник к которому нужна открытка? ")

if a in otkr:
    try:
        img = Image.open(otkr[a])
        img.show()
    except FileNotFoundError:
        print("Файла с открыткой нет")
else:
    print("Праздника нет в списке")