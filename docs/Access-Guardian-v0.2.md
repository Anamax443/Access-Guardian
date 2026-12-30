> **Archiv · Neplatná specifikace**. Jedinou platnou specifikací je [Access Guardian v0.6](Access-Guardian-v0.6.md).

# Access Guardian v0.2 – technická specifikace

**30. 12. 2026 · Návrh pro oponenturu a pilot · Veřejná verze**

Access Guardian má správci doložit, kdo má přístup, co skutečně používá, jaké služby na něm závisí a jak spolehlivé jsou důkazy. První výstup je audit stávající konfigurace. Průběžné sledování má navíc odhalit neznámou automatizaci, i když jí autor dal nevýrazný název a používá jediné šifrované spojení.

**Jak dokument číst.** „Musí“ stanoví požadavek na návrh. Technologie, intervaly, limity, příklady záznamů a prahy jsou návrhy pilotu. Žádné zde uvedené měření nepochází z produkce. Dokument neprohlašuje funkční implementaci, schválení nákupu ani soulad s předpisy.

| Potřebuji rozhodnout | Kde začít |
|---|---|
| Mohu deaktivovat účet, aniž bych přehlédl závislost? | § 1–2 |
| Co se děje od PC až po zápis do SQL? | § 3–4, první schéma |
| Co když stanice lže nebo přestane auditovat? | § 5–7, druhé schéma |
| Jak poznám možnou automatizaci bez dešifrování? | § 8–9 |
| Co se uchovává, kdo to vidí a co se musí otestovat? | § 10–13 |

Navazuje na [výchozí koncepci](FILOZOFIE_A_VYCHOZI_KONVERZACE.md), [vzorový standard v1.0](Autentizace_a_sprava_identit_vzorovy_standard_v1.0_.pdf) a [historický návrh v0.4](Firemni_autentizace_a_sprava_identit_v0.4_.pdf). Standard definuje pravidla, Access Guardian dodává důkazy a Recovery Management využívá zjištěné vazby pro změny a obnovu.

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

## 3. Topologie a běžný provoz

![Tři klienti, dvě DC, příjem na SRV01 a zápis do SQL na SRV02](media/Access-Guardian-schema.png)

1. PC01, PC02 a PC03 mají vlastní účty počítačů. Inventura každých 15 minut je výchozí návrh. Služba Network Service se v doménové síti prokazuje účtem daného stroje. Oprávnění lokálně ověřit pro každý zdroj zvlášť.
2. DC01 nebo DC02 poskytne podle potřeby Kerberos tiket pro službu. Platný tiket lze použít z mezipaměti. Řadiče nepřenášejí obsah reportů. Pro API ověřit DNS, SPN, synchronizaci času, certifikát HTTPS a skutečné použití Kerberos bez tichého přechodu na NTLM.
3. SRV01 hostuje příjmové API, oddělené fronty, zapisovací službu, Windows Event Collector (WEC) a vyhodnocení. Oddělit procesy, účty, oprávnění a kvóty. Jsou na jednom hostiteli, takže sdílejí riziko výpadku a úplné kompromitace.
4. SRV02 hostuje SQL Server. Z aplikace zapisuje jen zapisovací služba se samostatnou gMSA na SRV01. Přidělit jen provedení konkrétních parametrizovaných operací. Dashboard používá jinou identitu a omezené pohledy pro čtení.

**Zásadní hranice.** Žádný společný klientský účet, sdílený klíč ani gMSA dostupná všem stanicím. Žádný přímý zápis klientů do SQL ani do společné čitelné složky. Pro pilot volíme API před SMB. Pro zařízení mimo doménu lze posoudit samostatné klientské certifikáty s mTLS a klíčem v TPM. I tam je nutné mapování certifikátu na zařízení, obnova a odvolání.

Kompromitace SRV01 nesmí sama poskytnout správu PC. Sběrné identity nesmí měnit GPO, přihlásit se jako správce klienta, přistupovat ke klíčům aktualizací ani rozesílat příkazy. Žádné vzdálené skripty nebo dynamické moduly z API. Distribuci podepsaných verzí oddělit od sběru. Pro audit DC použít oddělené politiky a přístupové hranice. Na DC neinstalovat experimentální sběrač.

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

### Ochrana všech vstupů včetně karantény

