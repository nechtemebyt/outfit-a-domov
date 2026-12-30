# Outfit a domov

Prohlížečová 3D hra o oblékání a zařizování domova. Funguje na počítači i na mobilu, v češtině a bez instalace.

![Hra](koncepty/hra.jpg)

## Jak se hraje

1. **Zakázka.** Vybereš si jednu ze tří zákaznic a její téma, třeba „První den na vysoké“.
2. **Šatník.** Oblékneš ji podle zadaných stylů. Kousky si můžeš vyzkoušet a za mince koupit.
3. **Přehlídka.** Outfit se porovná se dvěma soupeřkami řízenými počítačem. Hodnotí se téma, barvy, doplňky a originalita.
4. **Odměna.** Mince na oblečení, hvězdy na domov a nově odemčené kousky.
5. **Domov.** Za hvězdy zařizuješ obývák a pak ložnici. U každého místa je na výběr ze 3 až 4 variant a kdykoli je můžeš vyměnit zdarma.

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
| `js/veci.js` | oblečení, témata, zákaznice, nábytek a ceny (tady se nejsnáz přidává obsah) |
| `js/pravidla.js` | bodování a soupeřky |
| `js/hra.js` | obrazovky, ovládání a ukládání |
| `js/postava.js` | kostra, oblékání, pózy a animace |
| `js/svet.js` | scény, světla a kamera |
| `js/modely.js` | načítání modelů a materiály |
| `data/` | hotové 3D modely |
| `zdroj/` | skripty pro Blender, ze kterých modely vznikly, a testy |
| `koncepty/` | původní grafické návrhy |

## Licence použitých částí

Základ postavy pochází z projektu MakeHuman (CC0). Oblečení, vlasy, nábytek a místnosti jsou vlastní. Vykreslování zajišťuje knihovna three.js (MIT).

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
