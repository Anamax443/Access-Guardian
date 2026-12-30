# Access Guardian v0.2 – vypořádání oponentur a návrh rozsahu v0.3

**30. 12. 2026 · Podklad pro rozhodnutí o pilotu**

**Doporučení.** Připravit samostatně použitelný audit přístupů a závislostí. Ověřit ho na jednom modelovém odchodu pracovníka a jedné příliš široce přístupné složce. Souběžně lze v laboratoři změřit, zda časování síťových událostí přidá něco k existujícím záznamům. Vývoj a distribuci vlastního agenta na 200 PC zatím neschvalovat.

## 1. Kde se posudky shodují a co bylo ověřeno

Podklady tvoří tři přiložené soubory a tři texty ve zprávě. Nepředpokládám šest nezávislých měření. Dva soubory dávají 7,5/10 za návrh, třetí 5/10 (váženě 5,1) za použitelnost pro vývoj. Rozdíl vysvětlují kritéria. Průměr by zakryl skutečnost, že první audit je sice prioritou, ale popis jeho provedení je příliš stručný.

| Připomínka | Vypořádání |
|---|---|
| Chybí konec § 12 a celý § 13 | V obou ověřených kopiích je 13 oddílů i T01–T14. Samostatný MD má 1 441 510 B včetně vložených PNG. Příčinu zkrácení u recenzenta nelze určit. V GitHubu už jsou obrázky oddělené. Pro příští oponenturu doporučuji lehký MD s odkazy a kontrolním řádkem na konci. |
| Nejsou popsány zdroje pro analýzu HTTPS | § 8 popisuje ETW, externí toky i omezení. Akademický posudek vychází jen z části textu. Přijímám požadavek změřit rozlišovací schopnost. |
| Vlastní sběrač odporuje původnímu zadání | § 1 správně staví existující nástroje na první místo. Podrobný návrh vlastní platformy ale předbíhá důkaz její potřeby. Rozhodnutí o implementaci odložit do vyhodnocení mezer. |
| Životní cyklus prostředků A+ a ověření RDCMan vyžadují doplnění | § 2 je rozebírá. Pro audit chybí především mapování pravidel na dosažitelné důkazy. Postupy správy ponechat ve standardu. |
| Bez TPM nelze pokračovat | Nepřijímat jako plošnou podmínku. Atestace měřeného startu pomáhá hodnotit start systému. Sama nepotvrdí úplnost výpisu procesů o několik hodin později. |
| Před každou zkouškou je automaticky povinná DPIA | Rozlišit syntetickou laboratoř a zpracování údajů lidí. Před reálným sběrem doložit posouzení rizik a rozhodnutí o DPIA. Při pravděpodobném vysokém riziku ji provést před zpracováním. |

## 2. Rozdělení práce pro v0.3

| Proud | První výsledek | Kdy pokračovat |
|---|---|---|
| A · Audit identit | Report dopadu změny účtu a skupin s cestami oprávnění, pokrytím a vlastníkem nápravy | Všechny vložené kritické vazby v testovací sadě nalezeny, chybějící zdroj viditelný, žádná změna účtů |
| B · Kvalita důkazů | Původ, čas, rozsah, mezery a rozpory u každého závěru. Vlastní API jen při prokázané potřebě | Žádná tichá ztráta v testovaném rozsahu, žádná změna inventury cizí stanice |
| C · Experiment s automatizací | Srovnání pravidelnosti s existujícími zdroji na označených scénářích | Prokazatelný přínos na oddělené testovací sadě při přijatelné práci analytiků |

A musí fungovat i bez C. Pro A stačí minimální B v podobě evidence původu a kvality exportů. Každý nový komponent musí mít záznam „požadavek → dostupný nástroj a licence → pokus → chybějící důkaz → náklady a vlastník“. Stav na začátku je neověřeno.

### A. Dvě konkrétní rozhodnutí (K1, K2, K4, V5, Z6)