- Pilotně nejvýše 256 KiB na požadavek, 500 položek, hloubka JSON 8 a 30 zpráv/min na ověřený stroj s krátkou rezervou. Inventuru dělit na očíslované části se společným ID. Neúplný celek označit. WEF a síťové toky mají vlastní kapacitní rozpočty. Před autentizací chránit i globální počet spojení a časy čtení.
- Přijímat pouze explicitně verzované typy, povolená pole a rozsahy, odmítat duplicitní klíče, přílohy a neznámou serializaci. V pilotu bez komprese vstupu. Klient nemůže určit SQL objekt, souborovou cestu ke zpracování, URL ke stažení ani příkaz.
- Parametrizované SQL, žádné skládání dotazů ze vstupu. Žádné spouštění PowerShellu, šablon ani výrazů z hodnot. Názvy služeb, procesů a účtů zůstávají daty i v exportech. Kódování pro HTML, ochrana před vzorci v CSV, strukturované logy s omezením délky a řídicích znaků.
- Bezpečnostní událost zachovat i při odmítnutí těla. Uložit čas, důvod, dostupný původ, velikost, korelační ID a bezpečně vypočtený otisk, je-li k dispozici. Neukládat autentizační hlavičky. Omezit duplicity, držet čítač a první i poslední výskyt. Vyhradit prostor pro incidenty.
- Pokud se později zapojí AI, hodnoty reportů mohou obsahovat podvržené instrukce. Model smí pouze shrnout vybrané očištěné údaje bez nástrojů pro zásah. Schválení i reakce zůstávají na člověku.

## 5. Kompromitace PC02 a zacházení s důkazy

![Platný účet PC02 hlásí nepravdivý stav služby, který se může dostat do SQL](media/Access-Guardian-PC02.png)

**Upřesnění obrázku.** Odmítnutí při nesouladu znamená odmítnutí pro provozní inventuru. Bezpečně čitelný rozpor patří do karantény. Při platné identitě může naopak lež projít až do SQL. Červená barva ukazuje skutečnost známou autorovi simulace. Systém ji bez dalšího důkazu nemusí poznat.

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

Vyhodnotit API i WEF po toleranci pro doručení. Pouze API znamená prověřit audit a WEF, pouze WEF znamená prověřit reportér, ani jedno znamená neověřenou dostupnost včetně možného vypnutí PC. Obě potvrzení dokazují konkrétní test. Selektivní potlačení jiných událostí může projít i při výsledku 12/12. Testy oddělit od reálných incidentů přes konkrétní ID, zdroj, očekávaný jev a čas. Nevytvářet plošné výjimky ochrany.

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
  "windowSeconds": 60,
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

### Pozorování mimo PC02

- Ověřit konkrétní modely, verze a podporu exportu. MikroTik Traffic Flow nemusí vidět hardwarově přepínaný provoz. UniFi IPFIX může poskytovat vzorkovaná data. Zaznamenat zdroj, míru vzorkování, timeout a zpoždění exportu.
- Porovnávat čas, směr, protokol, IP a porty s historickou vazbou DHCP, NAT a případně VPN. Nespojovat uživatele s IP bez časové vazby. DNS a doménu zobrazit jako pozorované či odvozené s časem, sdílená IP není důkaz konkrétní služby.
- Provoz ve stejné VLAN může obejít bránu. Je-li potřebný, ověřit cílené zrcadlení portu na oddělené pasivní rozhraní SRV01 bez IP a bez směrování. Vyhodnotit ztráty a kapacitu. Neukládat obsah paketů. Pokud zdroj chybí, označit oblast jako nepokrytou.
- Srovnávat pouze překrývající se okna a směry. Nesoulad objemů mezi ETW a bránou nejprve posoudit proti režii, vzorkování a místu měření. Brána sama neidentifikuje proces ani uživatele.

## 9. Vyhodnocení neautorizované automatizace

Začít vysvětlitelnými pravidly. Evidovat schválené automatizace s vlastníkem, rozsahem oprávnění, účtem, cíli, časovým plánem, podpisem či verzí a datem revize. Rozlišit „evidováno“, „nenalezeno v evidenci“ a „prokazatelně nepovoleno“. Shoda názvu souboru nestačí. Evidovaná aplikace může překročit svůj schválený rozsah.

