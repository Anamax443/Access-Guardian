# Access Guardian

**Co kde běží, pod jakým účtem, kam se to připojuje a co to skutečně dělá?**

Access Guardian má správci poskytnout průběžný přehled o procesech, službách, skriptech a AI agentech v síti i v připojených cloudových službách. Propojuje návrh inventury běhů, mapy oprávnění a kontroly operací na cílových systémech. Cílem je odhalit neznámou automatizaci, omezit zneužití oprávnění a ověřit, že ochrana funguje.

## Jediná platná specifikace

**[Access Guardian v0.6 – přehled provozu sítě a ochrana před zneužitím AI agentů](docs/Access-Guardian-v0.6.md)** · 31. 12. 2026

**Platí spolu s ní: [Rozhodnutí 01 – vlastní hlídač a čtení přes API](docs/ROZHODNUTI-01-sber-pres-API.md).** Kde se liší, má přednost.

**[Video: Kdo co dělá v naší síti?](docs/media/Access-Guardian-kdo-co-dela-v-siti.mp4)** (3:45, [titulky](docs/media/Access-Guardian-kdo-co-dela-v-siti.srt)) vysvětluje návrh bez technických znalostí. Používá ukázková data.

Začněte ukázkou pohledu správce, hlavním pilotem v § 1 a scénáři T26–T33 v § 12. Příloha V obsahuje spustitelný model rozhodování. Historické příklady změn účtů a oprávnění slouží jako doplňkové zkoušky.

## Archiv pilotu a oponentur

- [Archivní specifikace v0.5](docs/Access-Guardian-v0.5.md)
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

- Hlavní přehled spojuje běh programu, použité identity, cíle, operace a chybějící důkazy.
- Maximálně využít existující nástroje, standardní rozhraní a procesy. Vlastní kód pouze pro ověřené mezery.
- Chránit firmu i při neuváženém použití AI zaměstnanci; omezení musí vynucovat prostředí.
- Zkoumat přímá i nepřímá oprávnění a cesty mezi stanicemi, identitami, daty, produkcí a zálohami.
- Oddělit audit konfigurace, provozní telemetrii a případné strojové učení.
- Neověřené oblasti uvádět jako neověřené. Technologický základ určuje bod 55 D.

## Stav

Návrh a syntetické modely. AG-SYN-06 ověřuje osm předem připravených případů vyhodnocení. Nativní zkoušky, skutečná detekce a vynucení na cílech zůstávají otevřené. Použití údajů pracovníků ani produkční nasazení není schváleno.

## Data

Repozitář je veřejný. Nezveřejňovat zde interní inventáře, skutečné auditní reporty a logy, přihlašovací údaje ani produkční data.

## Vazby na Guardian Suite

[Návrh předávání pozorování](docs/Integrace-Guardian-Suite.md) popisuje oddělení identity procesu od vlastníka služby a návaznost na [Dependency Guardian](https://github.com/Anamax443/Dependency-Guardian). Rozhodnutí 01 zůstává v platnosti.

[Společné jádro Guardian Suite · rozhodnutí 54](https://github.com/Anamax443/Guardian-Suite/blob/main/docs/Spolecne-jadro.md) zachovává plný rozsah funkcí a samostatný provoz projektu. Integrace se zavádějí postupně.

## [Rozhodnutí 55 D · technologický základ](docs/Access-Guardian-v0.6.md#technologie-55)

Pro aplikační kód a služby Windows používáme C# a .NET 10 LTS. PostgreSQL je výchozí databáze pro nové úložiště. Python slouží pro experimenty a testy. Implementace a provozní ověření se evidují zvlášť.