| Otázka | Kdo a odkud dodá minimum | Kritérium |
|---|---|---|
| Co závisí na účtu? | Správce AD dodá čtecí export identit, SID, skupin a delegací. Správci hostitelů dodají konfiguraci služeb a úloh, DBA vlastníky SQL úloh, role a dostupný audit. Vlastník aplikace doloží plán, použitou identitu a výsledek běhu. | Vložit službu, měsíční úlohu, vlastníka SQL jobu a jediného správce. Zobrazit všechny čtyři vazby i při prázdném krátkém logu. |
| Co se změní odebráním Everyone? | Správce sdílení exportuje oprávnění SMB a NTFS včetně dědičnosti, lokálních skupin a zákazů. Vyhodnotit konkrétní operaci čtení, zápisu a změny práv v kontextu tokenu. | Na kopii prověřit vnoření, výjimku, zákaz a přístup jinou cestou. Výsledek porovnat s kontrolovaným přístupem testovacích identit. |
| Co bylo použito? | Správci DC a zdrojových serverů poskytnou omezené exporty auditů. Kandidáti pro Windows jsou 4624, 5145 a 4663 podle konfigurace. Pro SQL a Business Central ověřit dostupnost a význam aplikačního auditu. | Přihlášení samo nedokládá přečtení souboru. Každý závěr musí uvést doloženou operaci, čas a mezery. |
| Jaké kontroly standardu pokrýváme? | P-03 inventura skutečného použití NTLM, P-05 evidence dvou prostředků A+ správce T3, jejich oddělení a posledního funkčního testu | Rozšířit na P-01 až P-20. Každé pravidlo musí mít vlastníka, zdroj, test a stav pokryto / částečně / neověřeno. |

Neudělovat univerzální správu. U chybějících práv vyžádat omezený export vlastníka zdroje. Porovnat nativní nástroje, MAAT, File-Server-Audit, NTFSSecurity, ESET PROTECT, WEF, Defender for Identity, Wazuh a Sentinel podle konkrétní potřeby a dostupnosti. Žádnému předem nepřiznat pokrytí.

**Vzor závěru pro správce.** PC02 má službu Export faktur nakonfigurovanou na účet Novak. Poslední běh není doložen. PC03 nevrátilo inventuru. Vazba na PC02 je doložená konfigurací, dopad na PC03 zůstává neznámý. Vlastník exportu ověří přechod na účelovou identitu, restart a skutečné doručení exportu. Odebrání osobního přístupu postupuje podle procesu odchodu, bez automatického prodlužování účtu. Změnu schvaluje osoba odlišná od analytika.

**Prevence.** Pro každou rizikovou cestu navrhnout omezení v prostředí. Například nahradit širokou skupinu rolemi, oddělit beta a produkci, omezit právo upravovat skripty, zkontrolovat souhlasy aplikací v Entra a prověřit App Control či AppLocker nejprve v režimu auditu. Změny má vykonávat oprávněný správce mimo sběrný systém.

### B. Co přesně důkaz potvrzuje (B1–B4, Z1–Z3, Z8, V2–V4)

Nepoužívat jednu stupnici E0–E3 jako žebříček jistoty. U každého výroku ukládat původ pozorování, místo uložení, správní kontrolu, použitou identitu, čas vzniku a příjmu, nejistotu času, pokrytí, ztráty a vazbu na původní záznam. Nezávislost určovat vůči konkrétní možné kompromitaci.

| Výrok | Dostupný důkaz | Co zůstává otevřené |
|---|---|---|
| PC02 se autentizovalo | Účet stroje ověřený Kerberem | Která služba účet použila a zda mluví pravdu |
| Agent i WEF ukazují stejný proces | Dva mechanismy ze stejného OS | Úplnost při kompromitaci PC02 |
| Brána zaznamenala tok ve stejném čase | Externí pozorování s časovou vazbou adresy | Konkrétní proces, počet požadavků, přítomnost AI a oprávněnost |
| WEC má kopii záznamu | Již doručená kopie přežije smazání na PC02 | Události potlačené před odesláním a kompromitace SRV01 |

**SRV01.** Bez dalšího serveru využít existující odděleně spravovaný cíl pro záznamy, pokud existuje. Přímý export ze zdroje může pomoci odhalit vynechání na SRV01. Pouhá kopie vytvořená SRV01 chrání především již odevzdanou historii. Při absenci oddělené cesty přiznat společný bod selhání. Oddělit identity příjmu, WEC, vyhodnocení a zápisu. Nálezy předávat zapisovači bez oprávnění měnit původní záznamy. Dashboard nesmí při výpadku zobrazovat starý stav jako aktuální.

**Příjem, pokud bude potřebný.** Ověřit Kerberos bez NTLM, SPN, certifikát a vazbu na kanál. Zamítnout neověřenou relaci. Oddělit instalaci, reinstalaci se stejným názvem, změnu domény, obnovu a vyřazení. Nová identita nepřebírá historii bez schválené vazby. Podepsané aktualizace, oprávnění k WEC a katalog testů spravovat mimo příjem. Při výpadku důvěry v AD/PKI zastavit slučování identit.