**Příklad pravidla k ověření.** Označit pravidelnost při alespoň 30 intervalech za minutu, variačním koeficientu pod 0,10 a opakování v pěti úplných minutách. Pokud současně chybí schválení a jde o nový cíl nebo proces, založit podnět k prověření. Samostatně sledovat nepravidelnou intenzivní činnost, prudký růst odchozího objemu, noční aktivitu a velký počet interních cílů. Neúplný vzorek nepoužít k závěru o absenci rizika.

| Pozorování | Ověřit před eskalací |
|---|---|
| X528.exe komunikuje každých 500 ms při zamčené relaci | Stav relace je kontext, nikoli důkaz nepřítomnosti. Porovnat podpis, rodiče, účet, plánovač a registr automatizací |
| Přístupy k souborům a následný růst odchozí komunikace | Korelovat čas a identitu s auditem serveru. Bez obsahu nelze tvrdit, které soubory odešly |
| Nová komunikace s AI službou | Odlišit běžný chat, rozšíření IDE, schválenou aplikaci a agentní proces. Samotná doména nerozhoduje |
| Častá spojení s interními PC | Porovnat se správou zařízení, zálohováním, monitoringem a rolí stanice |

Profil porovnávat s historií zařízení, procesu, denní dobou a obdobnou pracovní rolí. Neobvyklé okno nezařazovat automaticky do normálu. Hodnotit i úspěšné operace. Při nedostatku historie použít pevná pravidla a přiznat nejistotu. Žádné automatické zastavení procesu, odpojení PC ani blokace účtu podle četnosti.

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

## 12. Pilot a přejímací testy

**Pořadí.** Nejprve čtecí audit, inventura licencí a stávajících zdrojů, ověření viditelnosti brány a WEF. Poté PC02 v izolovaném testu, PC01 jako běžná stanice a PC03 se schválenou automatizací. Teprve podle výsledků rozhodnout o rozšíření. Dva DC poskytují doménové služby. Žádné skutečné škodlivé vzorky. Všechny testy níže čekají na provedení.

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

Změřit před a po zapnutí CPU, paměť, síť, ztráty ETW, p95 latence, přírůstek databáze a chování při odpojení. Výchozí cíle k oponentuře pro běžnou zátěž PC02 jsou průměrně do 2 procentních bodů CPU navíc, pracovní sada obou služeb do 150 MiB a nulové neohlášené ztráty. Při regresi zastavit rozšiřování, vypnout pilotní sběr přes oddělenou správu, obnovit původní politiky a zachovat důkazy. Před produkcí schválit kapacitu, RPO/RTO, provozní odpovědnosti, prahy, právní posouzení a rozsah viditelnosti.

## 13. Technické podklady

- Microsoft – [Network Service](https://learn.microsoft.com/en-us/windows/win32/services/networkservice-account), [Kerberos](https://learn.microsoft.com/en-us/windows/win32/com/kerberos-v5-protocol), [RDCMan](https://learn.microsoft.com/en-us/sysinternals/downloads/rdcman), [čipové karty a RDP](https://learn.microsoft.com/en-us/windows/security/identity-protection/smart-cards/smart-card-and-remote-desktop-services), [omezení FIDO2 ve Windows](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-passwordless-security-key-windows).
- Microsoft – [WEF a WEC](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection), [sledované události](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/appendix-l--events-to-monitor), [4656](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4656), [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon).
- Microsoft – [ETW TCP](https://learn.microsoft.com/en-us/windows/win32/etw/tcpip), [ETW UDP](https://learn.microsoft.com/en-us/windows/win32/etw/udpip), [oprávnění StartTrace](https://learn.microsoft.com/en-us/windows/win32/api/evntrace/nf-evntrace-starttracew), [.NET HTTP čítače](https://learn.microsoft.com/en-us/dotnet/fundamentals/networking/telemetry/event-counters).
- [RFC 9113 – HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html), [MikroTik Traffic Flow](https://help.mikrotik.com/docs/spaces/ROS/pages/21102653/Traffic%2BFlow), [UniFi Traffic Flows](https://help.ui.com/hc/en-us/articles/32201256219799-Traffic-Flows-and-Traffic-Logging-in-UniFi-Network).
- [OWASP – bezpečné logování](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [ESET – test ochrany v reálném čase](https://help.eset.com/ees/13/en-US/work_avas_realtime_setup_check.html).
