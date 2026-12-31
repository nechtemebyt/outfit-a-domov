# Zdroj konceptů

- `human.py`, `lib.py`: postava, oblečení, vlasy, nábytek a materiály (Python a Blender, balíček `bpy`)
- `scenes.py`: scény. Příklad: `python3 scenes.py 1 home 1` vyrenderuje domov ve stylu 1.
- `ui.py`: rozvržení obrazovek hry

Skripty čekají základ postavy z repozitářů `makehumancommunity/makehuman` a `makehumancommunity/mpfb2` (CC0) ve složce `/tmp/assets` a pracovní složku `/home/claude/koncepty`. Cesty si případně uprav nahoře v souborech.

# Modely ve hře

- `sestav.sh`: složí `_head.py` až `_tail.py` do `export_postava.py` a vyveze postavu a oblečení
- `export_mista.py`: místa přehlídek a studia, `export_lide.py`: publikum, `export_dum.py`: nábytek
- `test_v2.py`: průchod celou hrou v prohlížeči (`d` počítač, `m` mobil na výšku, `l` mobil na šířku)
