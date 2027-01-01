# Access Guardian · Předávání pozorování

Tento návrh doplňuje [společný pilot](https://github.com/Anamax443/Guardian-Suite/blob/main/docs/Integrace.md). Nemění specifikaci [v0.6](Access-Guardian-v0.6.md) ani nadřazené [Rozhodnutí 01](ROZHODNUTI-01-sber-pres-API.md).

## Hranice sběru

Hlídač na zařízení nic neodesílá. Server Access Guardian čte dostupná data přes AGApi pouze ke čtení s mTLS. Ostatní projekty nepřebírají certifikáty zařízení ani přímý přístup k jejich API. Případná karanténa zůstává ruční operací správce sítě.

## Příklad předání

Služba exportu na SRV01 změnila běhovou identitu. Oprávněný odběratel obdrží identifikátor objektu, čas, pseudonym identity, rozsah měření, ID zdrojové události a odkaz na důkaz. Hodnoty z prostředí procesu, tajemství ani plné příkazové řádky se nepředávají.

- [Dependency Guardian](https://github.com/Anamax443/Dependency-Guardian) eviduje vazbu „běží pod účtem“. Vlastnictví služby potřebuje vlastní podklad.
- [Incident Guardian](https://github.com/Anamax443/Incident-Guardian) může změnu přiřadit k případu podle času, zdroje a zákazníka. Výpadek sběru označí jako mezeru.
- Při nedostupnosti odběratele pokračuje místní evidence podle vlastních pravidel retence.

**Ověření.** Na modelových datech odlišit změnu správce bez změny identity služby od skutečného přepnutí účtu. Při duplicitním zpracování zůstane jediná událost. Příjemce bez oprávnění nesmí získat ani existenci konkrétní vazby.

## Samostatný provoz · rozhodnutí 54 D

Zůstává v platnosti Rozhodnutí 01. Zachovat čtení přes místní API i vyhodnocení bez dalších modulů. Společný formát nesmí změnit oprávnění ani zavést povinné odesílání ze stanice.

Při přejímce ověřit spuštění bez ostatních produktů a opakované připojení bez dvojího zpracování. [Společné jádro](https://github.com/Anamax443/Guardian-Suite/blob/main/docs/Spolecne-jadro.md) vymezuje návrh sdílených pravidel a rozhraní.
