# Outfit a domov

Prohlížečová 3D hra o oblékání a zařizování domova. Funguje na počítači i na mobilu, v češtině a bez instalace.

![Hra](koncepty/hra.jpg)

**[Hrát v prohlížeči](https://nechtemebyt.github.io/outfit-a-domov/)**

## Jak se hraje

1. **Zakázka.** Vybereš příležitost: maturitní ples, večírek, piknik, pyžamová párty… Celkem jich je 14 a postupně se otevírají.
2. **Šatník.** Každá příležitost má vlastní kolekci o více než 400 kouscích, dohromady přes 6 000 z 345 střihů. Hledá se psaním (i bez háčků), podle barvy, vzoru, druhu a stylu. Zákaznice má tři přání a ťuknutím na přání šatník ukáže vhodné kousky.
3. **Přehlídka.** Každá příležitost má svoje místo: plesový sál, klub, zasněžené náměstí, pláž. Publikum roste s počtem fanoušků.
4. **Odměna.** Mince, noví fanoušci a dárek: vybereš si jeden ze tří balíčků do kolekce.
5. **Studio.** Začínáš v garáži a přes krámek, butik a ateliér se dostaneš až k módnímu domu.
6. **Domov.** Za mince zařizuješ obývák a ložnici.

Postup se ukládá sám v prohlížeči.

## Spuštění u sebe

Hra potřebuje webový server, otevření souboru dvojklikem nestačí:

```
python3 -m http.server 8000
```

Pak otevři `http://localhost:8000`.

## Kde co je

| Soubor | Obsah |
|---|---|
| `js/kolekce.js` | které střihy, barvy a vzory patří ke které příležitosti a kolik jich je (tady se nejsnáz přidává oblečení) |
| `js/satnik.js` | ručně vybrané kousky na začátku každé kolekce |
| `js/strihy.js` | seznam všech střihů, jejich názvy a druhy |
| `js/hledani.js` | hledání a filtry |
| `js/veci.js` | příležitosti, úrovně studia, zákaznice a barvy |
| `js/pokoje.js` | nábytek a pokoje |
| `js/pravidla.js` | přání, bodování, soupeřky, dárky a cíle |
| `js/hra.js` | obrazovky, ovládání a ukládání |
| `js/postava.js` | kostra, oblékání, pózy a animace |
| `js/svet.js` | scény, publikum a kamera |
| `js/prostredi.js` | barvy, světla a počasí jednotlivých míst |
| `js/efekty.js` | kontaktní stíny, záře a rozostření |
| `js/modely.js` | načítání modelů a materiály |
| `data/` | hotové 3D modely, každý střih oblečení zvlášť v `data/obleceni/` |
| `zdroj/` | skripty pro Blender, ze kterých modely vznikly, a testy |
| `koncepty/` | původní grafické návrhy |

## Licence použitých částí

Základ postavy pochází z projektu MakeHuman (CC0). Oblečení, vlasy, nábytek, místa a publikum jsou vlastní. Vykreslování zajišťuje knihovna three.js (MIT).

## Grafické návrhy

Nejlíp dopadl styl 2, Domeček pro panenky (8,5/10, výhrada byla k obličejům). Obličeje jsou přepracované ve čtyřech variantách a obývák přebírá pohled ze stylu 3.

![Domeček s novými obličeji](koncepty/domecek-nove-obliceje.jpg)

### Všech šest původních stylů

Každý styl má tři obrazovky: šatník, výsledky a domov.

#### 1. Sousedství
![Šatník](koncepty/1-sousedstvi-satnik.webp)
![Výsledky](koncepty/1-sousedstvi-vysledky.webp)
![Domov](koncepty/1-sousedstvi-domov.webp)

#### 2. Domeček pro panenky
![Šatník](koncepty/2-domecek-satnik.webp)
![Výsledky](koncepty/2-domecek-vysledky.webp)
![Domov](koncepty/2-domecek-domov.webp)

#### 3. Katalog
![Šatník](koncepty/3-katalog-satnik.webp)
![Výsledky](koncepty/3-katalog-vysledky.webp)
![Domov](koncepty/3-katalog-domov.webp)

#### 4. Komiks
![Šatník](koncepty/4-komiks-satnik.webp)
![Výsledky](koncepty/4-komiks-vysledky.webp)
![Domov](koncepty/4-komiks-domov.webp)

#### 5. Premiéra
![Šatník](koncepty/5-premiera-satnik.webp)
![Výsledky](koncepty/5-premiera-vysledky.webp)
![Domov](koncepty/5-premiera-domov.webp)

#### 6. Plastelína
![Šatník](koncepty/6-plastelina-satnik.webp)
![Výsledky](koncepty/6-plastelina-vysledky.webp)
![Domov](koncepty/6-plastelina-domov.webp)

### Jak návrhy vznikly

Scény jsou skutečné 3D modely vyrenderované v Blenderu (skripty jsou ve složce `zdroj`). Jsou to návrhy, ne záběry z hry.
