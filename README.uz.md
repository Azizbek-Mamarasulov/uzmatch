# UzMatch

[English](README.md) · [Brauzerda sinab koʻring](https://ravshanbek-ds.github.io/uzmatch/) · [PyPI](https://pypi.org/project/uzmatch/) · [Colab](https://colab.research.google.com/github/ravshanbek-ds/uzmatch/blob/main/examples/quickstart.ipynb) · [SQLite misoli](examples/catalog.py)

Python 3.10 yoki yangiroq · MIT · Qoʻshimcha kutubxona talab qilinmaydi

UzMatch lotin va kirill yozuvidagi oʻzbekcha matndan soʻz qidiradi. Masalan, mijoz `qoqon` deb yozsa, katalogdagi `Qo‘qon` va `Қўқон` nomlarini topish mumkin. Natijada katalogdagi asl yozuv saqlanadi.

## Oʻrnatish

```sh
python -m pip install uzmatch
```

[Demo sahifasida](https://ravshanbek-ds.github.io/uzmatch/) hech narsa oʻrnatmasdan qidirib koʻring. Matn va qidiruv soʻzini oʻzgartiring, soʻng “Kodni nusxalash” tugmasi bilan oʻzingizga mos Python kodini oling.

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

## Saytda topilgan soʻzni ajratib koʻrsatish

```python
from uzmatch import highlight_html

print(highlight_html("Қўқон & Qo‘qon", "qoqon", loose=True))
# <mark>Қўқон</mark> &amp; <mark>Qo‘qon</mark>
```

Funksiyaga oddiy matn bering. U maxsus belgilarni HTML uchun kodlaydi va topilgan soʻzlarni `<mark>` ichiga oladi. Natijani faqat sahifa tanasiga joylang. JavaScript, CSS yoki HTML atributlari ichida ishlatmang.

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

Xatoga duch kelsangiz, [misol yuboring](https://github.com/ravshanbek-ds/uzmatch/issues/new?template=matching.md). Matn, soʻrov va kutilgan natijani yozing. Shaxsiy maʼlumotlarni kiritmang.