1. V jedné transakci trvalého příjmu uložit ověřený zdroj, reportId, původní přijaté bajty po validaci, jejich otisk, čas a stav. Pro opakování požadovat identické tělo. Odpověď 202 až po potvrzeném zápisu. Stejný klíč s jiným obsahem znamená konflikt 409 a zachování originálu.
2. Stav čeká → zpracovává se → potvrzeno v SQL. Po vypršení rezervace lze zprávu znovu převzít. Zápis výsledku a unikátní klíč musí být v téže SQL transakci. Opakování po pádu nesmí vytvořit druhý výsledek. Po vyčerpání pokusů oddělit chybnou položku a upozornit obsluhu.
3. Pořadí vyhodnocovat v rámci ověřené registrace, bootId a typu. Pozdní zprávy, skoky sekvence, návrat čítače a nejistý čas nesmějí nahradit novější stav. Doba uchování deduplikace musí přesáhnout podporované offline okno. Před nasazením určit obě doby, rozsah čítače, limity fronty a toleranci času.
4. Uzavírat dávky podepsaným manifestem s rozsahem, počtem, otisky, předchozím bodem, časem a verzí formátu. Oddělený správce drží kontrolní body a eviduje předání, exporty, obnovu, pozastavení výmazu i výmaz dle retence. Interval odvodit z přijatelné ztráty a ověřit obnovou. Při pochybnosti o SRV01 izolovat příjem, uchovat důkazy, obnovit čistý obraz, obnovit identity a porovnat s vnějšími záznamy.

### C. Co testovat na PC02 (K3, V1, V7, Z4–Z5)

**Oprava cíle.** Hledat strojově pravidelnou komunikaci a měřit, zda pomáhá prověřit neevidovanou automatizaci. Vést zvlášť skutečný druh činnosti a stav schválení. Dvě technicky shodná spuštění mohou mít odlišné schválení. Registr naplnit s vlastníky aplikací před měřením. Stav „nenalezeno“ vyžaduje ověření.

**Oprava networkWindow.** Ukládat UTC začátek včetně a konec bez krajního bodu, verzi algoritmu, instanci procesu, místní i vzdálený bod, odkaz na metadata procesu, počet ztrát a způsob seskupení. Pro intervaly ukládat počet n, průměr a M2 (součet čtverců odchylek od průměru). Pro celý pozorovaný soubor je CV = √(M2/n) / průměr. Při nedostatku dat či nulovém průměru výsledek chybí. Interval přisoudit oknu podle druhé události a zachovat stav přes hranici. Mediány nesčítat. Při změně definice dávky výsledky neslučovat.

Kontrolní příklad v ms. Intervaly 400, 400, 700 mají medián 400, průměr 500, M2 = 60 000 a CV přibližně 0,283. Automatický test musí dostat stejný výsledek i po sloučení částečných statistik. Pro hranice dávek 50, 100 a 250 ms počítat paralelní souhrny už při měření. Předem rozlišit pravidlo nad událostmi a nad začátky dávek.

**Experiment před vývojem agenta.** Použít označené laboratorní běhy běžné práce, synchronizace, aktualizací, plánovaných úloh, IDE a několika známých automatizací. Zahrnout nepravidelný a dávkový provoz, dlouhé HTTP/2 a QUIC. Referencí je nezávislý záznam scénáře a testovacího API. Ověřit konflikt relací ETW, potřebná práva, opakované PID, proxy a režii. Cizí relaci neukončovat. Při ztrátě dat označit pokrytí jako omezené.

Rozdělit celé běhy a zařízení mezi kalibraci a vyhodnocení. Porovnat výchozí pravidla bez ETW s variantou s ETW. Jednotkou je označený běh, opakovaná upozornění na stejný případ sloučit. Zveřejnit počty TP, FP, TN, FN, nedostatek podkladů, přesnost pozitivních nálezů, záchyt, intervaly nejistoty, poplachy na PC a den a čas analytika. Nevyhodnotitelné pozitivní běhy uvést i v celkovém počtu očekávaných záchytů.

**Příklad rozhodovacího limitu, nikoli výsledek.** Při rozpočtu 30 minut denně a deseti minutách na případ zbývají tři podněty denně pro 200 PC, tedy 0,015 podnětu na PC a den. To zahrnuje i oprávněná upozornění. Před testem schválit minimální přírůstek záchytu a rozpočet. Tři stanice stačí pro technickou zkoušku. Samy nedoloží nízkou četnost planých poplachů ve firmě. Bez přínosu nad výchozí kontrolu při stejné zátěži obsluhy vlastní sběrač nerozšiřovat.

