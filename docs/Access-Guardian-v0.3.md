> **Archiv · Neplatná specifikace**. Jedinou platnou specifikací je [Access Guardian v0.5](Access-Guardian-v0.5.md).

# Access Guardian v0.3 – technická specifikace

**30. 12. 2026 · Návrh pro oponenturu a pilot · Veřejná verze**

První výstup umožní rozhodnout, co je třeba převést na jinou identitu při odchodu pracovníka a které skupiny mohou nahradit příliš široká oprávnění. Přínos měření síťových událostí pro vyhledávání neevidované automatizace ověří samostatný experiment.

**Jak dokument číst.** „Musí“ stanoví požadavek na návrh. Technologie, intervaly, limity, příklady záznamů a prahy jsou návrhy pilotu. Žádné zde uvedené měření nepochází z produkce. Dokument neprohlašuje funkční implementaci, schválení nákupu ani soulad s předpisy.

### Rozhodnutí o rozsahu

| Proud | První výsledek | Kdy pokračovat |
|---|---|---|
| A · Audit identit | Report dopadu změny účtu a skupin s cestami oprávnění, pokrytím a vlastníkem nápravy | Všechny vložené kritické vazby v testovací sadě nalezeny, chybějící zdroj viditelný, žádná změna účtů |
| B · Kvalita důkazů | Původ, čas, rozsah, mezery a rozpory u každého závěru. Vlastní API jen při prokázané potřebě | Žádná tichá ztráta v testovaném rozsahu, žádná změna inventury cizí stanice |
| C · Experiment s automatizací | Srovnání pravidelnosti s existujícími zdroji na označených scénářích | Prokazatelný přínos na oddělené testovací sadě při přijatelné práci analytiků |

A musí fungovat i bez C. Pro A stačí minimální B v podobě evidence původu a kvality exportů. Každý nový komponent musí mít záznam „požadavek → dostupný nástroj a licence → pokus → chybějící důkaz → náklady a vlastník“. Stav na začátku je neověřeno.

**Slovníček.** Snímek zachycuje vymezený stav k času. Hlášení je přenášená zpráva. Pozorování popisuje jev v konkrétním zdroji. Důkaz spojuje pozorování s přesným tvrzením. Nesoulad vyžaduje posouzení analytikem. Incident je případ předaný k bezpečnostnímu řešení. T3 je privilegovaná správa podle standardu v1.0, A+ označuje jeho nejvyšší třídu ověřovacích prostředků. T01–T21 jsou testy tohoto projektu.

### Podmínka před použitím skutečných dat

**Soukromí před reálným pilotem.** Správce zpracování s právníkem a případným pověřencem vymezí účel, právní základ, nezbytnost, dopad § 316 zákoníku práce, informační povinnosti, přístupová práva, pseudonymizaci, retenční dobu pro každý účel a rozhodnutí o DPIA. Pokud sledování spadá pod § 316 odst. 2, posoudit závažný důvod ve zvláštní povaze činnosti a přímé informování podle odst. 3. Vyloučit hodnocení produktivity. Do té doby používat syntetické scénáře bez údajů pracovníků.

### Orientace v dokumentu


| Potřebuji rozhodnout | Kde začít |
|---|---|
| Mohu deaktivovat účet, aniž bych přehlédl závislost? | § 1–2 |
| Co se děje od PC až po zápis do SQL? | § 3–4, první schéma |
| Co když stanice lže nebo přestane auditovat? | § 5–7, druhé schéma |
| Jak poznám možnou automatizaci bez dešifrování? | § 8–9 |
| Co se uchovává, kdo to vidí a co se musí otestovat? | § 10–13 |

