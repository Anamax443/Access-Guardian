> **Archiv · Historické podklady**. Jedinou platnou specifikací je [Access Guardian v0.6](../Access-Guardian-v0.6.md).

# Oponentury a rozhodnutí · 30. 12. 2026

Pět přiložených posudků je zachováno v původním znění se sjednocenými názvy souborů. Připomínky vložené přímo do diskuse jsou shrnuty níže a ve vypořádání. Hodnocení se vztahují k různým kritériím a nelze je zaměňovat za výsledky zkoušek.

| Verze | Samostatné posudky | Výstup |
|---|---|---|
| [v0.2](../Access-Guardian-v0.2.md) | [01](v0.2-01.md) · [02](v0.2-02.md) · [03](v0.2-03.md) | [Vypořádání](Access-Guardian-v0.2-vyporadani-oponentur.md) |
| [v0.3](../Access-Guardian-v0.3.md) | [01](v0.3-01.md) · [02](v0.3-02.md) | [Protokol pilotu A](../../pilot/Access-Guardian-A-pilot-T01-T15.md) |

## Vypořádání v0.3 a otevřené otázky

**Prověřeno na modelu.** Jeden souborový server, jedno sdílení a pět testovacích identit. V T15 se odebírá jediná položka E1 ze seznamu oprávnění sdílení. T01 kontroluje i chybějící zdroj. Matice A04 v protokolu odkazuje na metodiku B9 na straně 15 standardu v1.0. Pravidla zatím nemají důkazy z reálného prostředí.

**Před dalším pilotem A.** Ověřit schopnosti existujících nástrojů, dostupná oprávnění, přesnost exportů a cenu vlastního zpracování. Porovnat předpoklady s přístupem přes SMB. Oddělit rozsah čtecího auditu a průběžného monitoringu v posouzení účelu, přístupů, retence a dopadů na pracovníky. Odhad deseti člověkodnů ověřit na vymezeném rozsahu. Navržený preventivní test T22 zatím není součástí 21 testů specifikace.

**Před případnou realizací B.** Vyžadovat doloženou mezeru. Zobrazovat, vůči kterému selhání je zdroj nezávislý. WEF a agent sdílejí hostitele, příjem a vyhodnocení na SRV01 sdílejí riziko výpadku. Prověřit přímý vnější zdroj a oddělené ukládání kontrolních bodů. Definovat životní cyklus podpisových klíčů, časové ověření, předávání důkazů a obnovu. Stanovit měřitelné RPO a RTO. Minimalizovat původní těla zpráv a pro nezbytné kopie navrhnout izolované šifrované uložení s omezenou retencí a zákazem vykonání. Dodat verzovaná schémata, přechody stavů a zkoušky pádů mezi příjmem a zápisem do SQL. Rozšířit model hrozeb o správce, aktualizace, identity služeb, PKI a změny konfigurace sběru.

**Experiment C.** Porovnat existující evidenci procesů a cílů s přínosem ETW. Předem zvolit rozsah, referenční štítky, pravidla nezávislého vyhodnocení, minimální přínos a intervaly nejistoty. Ověřit nepravidelnou automatizaci, běžnou synchronizaci, výkon, potřebná práva, integritu binárek, změnu relace a ztráty událostí. Úspěšná kontrolní událost nedokazuje úplnost ostatních záznamů. Z aktivity šifrovaného spojení samotné nelze potvrdit AI agenta.

**Redakční opravy pro příští revizi.** Rozlišit stav pokrytí a výsledek pravidla, zpřesnit popis karantény pro PC02, sjednotit odkaz T19 na místní výkonové cíle a rozlišit retenci bezpečnostních logů P-16 od experimentální telemetrie. Další verzi připravit podle měření.
