> **Archiv · Historické podklady**. Jedinou platnou specifikací je [Access Guardian v0.5](../docs/Access-Guardian-v0.5.md).

# Pilot A · A-SYN-01

[Protokol s výsledky, šablonou reportu a maticí A04](Access-Guardian-A-pilot-T01-T15.md) vychází ze [specifikace v0.3](../docs/Access-Guardian-v0.3.md). Používá jen syntetické identity. Test je samostatný a pracuje v paměti bez připojení k síti.

## Opakování výpočtu

Z kořene repozitáře spustit Python 3 bez optimalizace. Referenční běh využil Python 3.12.16. Přepínač -O nebo proměnná PYTHONOPTIMIZE by vypnuly kontroly assert.

```sh
python3 -I pilot/test_t01_t15.py
```

[Zdroj testu](test_t01_t15.py) je shodný s přílohou protokolu. [Referenční výstup](A-SYN-01.txt) zachycuje opakovaný běh. Test končí kódem 0 při shodě s očekáváním.

| Test | Výsledek modelu | Omezení |
|---|---|---|
| T01 | S01–S03 a ERP bez dalšího správce. Archiv má U2. Chybí PC03. | Tři vazby jsou ve výpisu jako ID, čtvrtá je prázdný seznam správců ERP. Funkčnost náhradního přístupu nebyla ověřena. |
| T15 | U2 ztrácí čtení, U5 zůstává neurčeno. Z 15 porovnání je 11 beze změny, 1 ztráta a 3 neurčená. | R znamená čtení, W zápis a D změnu DACL. Dvě varianty pro U5 dávají celkem šest neznámých stavů. |

Přejímka vyžaduje kontrolované exporty a nativní pokusy na kopii ve Windows. Z výsledku modelu nelze rozhodnout o skutečné deaktivaci účtu nebo změně oprávnění. Do tohoto veřejného adresáře neukládat skutečné exporty.
