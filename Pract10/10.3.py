from PIL import Image, ImageDraw, ImageFont

otkr = { "День рождения": "DRDR.jpg", "Новый год": "NOV.jpg"}

print("праздники:")
for hol in otkr.keys():
    print(f"- {hol}")

a = input("Выберите праздник к которому нужна открытка? ")
name = input("Введите имя кого хотите поздравить: ")

if a in otkr:
    try:
        img = Image.open(otkr[a])
        draw = ImageDraw.Draw(img)

        try:
            font = ImageFont.truetype("arialbd.ttf", 30)
        except:
            try:
                font = ImageFont.truetype("arial.ttf", 30)
            except:
                font = ImageFont.load_default()

        txt = f"{name}, поздравляю! \n с {a}"

        box = draw.textbbox((0, 0), txt, font=font)
        x = (img.width - (box[2] - box[0])) // 2
        y = 50

        draw.text((x, y), txt, fill="RED", font=font)

        poz = f"poz_dla_{name}_c_{a}.png"
        img.save(poz)
        print(f"Ваша открытка сохранена в {poz}")
        img.show()

    except FileNotFoundError:
        print("Файла с открыткой нет")
else:
    print("Праздника нет в списке")