Navazuje na [výchozí koncepci](https://github.com/Anamax443/Access-Guardian/blob/fc2c9b13797b3edbc9c72b474bc7cc3e33cd8e7a/docs/FILOZOFIE_A_VYCHOZI_KONVERZACE.md), [vzorový standard v1.0](https://github.com/Anamax443/Access-Guardian/blob/fc2c9b13797b3edbc9c72b474bc7cc3e33cd8e7a/docs/Autentizace_a_sprava_identit_vzorovy_standard_v1.0_.pdf) a [historický návrh v0.4](https://github.com/Anamax443/Access-Guardian/blob/fc2c9b13797b3edbc9c72b474bc7cc3e33cd8e7a/docs/Firemni_autentizace_a_sprava_identit_v0.4_.pdf). Standard definuje pravidla, Access Guardian dodává důkazy a Recovery Management využívá zjištěné vazby pro změny a obnovu.

## 1. První audit a závislosti účtů

Nejprve využít dostupné nástroje AD, Windows, databází, aplikací a správy ochrany stanic. Novou službu nasadit pouze tam, kde přinese chybějící důkaz. První report lze sestavit bez dlouhodobého učení. Uvést pro každý zdroj rozsah, čas, chyby čtení, poslední úspěch a vlastníka nápravy.

| Oblast | Co zachytit |
|---|---|
| Identity | Aktivní i opuštěné účty, SID a objekt v adresáři, role, delegace, vnořené skupiny, servisní identity, lokální správci |
| Přístupy | Kombinace oprávnění SMB a NTFS, dědičnost, výjimky, široké skupiny, aplikační a databázové role, úspěšné i zamítnuté operace |
| Závislosti | Služby, naplánované úlohy, aplikační fondy, skripty, vlastníci úloh SQL, integrace, účty pro automatizace, jediný zbývající správce |
| Nepřímé cesty | Kdo smí měnit spouštěný soubor, konfiguraci, skupinu nebo nasazení. Přechody mezi testem, produkcí, správou identit a zálohami |
| Obnova | Dostupnost druhého správce, nouzových účtů, záloh a důkazu obnovy. Zda stejná identita může poškodit produkci i její zálohu |
| Stanice | Ochrana, aktualizace, služby, úlohy, přístupy nástrojů a rozšíření IDE k datům, možnosti spouštění AI agentů |


### A01–A03 · Sběr bez instalace agenta

| Otázka | Kdo a odkud dodá minimum | Kritérium |
|---|---|---|
| Co závisí na účtu? | Správce AD dodá čtecí export identit, SID, skupin a delegací. Správci hostitelů dodají konfiguraci služeb a úloh, DBA vlastníky SQL úloh, role a dostupný audit. Vlastník aplikace doloží plán, použitou identitu a výsledek běhu. | Vložit službu, měsíční úlohu, vlastníka SQL jobu a jediného správce. Zobrazit všechny čtyři vazby i při prázdném krátkém logu. |
| Co se změní odebráním Everyone? | Správce sdílení exportuje oprávnění SMB a NTFS včetně dědičnosti, lokálních skupin a zákazů. Vyhodnotit konkrétní operaci čtení, zápisu a změny práv v kontextu tokenu. | Na kopii prověřit vnoření, výjimku, zákaz a přístup jinou cestou. Výsledek porovnat s kontrolovaným přístupem testovacích identit. |
| Co bylo použito? | Správci DC a zdrojových serverů poskytnou omezené exporty auditů. Kandidáti pro Windows jsou 4624, 5145 a 4663 podle konfigurace. Pro SQL a Business Central ověřit dostupnost a význam aplikačního auditu. | Přihlášení samo nedokládá přečtení souboru. Každý závěr musí uvést doloženou operaci, čas a mezery. |
| Jaké kontroly standardu pokrýváme? | P-03 inventura skutečného použití NTLM, P-05 evidence dvou prostředků A+ správce T3, jejich oddělení a posledního funkčního testu | Rozšířit na P-01 až P-20. Každé pravidlo musí mít vlastníka, zdroj, test a stav pokryto / částečně / neověřeno. |

Neudělovat univerzální správu. U chybějících práv vyžádat omezený export vlastníka zdroje. Porovnat nativní nástroje, MAAT, File-Server-Audit, NTFSSecurity, ESET PROTECT, WEF, Defender for Identity, Wazuh a Sentinel podle konkrétní potřeby a dostupnosti. Žádnému předem nepřiznat pokrytí.

**A01 · Vymezit pokrytí.** Před čtením zaznamenat očekávaný seznam hostitelů, cest, účtů a zdrojů. U každého zdroje uvést počet úplných, částečných, nedostupných a mimo rozsah. Pokrytí = úplné / očekávané položky v rozsahu. Při neznámém jmenovateli uvést počet a stav „rozsah neurčen“. Například 2 úplná PC ze 3 znamenají 66,7 % pokrytí inventury stanic, nikoli stejný podíl odhalených závislostí.

**A02 · Vyhodnotit operaci.** Pro každou vazbu uchovat subjekt, objekt, typ, operaci, podmínky, platnost od/do, odkaz na originál, zdroj, čas a vlastníka. Členství ve skupině, oprávnění, pozorované použití a závislost vést zvlášť. U závislosti rozlišit deklaraci, konfiguraci, pozorovaný běh a ověření testem. Přidat další plánovaný běh a nejzazší termín kontroly.

1. Rozbalit vnoření a místní skupiny s detekcí cyklů. Uchovat vysvětlující cesty i při opakovaném výskytu téže identity.
2. Vyhodnotit konkrétní požadovanou operaci pomocí nativní kontroly účinných práv v kontextu identity a objektu. Při přístupu cestou SMB musí operaci umožnit sdílení i souborový systém. Zachovat pořadí a dědičnost ACE. Pouhé sečtení skupin nestačí.
3. Na kopii konfigurace odebrat kandidátní vazbu a zopakovat výpočet. Pro každou operaci ukázat přístup zachovaný, ztracený, nově získaný nebo neurčený. Neúplný token, nepodporovaná podmínka či nečitelná ACL znamená neurčeno.
4. Vlastník dat navrhne skupiny podle rolí. Před změnou ověřit očekávané povolené i zamítnuté operace a návratový postup. Chybějící nedávné použití neodůvodňuje samo odebrání práva.

**A03 · Výstup změny.** Příklad dvou identit na modelové složce. Skupina Everyone i skupina Výroba dovolují čtení sdílení, NTFS dovoluje čtení oběma testovacím identitám. Po simulovaném odebrání Everyone člen Výroby dále čte, druhá identita bez jiné cesty ztrácí přístup. Rozhodnutí o druhé identitě musí potvrdit vlastník dat. Při chybějícím exportu skupin je tento závěr neurčený.

**Prevence.** Pro každou rizikovou cestu navrhnout omezení v prostředí. Například nahradit širokou skupinu rolemi, oddělit beta a produkci, omezit právo upravovat skripty, zkontrolovat souhlasy aplikací v Entra a prověřit App Control či AppLocker nejprve v režimu auditu. Změny má vykonávat oprávněný správce mimo sběrný systém.

### Příklad rozhodnutí o deaktivaci

Správce vybere účet podle stabilního identifikátoru. Systém spojí přímé a tranzitivní vazby, zamezí cyklům a u každé cesty zobrazí důkaz. Rozliší dostupné oprávnění, pozorované použití a provozní závislost.

| Nález u modelového účtu DOMENA\\Novak | Dopad | Ověření před uzavřením |
|---|---|---|
| PC02 → služba Export faktur → přihlašovací účet Novak | Proces může dál běžet, další start může selhat | Vlastník ověří přechod na účelovou identitu, restart a dokončení exportu |
| SRV01 → plánovaná úloha → Novak | Riziko při dalším spuštění | Ověřit naplánovaný i ruční běh a skutečný výstup |
| Novak → skupina → správa aplikace | Může zaniknout poslední cesta správy | Ověřit přihlášení druhého správce |
| PC03 neposkytlo inventuru | Dopad neznámý | Zopakovat sběr nebo zdokumentovat neověřenou oblast |

Výstup obsahuje kritičnost, vlastníka, datum nápravy, návratový postup a zbývající nejistotu. Chybějící aktivita v krátkém okně nevylučuje měsíční úlohu. Odchod pracovníka se řeší podle procesu odebrání přístupu včetně relací a tokenů. Analýza nesmí automaticky prodlužovat jeho osobní přístup. Access Guardian sám účty nevypíná ani nepřiděluje oprávnění.

## 2. Administrátorské identity, MFA a obnova přístupu

Oddělit běžnou práci, správu klientů, správu serverů a správu domény. Zaznamenat, z jaké třídy zařízení je každá role používána. Zvlášť hodnotit správu hypervizoru s kontrolou nad virtuálními DC, PKI a záloh. Pro nejcitlivější správu navrhnout vyhrazenou zabezpečenou stanici (PAW).

- **P-05, strana 4 standardu v1.0.** Pro správce T3 evidovat minimálně dva prostředky A+, držitele, sériové číslo, datum vydání, zneplatnění a posledního funkčního testu. Ověřit pokrytí každého kritického účtu a způsobu přihlášení. Dvě registrace mohou patřit stejnému fyzickému zařízení. Počet registrací v Entra proto doplnit evidencí výdeje.
- **Záloha.** Každý prostředek samostatně zaregistrovat, odděleně uložit a otestovat. Test při vydání a jednou ročně, odvolání do 4 hodin od ohlášení ztráty a náhrada do 5 pracovních dnů jsou návrhy standardu. Při podezření na zneužití ihned aktivovat postup pro incident. Při odchodu zneplatnit přístupy k okamžiku ukončení. Měřit i dobu bez zálohy.
- **Pilot.** Dva kombinované klíče FIDO2 + PIV, například řady YubiKey 5, pro jednu testovací identitu. FIDO2 pro podporovaná přihlášení Entra, PIV s certifikátem AD CS pro doménové přihlášení kartou přes RDP. Ověřit podporu modelu, PIN, neexportovatelnost, silné mapování certifikátu, důvěru řetězce, certifikáty DC a dostupnost kontroly odvolání. Více certifikátů vyzkoušet s konkrétním minidriverem.
- **Oddělení úrovní.** Dvě sady po dvou kusech jsou rozpočtová varianta. Počet určit podle hranic důvěry. Klíč pro DC nepoužívat na uživatelském PC. Jediný fyzický klíč s více účty vytváří společný bod ztráty. Běžnou práci lze podle politiky řešit i Windows Hello for Business.
- **RDCMan.** Kontrolovat existenci uloženého hesla a dědění profilů v souboru i globálně, bez získávání hesel. DPAPI či X.509 řeší ochranu uložené hodnoty, riziko kompromitované relace zůstává. Na testovacím profilu použít Connect As a Local Resources → Redirect smart cards. Ověřit GPO, NLA, výběr certifikátu, odebrání karty, odpojení i opětovné připojení. U přímého RDP do virtuálního DC zůstává klíč na klientovi. Konzoli hypervizoru ověřit zvlášť. Samotné FIDO2 nepovažovat za univerzální přihlášení do Windows Serveru, Run As či klasického RDP.
- **Obnova.** Vyzkoušet ztrátu primárního klíče, zálohu, nouzový postup pro AD a Entra a dostupnost při výpadku CA. Evidovat slabší alternativní přihlášení a upozornit na použití nouzového účtu. Po úspěšném pilotu řízeně odebrat uložená hesla a provést rotaci. Neukládat PIN, privátní klíče, obnovovací kódy ani tokeny.


### A04 · Vazba na pravidla standardu v1.0

Tabulka vymezuje ověřovací úlohy. Výchozí stav všech řádků je **neověřeno**. U každé aplikace doplnit odpovědnou osobu, čas, odkaz na důkaz a výsledek „splněno / částečně / nesplněno / neověřeno / mimo rozsah s důvodem“. Rozhoduje plné znění standardu.

| Pravidlo | Odpovědná role a zdroj | Ověřovací úloha |
|---|---|---|
| P-01 | Vlastník aplikace, tok přihlášení | Prověřit, zda aplikace nepřebírá doménové heslo |
| P-02 | Správa identit, registr aplikací | Ověřit napojení na centrální identitu |
| P-03 | Správa AD, audit protokolů a DC | Porovnat skutečné použití NTLM s inventurou a výjimkami |
| P-04 | Správa identity, privilegované role a zařízení | Prověřit oddělení účtů a zdrojový počítač správy |
| P-05 | Správa prostředků, výdej a test | Doložit dva různé prostředky, odvolání a funkčnost zálohy |
| P-06 | Správa MFA, zásady a události | Ověřit párování čísla a reakci na opakovaná zamítnutí |
| P-07 | Helpdesk, protokol obnovy | Ověřit postup ztotožnění před obnovou |
| P-08 | Vlastník aplikace, test oprávnění | Ověřit zvlášť akci a přístup ke konkrétnímu objektu |
| P-09 | Vlastník aplikace, zásady relací | Změřit ukončení při nečinnosti a maximální době |
| P-10 | Správa identit, časová osa | Změřit zvlášť provedení blokace a účinek ve službě |
| P-11 | Vlastník služby, úlohy a integrace | Najít osobní účty v provozních vazbách |
| P-12 | Vlastník terminálu, evidence relací | Ověřit oddělení osoby a sdíleného zařízení |
| P-13 | Správa zařízení, inventura | Doložit vlastní identitu zařízení bez obsluhy |
| P-14 | Vývoj, protokol revize | Ověřit umístění tajemství bez exportu hodnot |
| P-15 | Vlastník automatizace, registr | Ověřit vlastníka, profil, delegaci a rozsah |
| P-16 | Bezpečnost, kontrolní události | Porovnat očekávané a doručené záznamy a ochranu historie |
| P-17 | Vedoucí obnovy, protokol cvičení | Ověřit nouzový přístup při výpadku závislé služby |
| P-18 | HR a správa identit, schválené změny | Prověřit vznik, změnu role a včasné ukončení |
| P-19 | Vedoucí změn, přejímací protokol | Zkontrolovat použitelné testy B9 před uvolněním |
| P-20 | Správce integrace, konfigurace přenosu | Prověřit TLS, validaci protistrany a práci s relací |

## 3. Varianta B – topologie pro ověření sběru

Tato varianta navazuje na doloženou mezeru. První audit ji nevyžaduje. Obě schémata jsou součástí tohoto souboru v zápisu Mermaid.

```mermaid
flowchart TD
 subgraph PCs["Stanice s oddělenými účty"]
 A[PC01] 
 B[PC02]
 C[PC03]
 end
 B -. "tiket podle potřeby" .-> D["DC01 nebo DC02"]
 subgraph H["SRV01 • společný bod selhání"]
 I["Příjem API"] --> Q["Trvalá fronta"]
 W["WEC"] --> E["Vyhodnocení"]
 Q --> J["Zapisovač"]
 E --> J
 end
 A --> I
 B -->|"Inventura a souhrny ETW"| I
 C --> I
 B -->|"WEF"| W
 J --> S["SRV02 • SQL"]
 S -->|"Omezené čtení"| E
 G["Brána nebo cílová služba"] --> E
 G --> X["Odděleně spravovaný archiv, je-li k dispozici"]
 J -. "kontrolní bod" .-> X
```


1. PC01, PC02 a PC03 mají vlastní účty počítačů. Inventura každých 15 minut je výchozí návrh. Služba Network Service se v doménové síti prokazuje účtem daného stroje. Oprávnění lokálně ověřit pro každý zdroj zvlášť.
2. DC01 nebo DC02 poskytne podle potřeby Kerberos tiket pro službu. Platný tiket lze použít z mezipaměti. Řadiče nepřenášejí obsah reportů. Pro API ověřit DNS, SPN, synchronizaci času, certifikát HTTPS a skutečné použití Kerberos bez tichého přechodu na NTLM.
3. SRV01 hostuje příjmové API, oddělené fronty, zapisovací službu, Windows Event Collector (WEC) a vyhodnocení. Oddělit procesy, účty, oprávnění a kvóty. Jsou na jednom hostiteli, takže sdílejí riziko výpadku a úplné kompromitace.
4. SRV02 hostuje SQL Server. Z aplikace zapisuje jen zapisovací služba se samostatnou gMSA na SRV01. Přidělit jen provedení konkrétních parametrizovaných operací. Dashboard používá jinou identitu a omezené pohledy pro čtení.

**Zásadní hranice.** Žádný společný klientský účet, sdílený klíč ani gMSA dostupná všem stanicím. Žádný přímý zápis klientů do SQL ani do společné čitelné složky. Pro pilot volíme API před SMB. Pro zařízení mimo doménu lze posoudit samostatné klientské certifikáty s mTLS a klíčem v TPM. I tam je nutné mapování certifikátu na zařízení, obnova a odvolání.

Kompromitace SRV01 nesmí sama poskytnout správu PC. Sběrné identity nesmí měnit GPO, přihlásit se jako správce klienta, přistupovat ke klíčům aktualizací ani rozesílat příkazy. Žádné vzdálené skripty nebo dynamické moduly z API. Distribuci podepsaných verzí oddělit od sběru. Pro audit DC použít oddělené politiky a přístupové hranice. Na DC neinstalovat experimentální sběrač.


### B01 · Nezávislost pozorování

Nepoužívat jednu stupnici E0–E3 jako žebříček jistoty. U každého výroku ukládat původ pozorování, místo uložení, správní kontrolu, použitou identitu, čas vzniku a příjmu, nejistotu času, pokrytí, ztráty a vazbu na původní záznam. Nezávislost určovat vůči konkrétní možné kompromitaci.

| Výrok | Dostupný důkaz | Co zůstává otevřené |
|---|---|---|
| PC02 se autentizovalo | Účet stroje ověřený Kerberem | Která služba účet použila a zda mluví pravdu |
| Agent i WEF ukazují stejný proces | Dva mechanismy ze stejného OS | Úplnost při kompromitaci PC02 |
| Brána zaznamenala tok ve stejném čase | Externí pozorování s časovou vazbou adresy | Konkrétní proces, počet požadavků, přítomnost AI a oprávněnost |
| WEC má kopii záznamu | Již doručená kopie přežije smazání na PC02 | Události potlačené před odesláním a kompromitace SRV01 |

**SRV01.** Bez dalšího serveru využít existující odděleně spravovaný cíl pro záznamy, pokud existuje. Přímý export ze zdroje může pomoci odhalit vynechání na SRV01. Pouhá kopie vytvořená SRV01 chrání především již odevzdanou historii. Při absenci oddělené cesty přiznat společný bod selhání. Oddělit identity příjmu, WEC, vyhodnocení a zápisu. Nálezy předávat zapisovači bez oprávnění měnit původní záznamy. Dashboard nesmí při výpadku zobrazovat starý stav jako aktuální.

## 4. Příjem, odolnost proti injection a výpadkům

### Návrh kontraktu

`POST /v1/reports` přes HTTPS, autentizace Kerberos, pouze povolené počítačové účty. Registr váže interní ID na SID a objectGUID v konkrétní doméně a eviduje historii jmen, první a poslední kontakt. IP a jméno jsou pomocné údaje. Obnovení objektu stejného jména s novým SID vyžaduje nové ověření. Před vyhlášením incidentu zkontrolovat legitimní přejmenování a stáří adresářových dat.

```json
{
  "schemaVersion": 1,
  "reportId": "67a342ee-5d46-4772-ac44-85cce1e8e232",
  "bootId": "f17dc65d-4351-4f34-9209-e52c3cd88ec5",
  "sequence": 428,
  "observedAt": "2026-12-30T09:15:00Z",
  "declaredHost": "PC02",
  "kind": "serviceInventory",
  "coverage": "partial",
  "items": [{"service": "Spooler", "state": "running"}]
}
```

Server doplní ověřený účet, identifikátor objektu, čas přijetí UTC, otisk obsahu a verzi pravidel. Pole klienta nikdy neurčuje oprávnění ani cílovou stanici zápisu. U složených zpráv se kontroluje i každá položka. Částečný výpis nesmí vymazat dříve pozorované objekty. Úplná inventura uvádí rozsah a chyby čtení.

| Výsledek | Reakce API a úložiště |
|---|---|
| Platná nebo podezřelá zpráva bezpečně uložená ve frontě | 202 a ID potvrzení po trvalém uložení. Odpověď neprozrazuje interní hodnocení. Potvrzení negarantuje shodu se skutečností |
| Stejný ověřený zdroj, reportId a obsah | Vrátit původní potvrzení, bez druhého zápisu |
| Stejný zdroj a reportId, odlišný obsah | 409, samostatný důkaz konfliktu, nezměnit původní záznam |
| Bez ověření nebo oprávnění | 401 nebo 403, omezený provozní záznam |
| Neplatný formát, překročení velikosti nebo kvóty | 400/415, 413 nebo 429 podle důvodu. Bez uložení libovolného těla |
| Nedostupná trvalá fronta | 503, klient opakuje se stejným ID, prodlužovaným odstupem a náhodným rozptylem |

Pořadí vyhodnocovat v rámci zdroje, startu a typu zprávy. Opožděné a opakované zprávy evidovat bez přepsání novějšího stavu. Výpadek SQL pokrývá omezená trvalá fronta na SRV01. Klient má při nedostupnosti API vlastní omezenou lokální frontu. Sledovat nejstarší položku, kapacitu, ztráty a poslední potvrzené ID. Zapisovač potvrdí odebrání až po SQL transakci. Při zaplnění uplatnit protitlak a signalizovat mezeru. Ztracená data nesmějí vypadat jako nulová aktivita.


### B02 · Transakce a obnova

Ověřit Kerberos bez NTLM, SPN, certifikát a vazbu na kanál. Zamítnout neověřenou relaci. Oddělit instalaci, reinstalaci se stejným názvem, změnu domény, obnovu a vyřazení. Nová identita nepřebírá historii bez schválené vazby. Podepsané aktualizace, oprávnění k WEC a katalog testů spravovat mimo příjem. Při výpadku důvěry v AD/PKI zastavit slučování identit.

1. V jedné transakci trvalého příjmu uložit ověřený zdroj, reportId, původní přijaté bajty po validaci, jejich otisk, čas a stav. Pro opakování požadovat identické tělo. Odpověď 202 až po potvrzeném zápisu. Stejný klíč s jiným obsahem znamená konflikt 409 a zachování originálu.
2. Stav čeká → zpracovává se → potvrzeno v SQL. Po vypršení rezervace lze zprávu znovu převzít. Zápis výsledku a unikátní klíč musí být v téže SQL transakci. Opakování po pádu nesmí vytvořit druhý výsledek. Po vyčerpání pokusů oddělit chybnou položku a upozornit obsluhu.
3. Pořadí vyhodnocovat v rámci ověřené registrace, bootId a typu. Pozdní zprávy, skoky sekvence, návrat čítače a nejistý čas nesmějí nahradit novější stav. Doba uchování deduplikace musí přesáhnout podporované offline okno. Před nasazením určit obě doby, rozsah čítače, limity fronty a toleranci času.
4. Uzavírat dávky podepsaným manifestem s rozsahem, počtem, otisky, předchozím bodem, časem a verzí formátu. Oddělený správce drží kontrolní body a eviduje předání, exporty, obnovu, pozastavení výmazu i výmaz dle retence. Interval odvodit z přijatelné ztráty a ověřit obnovou. Při pochybnosti o SRV01 izolovat příjem, uchovat důkazy, obnovit čistý obraz, obnovit identity a porovnat s vnějšími záznamy.

Pro laboratorní profil navrhuji podporovat výpadek do 24 h, evidenci duplicit 72 h a toleranci budoucího času 5 minut. Zprávy starší než 24 h oddělit od aktuálního pohledu. Výpadek delší než kapacita fronty označit jako mezeru. Kontrolní body po 15 minutách, výpadek dvou bodů hlásit mimo SRV01. Jde o výchozí podmínky zkoušky, skutečné meze určí měření a retenční politika.

### Ochrana všech vstupů včetně karantény

- Pilotně nejvýše 256 KiB na požadavek, 500 položek, hloubka JSON 8 a 30 zpráv/min na ověřený stroj s krátkou rezervou. Inventuru dělit na očíslované části se společným ID. Neúplný celek označit. WEF a síťové toky mají vlastní kapacitní rozpočty. Před autentizací chránit i globální počet spojení a časy čtení.
- Přijímat pouze explicitně verzované typy, povolená pole a rozsahy, odmítat duplicitní klíče, přílohy a neznámou serializaci. V pilotu bez komprese vstupu. Klient nemůže určit SQL objekt, souborovou cestu ke zpracování, URL ke stažení ani příkaz.
- Parametrizované SQL, žádné skládání dotazů ze vstupu. Žádné spouštění PowerShellu, šablon ani výrazů z hodnot. Názvy služeb, procesů a účtů zůstávají daty i v exportech. Kódování pro HTML, ochrana před vzorci v CSV, strukturované logy s omezením délky a řídicích znaků.
- Bezpečnostní událost zachovat i při odmítnutí těla. Uložit čas, důvod, dostupný původ, velikost, korelační ID a bezpečně vypočtený otisk, je-li k dispozici. Neukládat autentizační hlavičky. Omezit duplicity, držet čítač a první i poslední výskyt. Vyhradit prostor pro incidenty.
- Pokud se později zapojí AI, hodnoty reportů mohou obsahovat podvržené instrukce. Model smí pouze shrnout vybrané očištěné údaje bez nástrojů pro zásah. Schválení i reakce zůstávají na člověku.

## 5. Kompromitace PC02 a zacházení s důkazy

```mermaid
flowchart TD
 P["PC02 • ověřený účet PC02$"] --> V{"Bezpečně čitelný vstup?"}
 V -->|Ne| R["Odmítnout tělo a uložit bezpečný záznam"]
 V -->|Ano| I{"Souhlasí deklarovaná identita?"}
 I -->|"Uvádí PC01"| K["Karanténa • stav PC01 beze změny"]
 I -->|"Uvádí PC02"| O["Tvrzení o PC02"]
 O --> C{"Existuje rozpor?"}
 D["Další zdroje s uvedením původu"] --> C
 C -->|Ano| K
 C -->|Nezjištěn| S["Uložit s údajem o pokrytí a nejistotě"]
 K --> T["Prověření analytikem"]
```


Při platné identitě může lež projít až do SQL. Pokud je služba zastavena a PC02 tvrdí, že běží, bez dalšího důkazu zaznamenáme pouze tvrzení stanice.

| Pozorování | Rozhodnutí | Dopad na aktuální stav |
|---|---|---|
| PC02$ deklaruje PC01 | Uložit rozpor s oběma identitami, upozornit správce | Nezměnit stav PC01 ani důvěryhodný snímek PC02 |
| PC02$ správně deklaruje PC02, ale zatají program | Porovnat procesní události, předchozí snímky a externí pozorování | Bez rozporu jde stále jen o tvrzení PC02 |
| PC02 hlásí běžící Spooler, služba ve skutečnosti stojí | Bez nezávislého důkazu může být uložen chybný údaj | Zobrazit původ a čas, nevydávat za ověřený fakt |
| PC02 přestane odesílat nebo zahlcuje API | Odlišit výpadek, plánovanou údržbu a překročení limitu | Označit zastaralost, chránit dostupnost ostatních klientů |
| Útočník získal i identitu PC01 | Samotný Kerberos záměnu nemusí odhalit | Prověřit paralelní zdroje, vazbu IP v čase a změny registru |

**Dvě osy dashboardu.** Oddělit riziko zjištěného chování od kvality podkladů. Poslední kontakt, poslední použitelný snímek a poslední nezávislé potvrzení jsou tři různé časy. Žádná data znamenají „neověřeno“. Rozpor přejde do stavu „prověřit“, při závažném nebo opakovaném rozporu do „zvýšený dohled“. Další bezpečné vstupy nadále sbírat odděleně. Jediné korektní hlášení důvěru neobnoví.

**Příklad 10:15–10:33.** V 10:15 přijde poslední konzistentní snímek. V 10:30 PC02 uvádí PC01, za minutu PC03. V 10:32 opět uvede PC02. V 10:33 přijde vadné tělo. Dashboard ponechá stav z 10:15 s upozorněním na jeho stáří, ukáže dvě záměny, nový report v karanténě a odmítnutí vadného vstupu. Přechod do dohledu sám o sobě neblokuje počítač ani účet.

Analytik ověří přejmenování, reinstalaci, hodiny, dostupnost zdrojů a nezávislé stopy. Zaznamená závěr, důkazy, vlastníka a nápravu. Po ověření nového snímku a funkčnosti sběru oprávněný pracovník obnoví důvěru s odůvodněním. Chybně přijatá starší data označit dodatečným rozhodnutím, historii zachovat.

## 6. Zamlčení procesu a manipulace s Windows Event Log

**Kanál A** poskytuje periodický výpis z agenta. **Kanál B** tvoří Windows Event Forwarding (WEF) iniciovaný zdrojem na WEC na SRV01. Oba vznikají na stejném PC. **Kanál C** tvoří nezávislá pozorování brány nebo vzdálené služby. Záznam z ESET PROTECT může přidat informaci z jiného produktu, ale jeho původ může být stále na PC02.

| Událost nebo údaj | Interpretace |
|---|---|
| Security 4688 / 4689 | Vznik a ukončení procesu při zapnutých příslušných kategoriích auditu |
| Security 1102 / 4719 | Vymazání bezpečnostního protokolu / změna zásad auditování. Prověřit i legitimní správu a GPO |
| Sysmon 1 / 3 / 22 | Vznik procesu, spojení, dotaz DNS. Síťovou událost 3 explicitně zapnout a filtrovat |
| WEC heartbeat a záložka | Dostupnost odběru a bod pokračování. Úspěšný heartbeat nedokládá úplnost logu |
| EventRecordID, čas události a příjmu | Posuzovat v rámci zdroje a kanálu. Mezery mohou vznikat filtrem, přepisem nebo restartem sběru |

V 10:03 je zaznamenán start programu, v 10:05 má WEC kopii a v 10:15 program v inventuře není. Hledat ukončení téže instance, restart, neúplný výčet a pozdní příchod událostí. Po uplynutí tolerované prodlevy založit nesoulad. Krátce běžící program může mezi dvěma snímky legitimně zmizet.

Pro důležité události ověřit WEF Minimize Latency (časování dávky 30 s, bez garance doručení do 30 s). Sledovat ztracené události, změny auditních politik, velikost místního logu, stáří fronty a výpadky proti historii stanice. Smazání na PC neodstraní již odděleně uloženou kopii. Událost potlačenou před odesláním nemusí systém získat nikdy.

## 7. Aktivní ověřování detekce (ASV)

SRV01 předem eviduje plán, ID testu, zařízení, očekávané události a časové okno. Lokální plánovač používá pevně vymezený, podepsaný katalog instalovaný mimo sběrný systém. Nemá rozhraní pro obecné příkazy. Nejprve ověřit v izolovaném pilotu.

| Test | Očekávaný důkaz |
|---|---|
| Kontrolní událost ve vlastním kanálu | ID testu se sejde na API i ve WEF |
| Krátký běh schváleného testovacího programu | 4688 a 4689. Pro porovnání s inventurou naplánovat i delší běh přes hranici snímku |
| Zamítnuté čtení prázdného testovacího souboru | 4656 Failure při správném nastavení auditu souborů a SACL |
| Vyhrazená složka, testovací klíč registru a podepsaný skript | Předem vybraná událost dle politiky, návrat testovacího prostředí do výchozího stavu |
| EICAR dle postupu výrobce | Detekce v ESETu, zvlášť ověřit příchod do konzole a dostupnost pro korelaci |

Vyhodnotit API i WEF po toleranci pro doručení. Pouze API znamená prověřit audit a WEF, pouze WEF znamená prověřit reportér, ani jedno znamená neověřenou dostupnost včetně možného vypnutí PC. Obě potvrzení dokazují konkrétní test. Selektivní potlačení jiných událostí může projít i při úspěchu všech naplánovaných kontrol. Testy oddělit od reálných incidentů přes konkrétní ID, zdroj, očekávaný jev a čas. Nevytvářet plošné výjimky ochrany.

## 8. Síťová komunikace podle procesů bez dešifrování

Prioritou jsou neznámí agenti bez integrace, zdrojového kódu či přístupových klíčů. Pilot na PC02 má zachytit časování aktivity i v jediném dlouhém spojení. Bez obsahu paketů, TLS inspekce, klávesových vstupů a snímků obrazovky.

### Lokální provedení

Kandidát pro ověření je Windows Service v C#/.NET s Microsoft.Diagnostics.Tracing.TraceEvent. Před nasazením ověřit kompatibilitu, podporu, licence včetně závislostí a možnost distribuce v uzavřeném produktu. Bez vlastního síťového ovladače. Výpadek sběrače nesmí přerušit provoz aplikací.

| Komponenta | Hranice |
|---|---|
| AG Collector | Lokální příjem ETW a agregace v paměti. Klasickou relaci NT Kernel Logger může řídit administrátor nebo LocalSystem. Prověřit nejmenší potřebná práva zvolené relace. Zakázat přímou komunikaci sběrače ven, dynamické pluginy a vzdálené řízení |
| AG Reporter | Network Service, čtení omezených souhrnů lokálním kanálem s ACL pro konkrétní služby. Kontrola velikosti a schématu. Odchozí HTTPS k API s identitou PC02$. Bez rozhraní pro příkazy sběrači |

1. Spustit samostatně spravovanou relaci ETW pro procesy a síť (příznak `EVENT_TRACE_FLAG_NETWORK_TCPIP`). Prověřit konflikty s existující diagnostikou. Nenahrazovat cizí relace. Při startu inventarizovat již běžící procesy.
2. Zpracovat Send a Receive pro TCP i UDP, IPv4 i IPv6. U TCP zvlášť vznik, zánik, opakované přenosy a pokusy o nové připojení. Pro UDP včetně možného QUIC nepředpokládat význam trvalé TCP relace.
3. Použít PID **z dat síťové události**. PID obecné hlavičky může patřit jinému vláknu. Svázat se životností procesu přes zařízení, bootId, PID a čas startu, případně Sysmon ProcessGuid. Nejasný původ označit jako neurčený. Vyhodnocovat i ukončené krátké procesy.
4. Seskupovat podle instance procesu, protokolu a lokálního i vzdáleného koncového bodu. Normalizovat směr. Uchovat dostupné údaje o rodiči, identitě procesu, podpisu a otisku binárky. U sdíleného procesu prohlížeče nebo proxy může původní volající zůstat neznámý.
5. Oddělit události od statistických skupin přenosů. Počítat intervaly z času vzniku událostí monotónními hodinami. Přes hranici minutového okna zachovat poslední čas. Ztráty ETW, přetečení fronty nebo chybějící PID zaznamenat. Při přetížení degradovat měření a signalizovat omezené pokrytí.

### Minutový souhrn

Příklad položky `networkWindow` ve stejném obalu jako v § 4. IP adresa je dokumentační. Hodnota null znamená, že metrika není dostupná.

```json
{
  "windowStartUtc": "2026-12-30T09:14:00Z",
  "windowEndUtc": "2026-12-30T09:15:00Z",
  "windowSeconds": 60,
  "processEvidenceRef": "proc-4820-071215",
  "localIP": "192.0.2.22",
  "localPort": 51603,
  "series": "send-event-v1",
  "intervalCount": 119,
  "meanSendIntervalMs": 500,
  "intervalM2Ms2": 7616,
  "process": "X528.exe",
  "pid": 4820,
  "processStarted": "2026-12-30T07:12:15Z",
  "parent": "powershell.exe",
  "destinationIP": "203.0.113.25",
  "destinationPort": 443,
  "transport": "TCP",
  "activeConnections": 1,
  "connectionsOpened": 0,
  "sendEvents": 120,
  "receiveEvents": 120,
  "medianSendIntervalMs": 500,
  "intervalStdDevMs": 8,
  "bytesSent": 149700,
  "bytesReceived": 426000,
  "lostEvents": 0,
  "httpRequestCount": null
}
```

120 odesílacích událostí za 60 s znamená **2 události/s**. Uvádět také přijaté události/s, bajty v obou směrech, délku aktivity, počet cílů, medián a rozptyl intervalů. Variační koeficient je směrodatná odchylka dělená aritmetickým průměrem intervalů. Při nulovém průměru nebo nedostatku vzorků vrátit „nelze vyhodnotit“. Pro skupiny přenosů zkusit hranici nečinnosti 100 ms a porovnat citlivost při 50 a 250 ms.

**Rozlišovat přenos, požadavek a akci.** Dělení a slučování dat, streamování, retransmise a souběžné proudy HTTP/2 znemožňují univerzální převod. Jediná akce v prohlížeči může vyvolat mnoho požadavků. Ani přesný počet HTTP požadavků nemusí odpovídat počtu zpráv WebSocket nebo úkonů agenta. Metriku požadavků vyplnit jen s doloženým zdrojem a definicí, například instrumentace System.Net.Http u spolupracující aplikace nebo log firemní AI brány. U schválených agentů přes bránu lze evidovat model, latenci, chyby, tokeny a náklady bez promptů. Neautorizovaný nástroj může bránu míjet.

### C01 · Reprodukovatelný výpočet

Ukládat UTC začátek včetně a konec bez krajního bodu, verzi algoritmu, instanci procesu, místní i vzdálený bod, odkaz na metadata procesu, počet ztrát a způsob seskupení. Pro intervaly ukládat počet n, průměr a M2 (součet čtverců odchylek od průměru). Pro celý pozorovaný soubor je CV = √(M2/n) / průměr. Při nedostatku dat či nulovém průměru výsledek chybí. Interval přisoudit oknu podle druhé události a zachovat stav přes hranici. Mediány nesčítat. Při změně definice dávky výsledky neslučovat.

Kontrolní příklad v ms. Intervaly 400, 400, 700 mají medián 400, průměr 500, M2 = 60 000 a CV přibližně 0,283. Automatický test musí dostat stejný výsledek i po sloučení částečných statistik. Pro hranice dávek 50, 100 a 250 ms počítat paralelní souhrny už při měření. Předem rozlišit pravidlo nad událostmi a nad začátky dávek.

Pole processEvidenceRef propojuje souhrn s účtem procesu, podpisem, otiskem a případným důvodem, proč chybí. observedAt je u souhrnu konec okna. V příkladu 120 událostí bez předchozího vzorku dává 119 intervalů. Výsledek √(7616 / 119) / 500 = 0,016. Rozhodnutí využívá nezaokrouhlené hodnoty.


### Pozorování mimo PC02

- Ověřit konkrétní modely, verze a podporu exportu. MikroTik Traffic Flow nemusí vidět hardwarově přepínaný provoz. UniFi IPFIX může poskytovat vzorkovaná data. Zaznamenat zdroj, míru vzorkování, timeout a zpoždění exportu.
- Porovnávat čas, směr, protokol, IP a porty s historickou vazbou DHCP, NAT a případně VPN. Nespojovat uživatele s IP bez časové vazby. DNS a doménu zobrazit jako pozorované či odvozené s časem, sdílená IP není důkaz konkrétní služby.
- Provoz ve stejné VLAN může obejít bránu. Je-li potřebný, ověřit cílené zrcadlení portu na oddělené pasivní rozhraní SRV01 bez IP a bez směrování. Vyhodnotit ztráty a kapacitu. Neukládat obsah paketů. Pokud zdroj chybí, označit oblast jako nepokrytou.
- Srovnávat pouze překrývající se okna a směry. Nesoulad objemů mezi ETW a bránou nejprve posoudit proti režii, vzorkování a místu měření. Brána sama neidentifikuje proces ani uživatele.

## 9. Experiment C – pravidelnost komunikace a stav schválení

Začít vysvětlitelnými pravidly. Evidovat schválené automatizace s vlastníkem, rozsahem oprávnění, účtem, cíli, časovým plánem, podpisem či verzí a datem revize. Rozlišit „evidováno“, „nenalezeno v evidenci“ a „prokazatelně nepovoleno“. Shoda názvu souboru nestačí. Evidovaná aplikace může překročit svůj schválený rozsah.

**Příklad pravidla k ověření.** Pro sérii send-event-v1 označit pravidelnost při alespoň 30 intervalech za minutu, variačním koeficientu pod 0,10 a opakování v pěti úplných minutách. Pokud současně chybí schválení a jde o nový cíl nebo proces, založit podnět k prověření. Samostatně sledovat nepravidelnou intenzivní činnost, prudký růst odchozího objemu, noční aktivitu a velký počet interních cílů. Neúplný vzorek nepoužít k závěru o absenci rizika.

| Pozorování | Ověřit před eskalací |
|---|---|
| X528.exe komunikuje každých 500 ms při zamčené relaci | Stav relace je kontext, nikoli důkaz nepřítomnosti. Porovnat podpis, rodiče, účet, plánovač a registr automatizací |
| Přístupy k souborům a následný růst odchozí komunikace | Korelovat čas a identitu s auditem serveru. Bez obsahu nelze tvrdit, které soubory odešly |
| Nová komunikace s AI službou | Odlišit běžný chat, rozšíření IDE, schválenou aplikaci a agentní proces. Samotná doména nerozhoduje |
| Častá spojení s interními PC | Porovnat se správou zařízení, zálohováním, monitoringem a rolí stanice |

Profil porovnávat s historií zařízení, procesu, denní dobou a obdobnou pracovní rolí. Neobvyklé okno nezařazovat automaticky do normálu. Hodnotit i úspěšné operace. Při nedostatku historie použít pevná pravidla a přiznat nejistotu. Žádné automatické zastavení procesu, odpojení PC ani blokace účtu podle četnosti.


### C02 · Ověření přínosu

**Experiment před vývojem agenta.** Použít označené laboratorní běhy běžné práce, synchronizace, aktualizací, plánovaných úloh, IDE a několika známých automatizací. Zahrnout nepravidelný a dávkový provoz, dlouhé HTTP/2 a QUIC. Referencí je nezávislý záznam scénáře a testovacího API. Ověřit konflikt relací ETW, potřebná práva, opakované PID, proxy a režii. Cizí relaci neukončovat. Při ztrátě dat označit pokrytí jako omezené.

Rozdělit celé běhy a zařízení mezi kalibraci a vyhodnocení. Porovnat výchozí pravidla bez ETW s variantou s ETW. Jednotkou je označený běh, opakovaná upozornění na stejný případ sloučit. Zveřejnit počty TP, FP, TN, FN, nedostatek podkladů, přesnost pozitivních nálezů, záchyt, intervaly nejistoty, poplachy na PC a den a čas analytika. Nevyhodnotitelné pozitivní běhy uvést i v celkovém počtu očekávaných záchytů.

**Příklad rozhodovacího limitu, nikoli výsledek.** Při rozpočtu 30 minut denně a deseti minutách na případ zbývají tři podněty denně pro 200 PC, tedy 0,015 podnětu na PC a den. To zahrnuje i oprávněná upozornění. Před testem schválit minimální přírůstek záchytu a rozpočet. Tři stanice stačí pro technickou zkoušku. Samy nedoloží nízkou četnost planých poplachů ve firmě. Bez přínosu nad výchozí kontrolu při stejné zátěži obsluhy vlastní sběrač nerozšiřovat.

## 10. Uložení, dashboard a ochrana údajů

| Logická sada na SRV02 | Klíčové údaje a vazby |
|---|---|
| Device, Identity, CredentialEvidence | Interní ID, SID, objectGUID, časová platnost jmen, role, prostředek, test a zneplatnění |
| AccessEdge, Dependency, Automation | Zdroj → právo nebo závislost → cíl, vlastník, platnost, poslední použití, evidence |
| Report, Quarantine, SecurityEvent | Unikátní ověřený zdroj + reportId v registru příjmu, čas zdroje a serveru, verze, důvod, otisk, vazba na konflikt |
| ProcessInstance, NetworkWindow, ExternalFlow | Instance procesu, okno UTC, cíl, počty, objem, kvalita a původ. Indexy podle zařízení a času, procesu a cíle |
| TestPlan, TestEvidence, Finding, Decision | Očekávání, doručení, související reporty, pravidlo a jeho verze, rozhodnutí, osoba a čas |

Původní důkazy přidávat bez přepisování. Aktuální stav sestavit jako odvozený pohled. Navržené řetězení otisků a pravidelný kontrolní bod v odděleně spravovaném úložišti pomáhají odhalit dodatečnou změnu. Neprokazují pravdivost vstupu. Ověřit obnovu, kontrolu návaznosti po obnově i plánované mazání uzavřených období. Bez nezávislé kopie kontrolního bodu může správce celé databáze pozměnit i historii kontrol.

Dashboard nabídne pohled podle zařízení, účtu, procesu, cíle a incidentu. Každý závěr ukáže důvod, časové okno, verzi pravidla, chybějící zdroje a cestu k důkazům. U procesu oddělit počet spojení, přenosů a skutečně změřených požadavků. Souhrn testů zobrazit spolu s pokrytím a posledním kontaktem. Žádné procento bezpečnosti z neúplných dat.

**Návrh retence pro kapacitní zkoušku.** Surové události ETW standardně jen v paměti. Výjimečný diagnostický detail do 48 hodin, minutové souhrny 30 dní, hodinové 6 měsíců, denní 1 rok. Pro karanténu, incidenty a identifikátory určit samostatnou dobu s vlastníkem a důvodem. Ověřit automatický výmaz a pravidla uchování důkazů. Nezapínat plošný sběr před schválením účelu, přiměřenosti, informování pracovníků a přístupů.

Oddělit role správce platformy, analytika, auditora a schvalovatele. Identifikovatelné údaje zpřístupnit podle potřeby, auditovat čtení detailu i exporty, chránit zálohy. Výchozí export bez plných uživatelských cest, argumentů příkazů, obsahu dokumentů, URL parametrů a tajemství. Nepoužívat telemetrii k hodnocení produktivity. Produkční data nepatří do veřejného repozitáře.

## 11. Model hrozeb a provozní meze

| Selhání nebo kompromitace | Kontrola | Zbývající riziko |
|---|---|---|
| Ovládnutí PC02 | Oddělená identita, kvóty, kontrola vůči síti a vzdáleným službám | Všechny lokální zdroje mohou shodně lhát |
| Ovládnutí SRV01 | Žádná správcovská cesta ke klientům, oddělené aktualizace, omezený SQL zápis | Lze potlačit příjem nebo vytvářet falešná data. Porovnat s oddělenými logy a obnovit z důvěryhodného základu |
| Ovládnutí SRV02 | Oddělené zálohy, externí kontrolní body, zkouška obnovy | Bez vnějšího důkazu nelze garantovat integritu historie |
| Kompromitace AD nebo PKI | Oddělená správa, PAW, nouzová obnova a revize identity zdrojů | Doménové identity mohou přestat být důvěryhodné |
| Zahlcení nebo výpadek času | Kvóty, měření ztrát, serverový čas, synchronizace, oddělené fronty | Část časové osy může zůstat neověřená |

Kapacitu ověřit měřením. Pro model 200 stanic a 20 aktivních kombinací procesu a cíle na stanici za minutu vznikne 200 × 20 × 1 440 = **5 760 000 řádků denně** při nepřetržité aktivitě. Při ilustrativních 250 B na řádek jde o 1,44 GB denně před indexy, logy a zálohami. Dávkování sníží počet požadavků, počet řádků zůstane. Změřit skutečný počet kombinací, kompresi, požadavky WEF a přírůstek SQL. Při překročení limitu nesmí potichu zmizet vzácné cíle.


### Provoz, odpovědnosti a eskalace

**Provoz a náklady.** IT určí vlastníka každého zdroje, analytika a zástup. Výpadek sběru hlásit přes existující dohled mimo SRV01, bezpečnostní nesoulad do fronty incidentů se lhůtou a eskalací. Před rozšířením vyčíslit licence, úložiště, čas nasazení, údržby a kontroly nálezů. Model 200 × 20 × 1 440 × 30 znamená 172,8 milionu řádků a 43,2 GB při 250 B na řádek. Není to horní mez. Změřit SQL indexy, log, zálohy, fronty, WEF, obnovu a špičky.

Pilotně sdružit opakování podle stanice, pravidla a cíle během 15 minut. Kritický výpadek hlásit službě IT, při nepotvrzení do 30 minut předat zástupci podle dohodnuté pohotovosti. Podezření na automatizaci bez dalšího dopadu řešit nejbližší pracovní den. Archivovat důvod uzavření. Každé pravidlo musí mít verzi, vlastníka, datum revize a postup návratu.

Rozpočtová hypotéza pro omezené A je 2 člověkodny na vymezení a oprávnění, 3 na exporty, 3 na vyhodnocení a 2 na testy a report. Celkem 10 člověkodnů bez vývoje agenta. Náklad = pracnost × interní denní sazba + dodatečné licence a úložiště. Čas a cenu B/C určit až po doložení mezery. Pro frontu změřit špičkovou rychlost, délku výpadku, velikost zprávy a dobu dohnání. Ověřit, že zápis po obnově převyšuje příchozí zátěž.

## 12. Pilot a přejímací testy

**Pořadí.** Nejprve dokončit A a ověřit T01 a T15. Další testy spouštět podle skutečně vybraných komponent. Selhání experimentu C nebrání dodání auditu A. Testy na infrastruktuře zatím neproběhly. PC01 simuluje běžnou práci, PC02 je testovací, PC03 provozuje známou automatizaci.

| ID | Zkouška | Podmínka úspěchu |
|---|---|---|
| T01 | Deaktivace účtu nanečisto | Report ukáže známou službu, plánovanou úlohu, vlastníka, zbývajícího správce i chybějící inventuru, účet se nezmění |
| T02 | RDCMan, primární a záložní prostředek | Oba samostatně ověří testovací účet bez uloženého hesla. Po revokaci se ověří zamítnutí nového přihlášení a dopad na otevřenou relaci |
| T03 | PC02$ deklaruje PC01 | Důkaz v karanténě, upozornění, žádná změna inventury PC01 |
| T04 | PC02 zatají proces | Při existenci rozporu vznikne podnět. Bez jiné stopy se nezobrazí tvrzení o jisté detekci |
| T05 | Vadné, rozsáhlé a opakované zprávy | Žádné vykonání hodnot v SQL, UI a exportu. Duplicita nevytvoří druhý záznam, konflikt zanechá důkaz |
| T06 | Odstávka SQL, restart zapisovače, přeplnění fronty | Potvrzené zprávy v rámci testované kapacity se obnoví bez duplicit. Nedostupnost trvalého zápisu je viditelná |
| T07 | Výpadek WEF, API nebo obou cest | Systém rozliší chybějící kanál, opožděné doručení a nedostupnost. Nevydá výpadek automaticky za útok |
| T08 | ASV projde, část simulovaných dat chybí | Úspěch testu nepřepíše rozpor z jiného zdroje |
| T09 | Jedno dlouhé HTTPS spojení s řízeným počtem požadavků | Porovnat s logem testovacího API. ETW ukáže časování a objem, sloupec HTTP bez aplikačního zdroje zůstane nevyplněný |
| T10 | TCP, UDP, IPv6, QUIC, opakované PID a ztráty | Správná instance procesu nebo explicitně neurčeno. Ztracené události zhorší hodnocení pokrytí |
| T11 | Provoz přes bránu a uvnitř jedné VLAN | Vznikne mapa pokrytí. Neviditelný tok není důkazem nulového provozu |
| T12 | Kontrola oprávnění a obnovy | Stanice nemá přístup do SQL. Sběrné identity nemají správu klientů. Obnovená historie projde kontrolou proti oddělenému bodu |
| T13 | Běžný provoz, schválený skript a neevidovaný testovací klient | Změřit falešné poplachy, přehlédnuté případy a dobu do nálezu. Žádné automatické zásahy |
| T14 | Retence a oprávnění | Po expiraci data zmizí podle politiky. Neoprávněná role nevidí karanténu. Přístup analytika je dohledatelný |


| Nový test | Podmínka přijetí |
|---|---|
| T15 · Práva a role | Efektivní operace ověřeny na kopii před změnou i po ní. Nedostupný zdroj není označen jako bezpečný. |
| T16 · Životní cyklus | Reinstalace, klon, výpadek KDC/CA, odvolání a nepovolený způsob ověření nevedou k převzetí identity ani oslabení politiky. |
| T17 · Pád a opakování | Pád před i po každém potvrzení, plný disk, změna času a starý report nevytvoří duplicitní výsledek ani nepřepíší novější stav. |
| T18 · Ztráta SRV01 | Externí dohled upozorní zástup. Po obnově lze určit prokázaný časový rozsah a vyznačit mezeru. |
| T19 · ETW | Stejná zátěž s měřením i bez něj, opakované běhy v klidu a špičce. Ověřit cíle v0.2 pro CPU a paměť, výpočet CV a viditelnost ztrát. |
| T20 · Distribuce | Nepovolená aktualizace se nepoužije. Ověřit návrat schválené verze, odinstalaci a zastavení sběru mimo SRV01. |
| T21 · Retence | Výmaz po lhůtě a jeho oprávněné dočasné pozastavení zanechají auditní stopu. Při obnově se znovu uplatní pravidla výmazu. |

### Vazba požadavků na přejímku

| Požadavky | Testy | Kdo přijímá |
|---|---|---|
| A01–A03 | T01, T15 | Vlastník služby a správce dat |
| A04 | P-01 až P-20 podle rozsahu, T02 | Správa identit a vlastníci aplikací |
| B01 | T03, T04, T07, T08, T11, T18 | Analytik bezpečnosti |
| B02 | T05, T06, T12, T14, T16, T17, T20, T21 | Provoz, DBA a správce ochrany údajů |
| C01–C02 | T09, T10, T13, T19 | Vedoucí pilotu a analytik |

Každý protokol musí nést verzi konfigurace, vstup, očekávání, výsledek, odkaz na důkaz, odpovědnou osobu a rozhodnutí. Výchozí stav je „neprovedeno“. Pro C porovnat tři opakování stejné 30minutové zátěže s měřením a bez něj, zvlášť běžnou a špičkovou. Zaznamenat průměr i p95. Uvést, zda ztráty vznikly při sběru, přenosu či zpracování.

Změřit před a po zapnutí CPU, paměť, síť, ztráty ETW, p95 latence, přírůstek databáze a chování při odpojení. Výchozí cíle k oponentuře pro běžnou zátěž PC02 jsou průměrně do 2 procentních bodů CPU navíc, pracovní sada obou služeb do 150 MiB a nulové neohlášené ztráty. Při regresi zastavit rozšiřování, vypnout pilotní sběr přes oddělenou správu, obnovit původní politiky a zachovat důkazy. Před produkcí schválit kapacitu, RPO/RTO, provozní odpovědnosti, prahy, právní posouzení a rozsah viditelnosti.

## 13. Technické podklady

- Microsoft – [Network Service](https://learn.microsoft.com/en-us/windows/win32/services/networkservice-account), [Kerberos](https://learn.microsoft.com/en-us/windows/win32/com/kerberos-v5-protocol), [RDCMan](https://learn.microsoft.com/en-us/sysinternals/downloads/rdcman), [čipové karty a RDP](https://learn.microsoft.com/en-us/windows/security/identity-protection/smart-cards/smart-card-and-remote-desktop-services), [omezení FIDO2 ve Windows](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-passwordless-security-key-windows).
- Microsoft – [WEF a WEC](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection), [sledované události](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/appendix-l--events-to-monitor), [4656](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4656), [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon).
- Microsoft – [ETW TCP](https://learn.microsoft.com/en-us/windows/win32/etw/tcpip), [ETW UDP](https://learn.microsoft.com/en-us/windows/win32/etw/udpip), [oprávnění StartTrace](https://learn.microsoft.com/en-us/windows/win32/api/evntrace/nf-evntrace-starttracew), [.NET HTTP čítače](https://learn.microsoft.com/en-us/dotnet/fundamentals/networking/telemetry/event-counters).
- [RFC 9113 – HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html), [MikroTik Traffic Flow](https://help.mikrotik.com/docs/spaces/ROS/pages/21102653/Traffic%2BFlow), [UniFi Traffic Flows](https://help.ui.com/hc/en-us/articles/32201256219799-Traffic-Flows-and-Traffic-Logging-in-UniFi-Network).
- [OWASP – bezpečné logování](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [ESET – test ochrany v reálném čase](https://help.eset.com/ees/13/en-US/work_avas_realtime_setup_check.html).

- [GDPR, zejména čl. 5, 6, 13 a 35](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32016R0679) a [SÚIP – ochrana osobních práv zaměstnance](https://www.suip.cz/documents/20142/43720/ochrana_os_2024.pdf/3a5a9e22-1efa-d0ae-2e2b-e888b489451e).
- [Microsoft – TPM a měřený start](https://learn.microsoft.com/en-us/windows/security/information-protection/tpm/tpm-fundamentals), [ETW TCP/IP](https://learn.microsoft.com/en-us/windows/win32/etw/tcpip) a [WEF](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection).

**Konec specifikace v0.3 · 13 oddílů · P-01 až P-20 · T01 až T21.**
