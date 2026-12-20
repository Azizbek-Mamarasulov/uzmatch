# UzMatch

[English](README.md) · Python 3.10 yoki yangiroq · MIT

UzMatch lotin va kirill yozuvidagi oʻzbekcha matndan soʻz qidiradi. Masalan, mijoz `qoqon` deb yozsa, katalogdagi `Qo‘qon` va `Қўқон` nomlarini topish mumkin. Natijada katalogdagi asl yozuv saqlanadi.

## Oʻrnatish

```sh
python -m pip install git+https://github.com/ravshanbek-ds/uzmatch.git
```

## Bot yoki saytda qidirish

```python
from uzmatch import finditer

matn = "Yoʻnalishlar: Qo‘qon, Қўқон, Qarshi"
for natija in finditer(matn, "qoqon", loose=True):
    print(natija.text)
```

Natija ikki qatorda chiqadi.

```text
Qo‘qon
Қўқон
```

- `natija.start` birinchi belgining oʻrni. Hisob noldan boshlanadi.
- `natija.end` topilgan soʻzdan keyingi oʻrin. `matn[natija.start:natija.end]` asl matndan aynan shu boʻlakni oladi.
- `whole_word=True` bilan `Toshkent` soʻrovi `Toshkentda` soʻzining ichidan natija qaytarmaydi.
- `loose=True` tutuq va harf belgilarini hisobga olmaydi. Masalan, `olma` va `oʻlma` bir xil chiqishi mumkin. Bu rejimni faqat kerak boʻlganda yoqing.

## Jadvaldagi nomlarni guruhlash

```python
from uzmatch import search_key

assert search_key("G‘ijduvon") == search_key("Ғиждувон")
```

Bir nechta yozuv bir xil kalit berishi mumkin. Jadvalda asl nomni ham saqlang. Dastur matnni tarjima qilmaydi. Ayrim oʻzlashma soʻzlar va noodatiy imloda natija farq qilishi mumkin.

## Faylda tekshirish

Loyiha papkasida quyidagi buyruqlarni bajaring.

```sh
python -m uzmatch toshkent examples/places.txt --whole-word
python -m unittest discover -s tests -v
```

Birinchi buyruq har bir natijani alohida JSON qatorida chiqaradi. `line` birinchi qator uchun 1 dan, `start` esa har bir qator ichida 0 dan boshlanadi. Qidiruv kompyuteringizda ishlaydi.