## 3. Provozní rozhodnutí a nové testy

- **Soukromí před reálným pilotem.** Správce zpracování s právníkem a případným pověřencem vymezí účel, právní základ, nezbytnost, dopad § 316 zákoníku práce, informační povinnosti, přístupová práva, pseudonymizaci, retenční dobu pro každý účel a rozhodnutí o DPIA. Pokud sledování spadá pod § 316 odst. 2, posoudit závažný důvod ve zvláštní povaze činnosti a přímé informování podle odst. 3. Vyloučit hodnocení produktivity. Do té doby používat syntetické scénáře bez údajů pracovníků.
- **Provoz a náklady.** IT určí vlastníka každého zdroje, analytika a zástup. Výpadek sběru hlásit přes existující dohled mimo SRV01, bezpečnostní nesoulad do fronty incidentů se lhůtou a eskalací. Před rozšířením vyčíslit licence, úložiště, čas nasazení, údržby a kontroly nálezů. Model 200 × 20 × 1 440 × 30 znamená 172,8 milionu řádků a 43,2 GB při 250 B na řádek. Není to horní mez. Změřit SQL indexy, log, zálohy, fronty, WEF, obnovu a špičky.
- **Dokumentace.** Ponechat T01–T14. Propojit každý požadavek s vlastníkem, důkazem, testem a stavem. Ve schématu PC02 oddělit karanténu od odmítnutí vadného vstupu. Sjednotit verze, doplnit hranice správy a slovníček. Výsledek aktivních testů vykazovat jako počet úspěchů z konkrétní sady s časem, bez odvozování procenta bezpečnosti.

| Nový test | Podmínka přijetí |
|---|---|
| T15 · Práva a role | Efektivní operace ověřeny na kopii před změnou i po ní. Nedostupný zdroj není označen jako bezpečný. |
| T16 · Životní cyklus | Reinstalace, klon, výpadek KDC/CA, odvolání a nepovolený způsob ověření nevedou k převzetí identity ani oslabení politiky. |
| T17 · Pád a opakování | Pád před i po každém potvrzení, plný disk, změna času a starý report nevytvoří duplicitní výsledek ani nepřepíší novější stav. |
| T18 · Ztráta SRV01 | Externí dohled upozorní zástup. Po obnově lze určit prokázaný časový rozsah a vyznačit mezeru. |
| T19 · ETW | Stejná zátěž s měřením i bez něj, opakované běhy v klidu a špičce. Ověřit cíle v0.2 pro CPU a paměť, výpočet CV a viditelnost ztrát. |
| T20 · Distribuce | Nepovolená aktualizace se nepoužije. Ověřit návrat schválené verze, odinstalaci a zastavení sběru mimo SRV01. |
| T21 · Retence | Výmaz po lhůtě a jeho oprávněné dočasné pozastavení zanechají auditní stopu. Při obnově se znovu uplatní pravidla výmazu. |

**Pořadí.** Nejprve dokončit A a ověřit T01 a T15. Další testy spouštět podle skutečně vybraných komponent. Selhání experimentu C nebrání dodání auditu A. Žádné zde uvedené testy ani provozní cíle nebyly na infrastruktuře změřeny.

## 4. Podklady pro ověření

- [GitHub – specifikace v0.2 v posuzovaném commitu](https://github.com/Anamax443/Access-Guardian/blob/fc2c9b13797b3edbc9c72b474bc7cc3e33cd8e7a/docs/Access-Guardian-v0.2.md) a [výchozí filozofie](https://github.com/Anamax443/Access-Guardian/blob/main/docs/FILOZOFIE_A_VYCHOZI_KONVERZACE.md).
- [Vzorový standard v1.0, zejména P-03 a P-05](https://github.com/Anamax443/Access-Guardian/blob/main/docs/Autentizace_a_sprava_identit_vzorovy_standard_v1.0_.pdf).
- [GDPR, zejména čl. 5, 6, 13 a 35](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32016R0679) a [SÚIP – ochrana osobních práv zaměstnance](https://www.suip.cz/documents/20142/43720/ochrana_os_2024.pdf/3a5a9e22-1efa-d0ae-2e2b-e888b489451e).
- [Microsoft – TPM a měřený start](https://learn.microsoft.com/en-us/windows/security/information-protection/tpm/tpm-fundamentals), [ETW TCP/IP](https://learn.microsoft.com/en-us/windows/win32/etw/tcpip) a [WEF](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection).

**Konec dokumentu · 4 oddíly · 7 návrhů nových testů T15–T21.**
