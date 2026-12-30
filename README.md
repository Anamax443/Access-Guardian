# Access Guardian

Audit přístupových oprávnění a bezpečnostních konfigurací, dohled nad přístupy a vyhodnocování rizikového chování uživatelů i automatizací.

## Jediná platná specifikace

**[Access Guardian v0.5](docs/Access-Guardian-v0.5.md)** · 31. 12. 2026

Jediný dokument pro aktuální požadavky, laboratorní postupy, schémata, modely a přejímky. V0.5 nahrazuje všechny předchozí specifikace Access Guardian včetně pracovního vydání v0.4. Prvním krokem je izolovaná laboratoř A. Použití skutečných údajů ani produkční nasazení není schváleno.

## Archiv pilotu a oponentur

- [Archivní specifikace v0.3](docs/Access-Guardian-v0.3.md)
- [Pilot A – protokol T01 a T15](pilot/Access-Guardian-A-pilot-T01-T15.md)
- [Spuštění modelu a interpretace výsledků](pilot/README.md)
- [Oponentury, jejich vypořádání a otevřená rozhodnutí](docs/reviews/README.md)

## Historie návrhu · archiv

[Access Guardian v0.2 – návrh pro pilot](docs/Access-Guardian-v0.2.md) popisuje audit závislostí účtů, pravidla pro příjem a karanténu dat, kontrolu důvěryhodnosti a sledování síťové aktivity procesů bez dešifrování. Obsahuje 14 přejímacích testů.

Schémata pro stejnou sestavu zařízení ukazují [běžný provoz](docs/media/Access-Guardian-schema.png) a [kompromitaci PC02](docs/media/Access-Guardian-PC02.png).

## Filozofický základ

[Filozofie projektu a záznam výchozí konverzace](docs/FILOZOFIE_A_VYCHOZI_KONVERZACE.md)

Dokument zachycuje motivaci, požadavky, jejich vývoj, rozsah první fáze, otevřené otázky a odkazy na podklady. Jde o uspořádaný záznam konverzace, nikoliv doslovný přepis.

## Autentizace a správa identit

- [Vzorový standard a implementační příručka v1.0 (PDF)](docs/Autentizace_a_sprava_identit_vzorovy_standard_v1.0_.pdf) – aktuální podklad pro návrh auditních kontrol. Bod P-05 na straně 4 popisuje evidenci prostředků správců T3 a testování záložního prostředku.
- [Firemní autentizace a správa identit v0.4 (PDF)](docs/Firemni_autentizace_a_sprava_identit_v0.4_.pdf) – starší návrh pro porovnání vývoje pravidel.

## Určující zásady

- První výstup je hluboký audit současného stavu s důkazy a prioritami nápravy. Nevyžaduje tříměsíční čekání.
- Maximálně využít existující nástroje, standardní rozhraní a procesy. Vlastní kód pouze pro ověřené mezery.
- Chránit firmu i při neuváženém použití AI zaměstnanci; omezení musí vynucovat prostředí.
- Zkoumat přímá i nepřímá oprávnění a cesty mezi stanicemi, identitami, daty, produkcí a zálohami.
- Oddělit audit konfigurace, provozní telemetrii a případné strojové učení.
- Neověřené oblasti uvádět jako neověřené. Žádný nástroj ani databáze zatím nejsou schválenou architekturou.

## Stav

Byly ověřeny syntetické modely A-SYN-01, A-SYN-02 a B-SYN-01 i strukturální část T25. Aktuální spustitelné ukázky jsou v přílohách I–III specifikace v0.5. Model rozpoznal čtyři vložené rizikové vazby a jednu ztrátu čtení po odebrání položky Everyone. T01 a T15 zůstávají otevřené do ověření exportů a skutečného přístupu ve Windows. Produkční auditní systém zatím není nasazen v rámci tohoto pilotu.

## Data

Repozitář je veřejný. Nezveřejňovat zde interní inventáře, skutečné auditní reporty a logy, přihlašovací údaje ani produkční data.
