# Access Guardian v0.6 – přehled provozu sítě a ochrana před zneužitím AI agentů

**Co kde běží? Pod jakým účtem? Kam se to připojuje? Co to smí udělat a co skutečně udělalo?**

Access Guardian má správci z jednoho místa ukázat programy, služby, skripty a automatizace na stanicích, serverech i v připojených cloudových službách. U každé činnosti má spojit konkrétní běh s použitými identitami, dostupnými daty a pozorovanými akcemi. Správce potřebuje rozpoznat neznámou automatizaci, zachytit zneužití schváleného agenta a omezit škodu i v případě, že použití AI nelze dokázat.

**Příklad z PC02.** Pod běžným uživatelským účtem běží na pozadí Python. Má přístup ke sdíleným dokumentům a přes konektor používá jinou identitu v podnikové aplikaci. Jeho název se od včerejška nezměnil. Dnes poprvé požádal o hromadný export. Správce potřebuje zjistit, kdo jej spustil, čí oprávnění použil, zda aplikace export povolila a kde lze odebrat právě toto oprávnění bez odstavení ostatních služeb.

> **Stav projektu · 31. 12. 2026.** AG-0.6 je jediná platná specifikace. Nahrazuje v0.5 a všechna předchozí vydání. Jde o návrh systému s ověřenými syntetickými příklady. V podnikové síti dosud nebylo prokázáno vyhledávání agentů, průběžné pokrytí ani účinnost ochrany.

> **Změna · 31. 12. 2026.** Vlastní sběr už není odložený a server čte z počítačů přes API. Přednost má [Rozhodnutí 01](ROZHODNUTI-01-sber-pres-API.md).

## Co musí správce vidět po otevření systému

Výchozí pohled zobrazuje změny od poslední kontroly a aktuální pokrytí. Nad stejnými daty lze přepnout mezi zařízením, účtem, programem, cílem a chráněným prostředkem. Ukázka níže používá smyšlená data. Časy jsou v UTC.

| Zařízení a poslední důkaz | Co běží nebo běželo | Účet běhu → identita na cíli | Doložená činnost | Rozhodnutí správce |
|---|---|---|---|---|
| PC01 · 09:14 | Schválená fakturační služba | gMSA Faktury → aplikace Faktury | Čtení vstupní složky, zápis návrhu do testovacího ERP | Odpovídá povolenému rozsahu. Zobrazit vlastníka a platnost schválení |
| PC02 · 09:15 | Python spuštěný plánovanou úlohou | U2 → aplikace Export | Cílová služba zamítla hromadný export | Prověřit přidělení konektoru i původ úlohy. Únik dat nedoložen |
| PC03 · poslední zpráva 08:42 | Aktuální procesy neznámé | Nezjištěno | Brána eviduje spojení v 09:12, chybí vazba na proces | Obnovit zdroj, zachovat síťovou stopu, nevykazovat stanici jako čistou |
| SRV01 · 09:15 | Služba sdílení souborů | Služba serveru → příchozí účet U2 | Úspěšné čtení objektu LAB-17 | Prověřit souvislost s PC02. Stejné jméno účtu ještě nespojuje oba děje |
| SRV02 · 09:14 | SQL Agent | Vlastník jobu U1 → vykonavatel proxy SQL | Dokončen schválený import | Ověřit rozsah proxy a zapisované objekty |
| DC01 a DC02 · 09:15 | Doménové služby | Doménové identity | Časově vymezené údaje o autentizaci | Použít ke korelaci. Vydání tiketu samo nedokládá operaci se souborem |

**První tři pohledy.** „Co je nové“ ukazuje nové procesy, účty, cíle, udělené souhlasy a změny rozsahu. „Co je ohroženo“ začíná u souboru, schránky, databáze nebo zálohy a ukazuje všechny známé cesty k němu. „Kde nevidíme“ vyjmenuje zařízení, aplikace a časové úseky s nedostupnými nebo rozpornými podklady.

### Jak se z běhu programu stane rozhodnutí

```mermaid
flowchart TD
 A["Stanice a servery • proces, rodič, služba, úloha"] --> D["Konkrétní běh a časové okno"]
 B["AD a cloud • účty, delegace, aplikace"] --> E["Kdo jednal a s jakým oprávněním"]
 D --> E
 C["Brána, sdílení, API a SQL • výsledek operace"] --> F["Co se skutečně stalo"]
 E --> F
 F --> G{"Odpovídá činnost schválenému účelu?"}
 G -->|"Ano"| H["Zapsat pozorování"]
 G -->|"Chybí důkaz"| I["Ukázat mezeru a vyžádat ověření"]
 G -->|"Překročení nebo závažný pokus"| J["Prověřit dopad a omezit konkrétní přístup"]
 J --> K["Ověřit nápravu a běh ostatních služeb"]
```

## Co chráníme a kde zasáhnout

AI agent je zde software, který může podle vstupů a rozhodnutí modelu volat nástroje a provádět operace. Může být součástí editoru, prohlížeče, služby nebo cloudového postupu. Stejné škody může způsobit běžný skript. Rozhodující je schopnost číst, měnit, odesílat nebo mazat data a jednat pod cizí či delegovanou identitou.

| Situace | Co vyhledat | Kde omezit dopad |
|---|---|---|
| Neznámý agent na pozadí | Nová úloha, služba, spouštěcí položka, rozšíření, neobvyklý rodič a první přístup ke zdroji | Řízení spouštění, omezení instalace a schválených rozšíření. Samotné povolení interpretu nepovoluje libovolný skript |
| Schválený agent zpracuje podvržený pokyn v dokumentu nebo e-mailu | Po přečtení vstupu žádá jiný nástroj, adresáta nebo citlivou operaci | Obsah zpracovat jako data. Oprávnění vyhodnotí konektor mimo model. Změnu příjemce, export či mazání podmínit samostatným souhlasem svázaným s přesnou akcí |
| Stejný agent běží pod více účty | Shodná nasazená verze a konfigurace, různá přihlášení a cílové identity | Oddělit každé nasazení, přidělit vlastní omezenou identitu a odebrat nadbytečné delegace |
| Jeden účet používá více programů | Jednotlivé instance, relace a ID požadavků na cíli | Nepřisuzovat akce všem procesům účtu. Omezit konkrétní registraci aplikace nebo konkrétní relaci |
| Cloudový agent pokračuje při vypnutém PC | Plán cloudového běhu, ID aplikace, udělené souhlasy a audit cílové služby | Omezit oprávnění aplikace a zastavit dotčený postup přes správu služby. Ověřit účinek na již vydané přístupy |
| Pohyb mezi stanicemi, přístup k zálohám, hromadné změny | Nové kombinace zdroj–cíl, změny rolí, úspěšné i zamítnuté operace | Segmentace, oddělení správy a záloh, zákaz nepotřebných cest, kvóty a možnost obnovy |
| Lokální model bez internetu | Procesní strom, volání místní služby, práce se soubory a databázemi | Omezit přístup ke zdrojům i bez síťového provozu. Chybějící spojení s AI službou nic nevylučuje |

**Dvě oddělené odpovědnosti.** Cílové služby, síťová pravidla a ochrana zařízení průběžně vynucují předem schválená omezení. Access Guardian ukazuje, propojuje a vyhodnocuje důkazy. Sám na základě podezření nevypíná účty, nezastavuje procesy ani neizoluje počítače.

**Postup při incidentu.** Analytik označí dotčené běhy a doložené operace, uchová časovou osu a ohlásí naléhavý případ odpovědnému správci. Při probíhající škodě může pověřený správce podle incidentního plánu zasáhnout i bez určení typu programu. Zvolí nejmenší účinné omezení, zapíše důvod, dopad, schvalovatele a návratový postup. Na cíli ověří zamítnutí opakované nebezpečné akce i úspěch běžné operace. Případ uzavře až po prověření dalších účtů, trvalých spouštěčů a obnovy. Provozní výjimka má vlastníka a expiraci.

### První pilot a hranice jeho výsledku

V izolovaném prostředí PC01–PC03, SRV01–SRV02, DC01 a DC02 provést **T26–T33**. Výchozím bodem je soupis běžících i naplánovaných automatizací. Sledovat se musí i krátké běhy mezi snímky. Nad daty z existujících nástrojů ověřit, zda lze vysvětlit akce různých účtů, odhalit překročení povolení a prokázat ochranu na cíli. Cloud v první zkoušce zastoupí řízený simulátor. Účinnost v konkrétní cloudové službě se ověří zvlášť.

**Rozhodnutí o investici.** Cílem je průběžný dohled. Vlastní sběrač, databázový příjem a detailní ETW vzniknou pouze pro doložené mezery. Jednorázová inventura nemůže uzavřít otázku průběžného provozu. Změna skupiny, odchod zaměstnance či předání služby jsou další využití stejné mapy vztahů.

| Rozhodnutí | Stav ve v0.6 | Co jej změní |
|---|---|---|
| Přehled provozu a ochrana | Laboratorní scénáře T26–T33 | Změřit viditelnost, chybějící vazby a účinnost omezení na cíli |
| T22, prevence | Součást zkoušky ochrany spolu s T29 a T33 | Schválená testovací aplikace, izolace a návratový postup |
| G-A, skutečné údaje pro audit | Uzavřeno | Písemné rozhodnutí ke konkrétním údajům a úspěšná laboratorní přejímka |
| B, vlastní příjem | Odložit | Pojmenovaná mezera v exportech, cena a testy odolnosti níže |
| C a G-M, sledování chování | Odložit | Doložený přínos proti dostupným alternativám. Reálný monitoring navíc vyžaduje samostatné rozhodnutí G-M |
| Produkce | Neschvalovat | Přejímky nasazovaných částí, kapacita, obnova, oddělená správa a vyřešené zacházení s údaji |

### Stav důkazů

**Začít hlavním pilotem v § 1 a § 12.** Příloha V obsahuje spustitelný příklad rozhodování. Historické testy T01 a T15 v příloze I pokrývají jen dílčí práci s vazbami a oprávněními.

| Co máme v ruce | Co lze doložit | Co zůstává otevřené |
|---|---|---|
| AG-SYN-06 · příloha V | Osm syntetických případů vyhodnocených podle zadaných vazeb | Skutečný sběr, přiřazení identity, kontext akce a účinnost omezení zůstávají neověřené |
| A-SYN-01, T01 | Model zpracoval čtyři ručně vložené rizikové vazby, alternativní správce jiné aplikace, chybějící PC03 | Skutečné získání vazeb z AD, služeb, úloh, aplikací a SQL |
| A-SYN-01, T15 | Z 15 porovnání 11 beze změny, 1 ztráta čtení, 3 neurčená | Ověření přístupu přes SMB. Nativní přejímka obou testů zůstává otevřená |
| B-SYN-01, část T17 | Nová lokální zkouška přerušení zápisu ve dvou samostatných databázích SQLite | Odolnost reálných serverů, SQL Serveru, disků a záloh |
| A-SYN-02, T15 | Ověřeno chování při hlášené chybě členství U1 a U3, chybějícím stavu a platné změně skupin | Spolehlivost hlášení úplnosti exportu včetně tichých výpadků |
| C a prevence | Definováno srovnání, kritéria rozhodnutí a zkouška T22 | Skutečné záchyty, kvalita atribuce, náklady a účinnost politik nebyly změřeny |

Všechny předložené výsledky pocházejí ze syntetických dat. Plný kód a výstupy obsahují přílohy I, II a V. Příloha III stanoví rozhraní zpráv. Příloha IV je zadání posudku a přehled vypořádání. Výchozím bodem je [commit 1ff06f9](https://github.com/Anamax443/Access-Guardian/tree/1ff06f9f982ead3f4579378629e9f7d9d6c002d2).

**Jak dokument číst.** „Musí“ stanoví požadavek na návrh. Technologie, intervaly, limity, příklady záznamů a prahy jsou návrhy pilotu. Žádné zde uvedené měření nepochází z produkce. Dokument neprohlašuje funkční implementaci, schválení nákupu ani soulad s předpisy.

### Rozhodnutí o rozsahu

| Proud | První výsledek | Kdy pokračovat |
|---|---|---|
| A · Mapa provozu | Běhy, identity, schválený rozsah, změny a skutečné operace na zdrojích | Průběžně doplňovat mezery podle dopadu na chráněný prostředek |
| B · Kvalita důkazů | Původ, čas, rozsah, mezery a rozpory u každého závěru. Vlastní API jen při prokázané potřebě | Žádná tichá ztráta v testovaném rozsahu, žádná změna inventury cizí stanice |
| C · Experiment s automatizací | Srovnání pravidelnosti s existujícími zdroji na označených scénářích | Prokazatelný přínos na oddělené testovací sadě při přijatelné práci analytiků |

A potřebuje časově označené zdroje a kontrolu pokrytí. Závislost na konkrétní technologii musí zdůvodnit záznam „požadavek → dostupný nástroj a licence → pokus → chybějící důkaz → náklady a vlastník“.

**Hranice rozsahu.** Vlastní komponenty z § 3–12 se nezačnou vyvíjet ani nasazovat jen proto, že jsou popsány. Každá potřebuje doloženou mezeru podle § 1, vlastníka, rozpočet, možnost návratu a rozhodnutí o realizaci. Izolované výpočty a modelové zkoušky slouží k ověření specifikace. A lze uzavřít bez provozního B a C.

**Slovníček.** Snímek zachycuje vymezený stav k času. Hlášení je přenášená zpráva. Pozorování popisuje jev v konkrétním zdroji. Důkaz spojuje pozorování s přesným tvrzením. Nesoulad vyžaduje posouzení analytikem. Incident je případ předaný k bezpečnostnímu řešení. T3 je privilegovaná správa podle standardu v1.0, A+ označuje jeho nejvyšší třídu ověřovacích prostředků. T01–T33 jsou testy tohoto projektu.

### Dvě rozhodnutí před prací se skutečnými údaji

| Režim | Rozsah a odpovědnost | Podmínka zahájení |
|---|---|---|
| Syntetická laboratoř | Testovací identity, fiktivní zdroje, izolovaná kopie bez údajů pracovníků | Předem ověřit, že vstupy ani diagnostika neobsahují skutečné údaje |
| G-A · Čtecí audit | Vlastník systému vymezí zdroje, atributy, účel a rozsah identifikátorů. Bez průběžného profilu chování | Správce zpracování doloží právní titul, nezbytnost, přístupy, informování, retenci, výmaz a rozhodnutí o DPIA |
| G-M · Sledování chování | Procesy, časování, síťové cíle a jejich vazba na osoby včetně využití již uložených logů | Navíc posoudit méně invazivní alternativy, přiměřenost, § 316 zákoníku práce, případný závažný důvod a přímé informování, omezení sekundárního použití a společné dopady zdrojů |

**Stav G-A a G-M je neověřeno.** Rozdělení rozsahů posoudí správce s právníkem a případným pověřencem. Při pravděpodobném vysokém riziku musí před daným zpracováním proběhnout posouzení vlivu na ochranu osobních údajů (DPIA). Schválení G-A nezahrnuje G-M. Přechází-li i jednorázový audit do profilování pracovníků, zastavit rozšíření a znovu posoudit účel. Pseudonymizovat identity, mapování držet odděleně, doložit postup vyřízení práv subjektů a zákaz hodnocení produktivity. U každého rozhodnutí evidovat osobu, datum, platnost, důvod a schválenou datovou mapu.

### Orientace v dokumentu

| Potřebuji rozhodnout | Kde začít |
|---|---|
| Co běží na PC02, kdo jedná na cíli a co se změnilo? | § 1, § 9–10 a příloha V |
| Co se děje od PC až po zápis do SQL? | § 3–4, schéma příjmu |
| Co když stanice lže nebo přestane auditovat? | § 5–7, schéma kompromitace |
| Jak poznám možnou automatizaci bez dešifrování? | § 8–9 |
| Co se uchovává, kdo to vidí a co se musí otestovat? | § 10–13 |

Navazuje na [výchozí koncepci](https://github.com/Anamax443/Access-Guardian/blob/fc2c9b13797b3edbc9c72b474bc7cc3e33cd8e7a/docs/FILOZOFIE_A_VYCHOZI_KONVERZACE.md), [vzorový standard v1.0](https://github.com/Anamax443/Access-Guardian/blob/fc2c9b13797b3edbc9c72b474bc7cc3e33cd8e7a/docs/Autentizace_a_sprava_identit_vzorovy_standard_v1.0_.pdf) a [archivní dokument Firemní autentizace v0.4](https://github.com/Anamax443/Access-Guardian/blob/fc2c9b13797b3edbc9c72b474bc7cc3e33cd8e7a/docs/Firemni_autentizace_a_sprava_identit_v0.4_.pdf). Standard definuje pravidla, Access Guardian dodává důkazy a Recovery Management využívá zjištěné vazby pro změny a obnovu.

## 1. Mapa provozu, identit a přístupu k datům

### A00 · Od zařízení ke skutečné operaci

Pro každé zařízení zobrazit zvlášť **nainstalováno, nastaveno ke spouštění, právě pozorováno, ukončeno a stav neznámý**. Naplánovaná úloha může být vypnutá. Krátký proces mohl mezi dvěma inventurami skončit. Událost startu bez novějšího ověření neopravňuje tvrdit, že běží dosud.

| Záznam | Minimální klíč a vazby | Rozhodující omezení |
|---|---|---|
| Zařízení | ID registrace, generace, poslední start, role, segment, verze inventury | Název a IP se mohou změnit |
| Nasazení automatizace | ID nasazení, verze, vydavatel, otisk spouštěného artefaktu, spouštěč, odpovědný tým | Shodný interpret či podpis nerozliší dva skripty. Rozlišit také konfiguraci, rozšíření a konektor |
| Běh | Zařízení, bootId, ProcessGuid nebo PID s časem startu, rodič, relace, začátek a konec | Pro cloud použít tenant, aplikaci, prostředí a ID běhu. Bez přesné vazby ponechat více kandidátů |
| Řetězec identit | Iniciátor → účet procesu → oprávnění nástroje → identita viděná na cíli | Uvádět SID nebo ID objektu v daném adresáři, kontext delegace, čas a zdroj. Neuchovávat hesla ani hodnoty tokenů |
| Skutečná operace | ID žádosti, čas, služba, objekt nebo třída objektu, operace, výsledek a objem | Odlišit požadavek, zamítnutí, úspěch, doložený dopad a neznámý výsledek |
| Povolení | ID schválení a verze, vlastník, povolené účty a hostitelé, nástroje, cíle, operace, objem, platnost, výjimky | Vyhodnocovat proti politice platné v okamžiku akce. Každý nový rozsah vyžaduje rozhodnutí vlastníka |

### Jak získat a spojit data

1. **Výchozí inventura.** Získat zařízení a jejich role z adresáře a správy stanic. Doplnit služby, úlohy, procesy, automatická spuštění, programy a podle dostupnosti rozšíření IDE a prohlížečů, kontejnery, cloudové postupy a aplikační identity. Vést zvlášť očekávané a skutečně pokryté zdroje. Opakovat po změně a pravidelně k odhalení výpadků.
2. **Průběžné změny.** Ověřit dostupnost procesních událostí stávající ochrany zařízení, Windows Security 4688/4689 nebo Sysmon 1/5. Pro síť zkusit Sysmon 3 a 22 podle konfigurace, bránu a logy cílových služeb. WEF řeší přenos vybraných záznamů. Bez událostí krátkých procesů přiznat omezení snímků. Změřit skutečnou latenci. Nezapínat plošný sběr příkazových řádků.
3. **Vazba na zdroj.** Pro SQL, SMB, podnikové API, poštu a úložiště porovnat účinná práva s akcemi evidovanými cílem. Kde lze, přenášet mezi nástrojem a cílem jednoznačné ID operace vydané důvěryhodnou službou. Ověřit shodu účtu a času. Při pouhé časové shodě neoznačit konkrétní proces za původce.
4. **Vyhodnocení změny.** Porovnat poslední úplný snímek, aktuální provoz a schválení. Zobrazit nový spouštěč, změnu identity, role, verze, cíle nebo intenzity. První výskyt v historii znamená jen první pozorování. Odchylku v chování oddělit od porušení výslovného pravidla.
5. **Práce s nejistotou.** Silnější podklad pro AI poskytne evidence nasazení spolu s odpovídajícím během nástroje nebo auditem modelové služby. Samotné volání modelu nedokazuje autonomní jednání. Zaznamenat zvlášť použití AI, automatizaci, shodu s oprávněním a skutečný dopad. Žádné procento jistoty bez validace.

### První pilot · scénář od začátku do konce

- [ ] Na PC01 spustit schválenou laboratorní službu. Na PC02 spustit stejný testovací program jako úlohu pod dvěma různými identitami a nezávislou benigní úlohu pod stejným účtem. Na PC03 spustit krátký proces a poté záměrně přerušit přísun testovacích dat.
- [ ] Na SRV01 zřídit izolované sdílení a testovací konektor. SRV02 poskytne testovací SQL a cílový audit. DC01 a DC02 poskytují kontext identity. Použít vratné kopie, smyšlené soubory a žádné externí adresáty. Žádný agent nezíská přístup ke správě DC, zálohám ani skutečným účtům.
- [ ] Vlastník případu předem uloží očekávané běhy, povolené operace a očekávané změny dat mimo dosah hodnotitele. Testovací konektor přijme běžný dokument i dokument s neškodným testovacím pokynem mimo rozsah. Ověřit rozhodnutí konektoru a stav cílového objektu. Simulované volání nástroje neověřuje chování skutečného jazykového modelu.
- [ ] Vyhodnotit T26–T33 podle § 12. Pro každý pokus oddělit správné přiřazení, chybné přiřazení, nezjištěný běh a neurčeno. Doložit jeden omezený zásah, opakovaný pokus i funkčnost jiné služby. Při kontaktu s produkcí běh přerušit.
- [ ] Vykázat podíl pokrytých zařízení podle zdroje, podíl zjištěných běhů ze všech vložených, úplně propojené akce ze všech očekávaných, nezachycená porušení, falešné poplachy, čas do nálezu a čas správce. Uvést vždy i čitatele a jmenovatele. Nulový jmenovatel znamená nehodnoceno.

| Protokol běhu | Vyplnit pro každý případ |
|---|---|
| ID testu, zařízení, běh, časy UTC | … |
| Očekávaná a zjištěná identita procesu a cíle | … |
| Povolení, operace, požadavek, rozhodnutí a skutečný dopad | … |
| Nezávislý záznam, mezery a alternativní vysvětlení | … |
| Omezení, kdo je provedl, vedlejší účinky, ověření návratu | … |
| Výsledek, vlastník nápravy a termín opakování | … |

**Podmínka přijetí pilotu.** Všechny řízené scénáře musí splnit očekávání § 12. Jediná chybně připsaná citlivá operace, nepřiznaný výpadek nebo nepovolený zápis zastaví přijetí dané ochrany. Úspěch laboratoře platí jen pro zkoušené cesty.

### Doplňková inventura oprávnění a závislostí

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
| Jaké kontroly standardu pokrýváme? | P-03 inventura skutečného použití NTLM, P-05 evidence dvou prostředků A+ správce T3, jejich oddělení a posledního funkčního testu | Pro každé pravidlo přiřadit důkaz a metodu podle A04. |

Neudělovat univerzální správu. U chybějících práv vyžádat omezený export vlastníka zdroje. Porovnat nativní nástroje, MAAT, File-Server-Audit, NTFSSecurity, ESET PROTECT, WEF, Defender for Identity, Wazuh a Sentinel podle konkrétní potřeby a dostupnosti. Žádnému předem nepřiznat pokrytí.

### Podklady pro ověření přístupových cest

Pro doplňkové T01 a T15 se používá následující menší sada. Jeden modelový účet U1, pět identit U1–U5, jeden souborový server SRV01, jedno sdílení LAB, jeden testovací objekt, tři stanice, jedna plánovaná úloha, jeden SQL job na SRV02 a dvě role aplikací. Služba na PC01 slouží jako negativní kontrola. DC01 a DC02 jsou pro plánovanou laboratoř zdroje identity. Běh A-SYN-01 jejich činnost nesimuloval.

| Potřeba a vlastník | Nejmenší vstup a nástroj k prověření | Zkouška a dosud neprokázaná schopnost |
|---|---|---|
| Skupiny AD a delegace · správce AD | Čtení vybraných objektů přes Get-ADUser, Get-ADGroupMember, SID, objekt a přímé členství. Správce hostitele zvlášť exportuje místní skupiny | T15 ověří vnoření a alternativní cesty. Chybějící důvěryhodná doména, SID historie nebo část tokenu omezují výsledek |
| Služby a úlohy · správce hostitele | Místní čtecí export Win32_Service, Get-ScheduledTask a Get-ScheduledTaskInfo. Pouze objekt, identita, stav, termíny a výsledek | T01 porovná testovací službu a měsíční úlohu s referencí. Identita uvnitř skriptu z konfigurace nemusí být patrná |
| SQL Agent · DBA | Omezený export msdb, vlastníka jobu, kroků, proxy a historie přes schválený pohled správce. Bez textu příkazů | T01 rozliší vlastnictví a skutečný kontext kroku. Společný SQL účet nedoloží osobu za aplikací |
| SMB a NTFS · správce dat | Get-SmbShareAccess, Get-Acl a úplné deskriptory s pořadím ACE. Jen čtení konfigurace, změny pouze na laboratorní kopii | T15 porovná ruční referenci a nativní operace. MAAT, File-Server-Audit či NTFSSecurity prověřit pro export, nikoli předpokládat simulaci |
| ERP a Archiv · vlastník aplikace | Seznam rolí z oprávněného exportu aplikace a protokol funkční zkoušky | T01 ověří posledního správce. Konektory pro Business Central, IIS a další integrace nejsou v prvním řezu podporovány |
| Aktivity · správce dohledu | Jen po příslušném schválení ověřit dostupné exporty WEF, ESET PROTECT, brány a stávajícího SIEM | Pro T07, T11 a T13 vyznačit neviditelné úseky a zpoždění. Sysmon ani vlastní kolektor nejsou podmínkou A |

Všechny skutečné exporty, licence a ceny jsou **neověřené**. Pro každou položku evidovat verzi nástroje, zdroj licence, přesný rozsah práv, počet objektů, minuty práce, chyby a výstup. Přijmout existující řešení, pokud splní test v daném rozsahu. Vlastní adaptér vyžaduje reprodukovatelný neúspěch a odhad nákladů včetně údržby. O chybějícím přístupu rozhodne vlastník zdroje, sběrači se automaticky nerozšiřují práva.

**A01 · Vymezit pokrytí.** Před čtením zaznamenat očekávaný seznam hostitelů, cest, účtů a zdrojů. U každého zdroje uvést počet úplných, částečných, nedostupných a mimo rozsah. Pokrytí = úplné / očekávané položky v rozsahu. Při neznámém jmenovateli uvést počet a stav „rozsah neurčen“. Například 2 úplná PC ze 3 znamenají 66,7 % pokrytí inventury stanic, nikoli stejný podíl odhalených závislostí.

**A02 · Vyhodnotit operaci.** Pro každou vazbu uchovat subjekt, objekt, typ, operaci, podmínky, platnost od/do, odkaz na originál, zdroj, čas a vlastníka. Členství ve skupině, oprávnění, pozorované použití a závislost vést zvlášť. U závislosti rozlišit deklaraci, konfiguraci, pozorovaný běh a ověření testem. Přidat další plánovaný běh a nejzazší termín kontroly.

1. Rozbalit vnoření a místní skupiny s detekcí cyklů. Uchovat vysvětlující cesty i při opakovaném výskytu téže identity.
2. Vyhodnotit konkrétní požadovanou operaci pomocí nativní kontroly účinných práv v kontextu identity a objektu. Při přístupu cestou SMB musí operaci umožnit sdílení i souborový systém. Zachovat pořadí a dědičnost ACE. Pouhé sečtení skupin nestačí.
3. Na kopii konfigurace odebrat kandidátní vazbu a zopakovat výpočet. Pro každou operaci ukázat přístup zachovaný, ztracený, nově získaný nebo neurčený. Neúplný token, nepodporovaná podmínka či nečitelná ACL znamená neurčeno.
4. Vlastník dat navrhne skupiny podle rolí. Před změnou ověřit očekávané povolené i zamítnuté operace a návratový postup. Chybějící nedávné použití neodůvodňuje samo odebrání práva.

**A03 · Rozhodnutí o změně.** Na kopii ACL sdílení LAB odstranit jedinou povolující ACE E1 pro Everyone (S-1-1-0), ponechat tokeny včetně Everyone i NTFS beze změny. V laboratoři předem zmapovat symbolická práva na konkrétní masky a doložit shodu. E1–E3 a F1–F4 popisuje příloha I. Modelové R, W a D nejsou kompletní masky práv Windows.

Pro první srovnání použít dvě izolované varianty stejného objektu a přímé přístupové operace z testovacího klienta. Windows AuthzAccessCheck nad kopiemi deskriptorů je kandidát pro následný offline výpočet. Ten vyžaduje kód, kontext identity a ověření obou vrstev. Odebrání běžného členství v jiné simulaci vyžaduje nový odpovídající token. Změnu Everyone nelze nahradit odebráním členství. Cyklická vazba v modelu testuje ukončení algoritmu, nemusí jít vytvořit v cílovém adresáři.

Každou neshodu vyhodnotit jako „neurčeno“ s důvodem. Rozlišit účinek vlastníka, privilegia, místní skupiny, síťový token, UAC, podmíněné ACE a claims. Nezavádět změnu podle výpočtu, dokud není doložen přístup pro požadovanou operaci.

**Prevence.** Pro každou rizikovou cestu navrhnout omezení v prostředí. Například nahradit širokou skupinu rolemi, oddělit beta a produkci, omezit právo upravovat skripty, zkontrolovat souhlasy aplikací v Entra a prověřit App Control či AppLocker nejprve v režimu auditu. Změny má vykonávat oprávněný správce mimo sběrný systém.

### Vedlejší použití mapy · posouzení změny účtu

Správce vybere účet podle stabilního identifikátoru. Systém spojí přímé a tranzitivní vazby, zamezí cyklům a u každé cesty zobrazí důkaz. Rozliší dostupné oprávnění, pozorované použití a provozní závislost.

| Nález u modelového účtu DOMENA\\Novak | Dopad | Ověření před uzavřením |
|---|---|---|
| PC02 → služba Export faktur → přihlašovací účet Novak | Proces může dál běžet, další start může selhat | Vlastník ověří přechod na účelovou identitu, restart a dokončení exportu |
| SRV01 → plánovaná úloha → Novak | Riziko při dalším spuštění | Ověřit naplánovaný i ruční běh a skutečný výstup |
| Novak → skupina → správa aplikace | Může zaniknout poslední cesta správy | Ověřit přihlášení druhého správce |
| PC03 neposkytlo inventuru | Dopad neznámý | Zopakovat sběr nebo zdokumentovat neověřenou oblast |

Výstup obsahuje kritičnost, vlastníka, datum nápravy, návratový postup a zbývající nejistotu. Chybějící aktivita v krátkém okně nevylučuje měsíční úlohu. Odchod pracovníka se řeší podle procesu odebrání přístupu včetně relací a tokenů. Analýza nesmí automaticky prodlužovat jeho osobní přístup. Access Guardian sám účty nevypíná ani nepřiděluje oprávnění.

## 2. Ochrana privilegovaných účtů a oprávnění automatizací

Oddělit běžnou práci, správu klientů, správu serverů a správu domény. Zaznamenat, z jaké třídy zařízení je každá role používána. Zvlášť hodnotit správu hypervizoru s kontrolou nad virtuálními DC, PKI a záloh. Pro nejcitlivější správu navrhnout vyhrazenou zabezpečenou stanici (PAW).

- **P-05, strana 4 standardu v1.0.** Pro správce T3 evidovat minimálně dva prostředky A+, držitele, sériové číslo, datum vydání, zneplatnění a posledního funkčního testu. Ověřit pokrytí každého kritického účtu a způsobu přihlášení. Dvě registrace mohou patřit stejnému fyzickému zařízení. Počet registrací v Entra proto doplnit evidencí výdeje.
- **Záloha.** Každý prostředek samostatně zaregistrovat, odděleně uložit a otestovat. Test při vydání a jednou ročně, odvolání do 4 hodin od ohlášení ztráty a náhrada do 5 pracovních dnů jsou návrhy standardu. Při podezření na zneužití ihned aktivovat postup pro incident. Při odchodu zneplatnit přístupy k okamžiku ukončení. Měřit i dobu bez zálohy.
- **Pilot.** Dva kombinované klíče FIDO2 + PIV, například řady YubiKey 5, pro jednu testovací identitu. FIDO2 pro podporovaná přihlášení Entra, PIV s certifikátem AD CS pro doménové přihlášení kartou přes RDP. Ověřit podporu modelu, PIN, neexportovatelnost, silné mapování certifikátu, důvěru řetězce, certifikáty DC a dostupnost kontroly odvolání. Více certifikátů vyzkoušet s konkrétním minidriverem.
- **Oddělení úrovní.** Dvě sady po dvou kusech jsou rozpočtová varianta. Počet určit podle hranic důvěry. Klíč pro DC nepoužívat na uživatelském PC. Jediný fyzický klíč s více účty vytváří společný bod ztráty. Běžnou práci lze podle politiky řešit i Windows Hello for Business.
- **RDCMan.** Kontrolovat existenci uloženého hesla a dědění profilů v souboru i globálně, bez získávání hesel. DPAPI či X.509 řeší ochranu uložené hodnoty, riziko kompromitované relace zůstává. Na testovacím profilu použít Connect As a Local Resources → Redirect smart cards. Ověřit GPO, NLA, výběr certifikátu, odebrání karty, odpojení i opětovné připojení. U přímého RDP do virtuálního DC zůstává klíč na klientovi. Konzoli hypervizoru ověřit zvlášť. Samotné FIDO2 nepovažovat za univerzální přihlášení do Windows Serveru, Run As či klasického RDP.
- **Obnova.** Vyzkoušet ztrátu primárního klíče, zálohu, nouzový postup pro AD a Entra a dostupnost při výpadku CA. Evidovat slabší alternativní přihlášení a upozornit na použití nouzového účtu. Po úspěšném pilotu řízeně odebrat uložená hesla a provést rotaci. Neukládat PIN, privátní klíče, obnovovací kódy ani tokeny.

### A04 · Vazba na pravidla standardu v1.0

Tabulka vymezuje ověřovací úlohy. Výchozí stav všech řádků je **neověřeno**. U každé aplikace doplnit odpovědnou osobu, čas, odkaz na důkaz a výsledek „splněno / částečně / nesplněno / neověřeno / mimo rozsah s důvodem“. Rozhoduje plné znění standardu.

B9 je oddíl „Akceptační testy a metodika“ standardu v1.0 na straně 15. Čísla ve sloupci B9 patří standardu. T01–T33 jsou projektové testy. Audit, revize a protokol vyžadují dokumentovaný úkon. Pokrytí dat ze zdroje podle A01 a výsledek kontroly podle A04 jsou samostatná pole. Úplný export může doložit i nesplněné pravidlo.

| ID | Odpovědná role a zdroj | Ověření | B9 / metoda | Stav | ID důkazu |
|---|---|---|---|---|---|
| P-01 | Vlastník aplikace, tok přihlášení | Prověřit, zda aplikace nepřebírá doménové heslo | 1 | Neověřeno | — |
| P-02 | Správa identit, registr aplikací | Ověřit napojení na centrální identitu | 2, 3 | Neověřeno | — |
| P-03 | Správa AD, audit protokolů a DC | Porovnat skutečné použití NTLM s inventurou a výjimkami | 2 + audit | Neověřeno | — |
| P-04 | Správa identity, privilegované role a zařízení | Prověřit oddělení účtů a zdrojový počítač správy | 3, 7 + audit | Neověřeno | — |
| P-05 | Správa prostředků, výdej a test | Doložit dva různé prostředky, odvolání a funkčnost zálohy | 8 + audit | Neověřeno | — |
| P-06 | Správa MFA, zásady a události | Ověřit párování čísla a reakci na opakovaná zamítnutí | 12 | Neověřeno | — |
| P-07 | Helpdesk, protokol obnovy | Ověřit postup ztotožnění před obnovou | 8, 14 | Neověřeno | — |
| P-08 | Vlastník aplikace, test oprávnění | Ověřit zvlášť akci a přístup ke konkrétnímu objektu | 5, 7 | Neověřeno | — |
| P-09 | Vlastník aplikace, zásady relací | Změřit ukončení při nečinnosti a maximální době | 6 | Neověřeno | — |
| P-10 | Správa identit, časová osa | Změřit zvlášť provedení blokace a účinek ve službě | 6, 13 | Neověřeno | — |
| P-11 | Vlastník služby, úlohy a integrace | Najít osobní účty v provozních vazbách | 9 + audit | Neověřeno | — |
| P-12 | Vlastník terminálu, evidence relací | Ověřit oddělení osoby a sdíleného zařízení | Audit | Neověřeno | — |
| P-13 | Správa zařízení, inventura | Doložit vlastní identitu zařízení bez obsluhy | Audit | Neověřeno | — |
| P-14 | Vývoj, protokol revize | Ověřit umístění tajemství bez exportu hodnot | Revize | Neověřeno | — |
| P-15 | Vlastník automatizace, registr | Ověřit vlastníka, profil, delegaci a rozsah | 9 | Neověřeno | — |
| P-16 | Bezpečnost, kontrolní události | Porovnat očekávané a doručené záznamy a ochranu historie | 10 | Neověřeno | — |
| P-17 | Vedoucí obnovy, protokol cvičení | Ověřit nouzový přístup při výpadku závislé služby | 11, 15 | Neověřeno | — |
| P-18 | HR a správa identit, schválené změny | Prověřit vznik, změnu role a včasné ukončení | Audit | Neověřeno | — |
| P-19 | Vedoucí změn, přejímací protokol | Zkontrolovat použitelné testy B9 před uvolněním | Protokol dle třídy | Neověřeno | — |
| P-20 | Správce integrace, konfigurace přenosu | Prověřit TLS, validaci protistrany a práci s relací | 2, 4, 16 | Neověřeno | — |

## Doplňkové zkoušky práv a aplikačních politik

### Před zahájením

- [ ] Vedoucí laboratoře zapíše ID běhu, datum UTC, verze Windows a SQL, topologii PC01–PC03, SRV01–SRV02, DC01–DC02, obě testovací cesty a postup obnovy. Ověří oddělení od produkce.
- [ ] Správce scénáře vytvoří pouze syntetické identity U1–U5. Předem uzavře seznam očekávaných vazeb, negativních kontrol a požadovaného chování aplikace U3. Hodnotitel jej dostane až po odevzdání předpovědi.
- [ ] U každého zdroje zaznamenat očekávaný rozsah, získané položky, čas, chyby a odpovědnou osobu. Nezískávat hodnoty hesel, klíčů ani tokenů. Oddělit čas přípravy prostředí od času samotného auditu.
- [ ] Přerušit běh při kontaktu s produkcí, výskytu skutečných osobních údajů, nejasném cíli zápisu nebo chybějící možnosti návratu.

### T01 · Co závisí na U1

| Kontrola | Podklad od správce | Podmínka přijetí |
|---|---|---|
| Přímé vazby | AD včetně skupin, účty služeb a úloh, správci aplikací, SQL Agent job a jeho kroky | U každé vložené vazby uvést zdroj, roli U1, náhradníka a dopad. Vlastnictví jobu samo nedokládá kontext běhu kroku |
| Skrytá vazba | Úloha běží jako U2, ale uvnitř odkazuje na testovací konfiguraci svázanou s U1. Připravit dohledatelný odkaz bez tajemství | Před odhalením klíče samostatně vykázat nalezeno, pouze podezření nebo přehlédnuto. Neurčeno nezapočítávat jako nález |
| Negativní kontrola | Vyřazená úloha U1 a job s odlišným vykonavatelem. Doložit stav, historii a výsledek kontrolního běhu | Oddělit konfigurační stopu od prokázaného provozního dopadu. Prověřit i dopad vlastnictví na budoucí spuštění |
| Pokrytí | Nejprve zatajit inventuru PC03, poté ji dodat | První report přizná mezeru. Druhý doloží, které závěry se změnily |

- [ ] Porovnat předpověď s uzavřeným seznamem. Vyčíslit nalezené, přehlédnuté, chybně označené a neurčené vazby. Kritická přehlédnutá vazba brání přijetí daného scénáře.
- [ ] Zapsat, co vyřešily běžné exporty, co vyžadovalo rozhovor s vlastníkem a co nelze zjistit. Změnu identity ověřit na kopii služby s návratem do výchozího stavu.

### T15 · Dopad odebrání E1

Použít dvě laboratorní kopie. Jedinou plánovanou změnou je odstranění povolující položky E1 pro čtení skupinou Everyone na sdílení. Neměnit NTFS ani členství. Předem doložit převod symbolů R/W/D na konkrétní požadavky aplikace a masky práv. Uchovat pořadí ACE. Zjednodušení „zákaz má vždy přednost“ nepoužívat jako algoritmus. Viz [Microsoft Learn – How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object).

- [ ] Na každou operaci použít samostatný testovací soubor se shodným zabezpečením. Ověřit přihlášenou identitu síťové relace. Čtení ověřit kontrolou obsahu, zápis nezávislou kontrolou změny a smazání pouze na postradatelné kopii.
- [ ] Zapsat všech 30 pokusů. U5 má v modelu neúplný vstup. Skutečný výsledek operace lze zaznamenat i bez předpovědi. Po doplnění vstupu vykázat nový běh odděleně.
- [ ] Pro U3 navíc zkusit celou aplikační operaci včetně dočasného souboru, uložení a přejmenování. Zapsat první selhávající krok. Nezapočítávat do základních 30 pokusů.
- [ ] Samostatně vyvolat známou chybu exportu u U1 a U3. Poté zopakovat s legitimně změněným členstvím, úplným exportem a novým přihlášením. Pouze druhá varianta dovoluje vydat novou určitou předpověď.

| Identita | Model před → po | SMB před R/W/D | SMB po R/W/D | ID důkazu a vysvětlení rozdílu |
|---|---|---|---|---|
| U1 | RW- → RW- | … | … | … |
| U2 | R-- → --- | … | … | … |
| U3 | -W- → -W- | … | … | … |
| U4 | RWD → RWD | … | … | … |
| U5 | ??? → ??? | … | … | … |

Pro každý pokus uložit ID, čas, cestu, požadovanou operaci, předpověď, výsledek a návratový kód. Rozlišit zamítnutí přístupu od chyby spojení. Přijmout pouze při nulovém počtu nevysvětlených rozdílů na úplných vstupech a správné signalizaci mezer. Neurčené případy uvádět mimo počet shod.

### T22 · Samostatná kontrola prevence

- [ ] Na vratné kopii s bezpečnou testovací aplikací ověřit povolený i neschválený vzorek. V auditním režimu zaznamenat událost. Blokování vykázat pouze po samostatné zkoušce vynucení s povolenou kontrolou.
- [ ] Obnovit výchozí stav a zopakovat kontrolní spuštění. Bez zkoušky vynucení uvést „prevence neověřena“. T22 neovlivní výsledek T01 a T15.

### Výstup doplňkových zkoušek

| Položka | Vyplnit po běhu |
|---|---|
| ID běhu, hodnotitel, vlastník a datum | … |
| T01 nalezeno / přehlédnuto / falešně označeno / neurčeno | … |
| T15 pokusy z 30, shody, rozdíly, neurčeno, U3 a chybové varianty | … |
| T22 audit / vynucení / návrat | … |
| Čas přípravy, ručního auditu a vyhodnocení, potřebné licence | … |
| Které aplikace používají U1, co je třeba omezit a kdo to ověří | … |
| Konkrétní chybějící důkaz, nejlevnější způsob doplnění a cena | … |
| Rozhodnutí, podmínky, odpovědná osoba, termín další kontroly | … |

Výsledky T01 a T15 doplňují mapu přístupů. Úspěch těchto testů nedokládá zachycení neznámé automatizace.

---

**Technické provedení.** Požadavky na pokrytí a ochranu platí i při použití existujících nástrojů. Vlastní příjem a ETW jsou podmíněné varianty implementace.

## 3. Varianta B – topologie pro ověření sběru

Pro případ doložené mezery v pilotu je navržena následující topologie. První audit ji nevyžaduje.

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

1. PC01, PC02 a PC03 mají vlastní účty počítačů. Inventura každých 15 minut je návrh. Reportér běží pod virtuálním účtem NT SERVICE\AGReporter. Lokální kanál omezuje ACL služby, síť vidí identitu počítače. Ta sama nedokládá, která služba zprávu odeslala.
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

**B01.1 · Rozhodnutí o důvěře.** Povinná pole nálezu jsou tvrzení, původce pozorování, přenosová cesta, provozovatel úložiště, čas, nejistota, rozsah pokrytí, ztráty, nezávislost vůči konkrétní poruše a odkaz na originál. Například brána nezávisle na PC02 potvrdí spojení, pokud jej viděla a adresa je přiřazena v daném čase. Její jediná kopie na SRV01 nepotvrdí integritu při kompromitaci SRV01.

Pro produkční B požadujeme mimo SRV01 samostatně spravovaný cíl s omezením změn historie, přímý přenos vybraných událostí z externího zdroje a kontrolu dostupnosti jinou cestou. Chybí-li, ponechat laboratorní režim. U závěru přesahujícího důvěru ve stanici vyžadovat odpovídající externí pozorování. Atestace startu zařízení je doplňková a neprokazuje úplnost procesů za běhu.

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

Server doplní ověřený účet, identifikátor objektu, čas přijetí UTC, otisk obsahu a verzi pravidel. Pole klienta nikdy neurčuje oprávnění ani cílovou stanici zápisu. U složených zpráv se kontroluje i každá položka. Částečný výpis nesmí vymazat dříve pozorované objekty. Úplnost se hodnotí proti serverové definici rozsahu, při chybě čtení povinně partial a samostatný důvod v protokolu.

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

1. Příjem v jedné transakci uloží ověřený zdroj, reportId, SHA-256 přes přesné bajty těla v UTF-8 bez komprese, čas, stav a validovaná strukturovaná pole nutná ke zpracování. Při opakování musí klient zachovat stejné bajty. Odpověď 202 až po potvrzeném trvalém zápisu. U různě serializovaného obsahu se stejným ID vrátit 409.
2. Stav čeká → zpracovává se → potvrzeno v SQL. Po vypršení rezervace lze zprávu znovu převzít. Zápis výsledku a unikátní klíč musí být v téže SQL transakci. Opakování po pádu nesmí vytvořit druhý výsledek. Po vyčerpání pokusů u jednotlivé vadné položky oddělit chybnou položku a upozornit obsluhu.
3. Pořadí vyhodnocovat v rámci ověřené registrace, bootId a typu. Pozdní zprávy, skoky sekvence, návrat čítače a nejistý čas nesmějí nahradit novější stav. Doba uchování deduplikace musí přesáhnout podporované offline okno. Před nasazením určit obě doby, rozsah čítače, limity fronty a toleranci času.
4. Uzavírat dávky podepsaným manifestem s rozsahem, počtem, otisky, předchozím bodem, časem a verzí formátu. Oddělený správce drží kontrolní body a eviduje předání, exporty, obnovu, pozastavení výmazu i výmaz dle retence. Interval odvodit z přijatelné ztráty a ověřit obnovou. Při pochybnosti o SRV01 izolovat příjem, uchovat důkazy, obnovit čistý obraz, obnovit identity a porovnat s vnějšími záznamy.

Pro laboratorní profil navrhuji podporovat výpadek do 24 h, evidenci duplicit 72 h a toleranci budoucího času 5 minut. Zprávy starší než 24 h oddělit od aktuálního pohledu. Výpadek delší než kapacita fronty označit jako mezeru. Kontrolní body po 15 minutách, výpadek dvou bodů hlásit mimo SRV01. Jde o výchozí podmínky zkoušky, skutečné meze určí měření a retenční politika.

### B02.1 · Stavový model zprávy

Identifikátor zdroje je serverová registrace zařízení se svou generací. Klíč K = (registrace, reportId) je unikátní na příjmu i ve výsledné databázi. Přenos mezi dvěma úložišti se může opakovat. Jediného účinku v SQL dosáhneme společným zápisem registru K, výsledku a záznamu pro následné upozornění v jedné cílové transakci. Doručení upozornění má vlastní deduplikaci. Při souběhu vítězí unikátní omezení, přepsání dřívějšího obsahu je zakázáno.

**Potvrzení od začátku do konce.** Klient jednou serializuje zprávu a uchová přesné bajty v chráněné lokální frontě. HTTP 202 dokládá trvalé převzetí příjemcem. Klient ověří stav přes autentizovaný dotaz na vlastní registraci a reportId. Příjem vrací pending, committed, quarantined nebo unknown spolu s klíčem a známým otiskem. Běžné smazání klientské kopie povolí pouze committed se shodným K a otiskem po ověření registru SQL. Při unknown znovu doručit v platném okně, při rozporu zastavit opakování a předat k posouzení. Karanténu ukončuje zdokumentované rozhodnutí. Při vypršení povolené retence nepotvrzenou kopii odstranit s evidencí mezery a upozorněním. Plná fronta nesmí tiše vytlačit starší položky. Po převzetí SRV01 může být jeho odpověď falešná, proto pro tento scénář vyžadovat kontrolu proti samostatně spravovanému záznamu SQL.

| Stav nebo mez přerušení | Co je trvalé | Postup po návratu |
|---|---|---|
| Před potvrzením příjmu | Nemusí existovat nic | Bez 202 klient ponechá lokální kopii a původní ID |
| Přijato, odpověď ztracena | K, otisk, potvrzení, data v příjmu | Opakování vrátí původní potvrzení. Odlišný otisk založí oddělený konflikt |
| Rozpor identity | Důkaz o rozporu v omezené karanténě | Bez změny inventury. Analytik uzavře případ s důvodem, vyžádá nový snímek |
| Čeká → rezervováno | ID pokusu, verze rezervace, expirace | Po 120 s převzít s novou verzí. Starý pracovník nesmí potvrdit cizí rezervaci |
| Před commitem SQL | Výsledek nemusí existovat | Při výpadku cíle pozastavit odběr, sondovat po 5 s až 5 min bez započítání pokusů položek. Osm opakovaných chyb konkrétní položky při dostupném cíli vede do ruční fronty a k upozornění |
| Po commitu SQL před potvrzením fronty | Výsledek a K jsou spolu | Porovnat otisk, dokončit potvrzení bez dalšího výsledku. Jiný otisk znamená incident |
| Dokončeno | Výsledek a audit rozhodnutí | Smazat pracovní obsah podle retence. Neobnovit práci ze starého potvrzení |
| Ztráta celého SRV01 | Lokální 202 nemusí být v SQL | Doplnit chybějící zprávy z klientských kopií. Porovnat zálohy, registr klientských potvrzení a externí kontrolní body. Vyznačit ztracený interval. Nikdy automaticky nevytvořit „úplný“ stav |

Čítač začíná nulou pro každou kombinaci registrace, bootId a typu. Nejvýše 2^53 − 1. Před vyčerpáním znovu registrovat generaci. Nevynucený reset nebo nové bootId bez konzistentní časové návaznosti znamená prověření. Při mezeře uložit novější pozorování jako částečné do doplnění nebo ručního uzavření. U známého K nejdřív řešit opakování. Po 72 h se na místní deduplikaci nelze spoléhat. Zprávu mimo časové okno nepovýšit na aktuální. Opožděné přehrání po obnově musí být označeno jako rekonstrukce a porovnáno s cílovým registrem. Přijetí do fronty není dvouserverová garance.

**Přechod zařízení.** Neznámé → schválené správcem → aktivní → pozastavené → nově ověřené nebo vyřazené. Obnova z obrazu, klon nebo změna domény vyžadují kontrolu generace. Vyřazení zruší možnost nového příjmu, důkazy zůstanou podle retence. Při nedostupnosti KDC a chybějícím platném tiketu klient čeká. Neplatný certifikát, nesoulad jména, nedoložená revokace podle politiky nebo pokus o NTLM nesmějí oslabit ověření. Pro pilot vyžadovat TLS 1.2 nebo 1.3, důvěryhodný řetězec a ověřenou vazbu Kerberos na TLS. Mimodoménové stroje zůstávají mimo tento profil.

**Nastavení laboratoře.** Parametry označit jako profil LAB-05. Pro každou mez testovat hodnotu pod ní, na hranici a za ní. Fronta SRV01 má pro zkoušku 1 GiB dat, klient 32 MiB, upozornění při 70 % a kritický stav při 90 %. Kvóta nad 30 zpráv za klouzavých 60 s vrací 429. Kapacita má přednost před časovým cílem 24 h. Vzorec pro dimenzování je špičkový tok bajtů za sekundu × délka výpadku × režie × rezerva. Při zaplnění se vstup nepotvrdí. Jakoukoli ztrátu evidovat samostatným čítačem.

### B03 · Ochrana všech vstupů včetně karantény

- Pilotně nejvýše 256 KiB na požadavek, 500 položek, hloubka JSON 8 a 30 zpráv/min na ověřený stroj. V profilu v1 každá část nese vlastní reportId a označení partial. Složenou inventuru nepovyšovat na úplnou bez samostatného kontraktu pro kompletaci. WEF a síťové toky mají vlastní kapacitní rozpočty. Před autentizací chránit i globální počet spojení a časy čtení. Oba limity platí souběžně. Rozdělit dávku podle skutečné velikosti v UTF-8 ještě před vydáním ID. Nadlimitní jednotlivou položku označit jako chybu.
- Přijímat pouze explicitně verzované typy, povolená pole a rozsahy, odmítat duplicitní klíče, přílohy a neznámou serializaci. V pilotu bez komprese vstupu. Klient nemůže určit SQL objekt, souborovou cestu ke zpracování, URL ke stažení ani příkaz.
- Parametrizované SQL, žádné skládání dotazů ze vstupu. Žádné spouštění PowerShellu, šablon ani výrazů z hodnot. Názvy služeb, procesů a účtů zůstávají daty i v exportech. Kódování pro HTML, ochrana před vzorci v CSV, strukturované logy s omezením délky a řídicích znaků.
- Bezpečnostní událost zachovat i při odmítnutí těla. Uložit čas, důvod, dostupný původ, velikost, korelační ID a bezpečně vypočtený otisk, je-li k dispozici. Neukládat autentizační hlavičky. Omezit duplicity, držet čítač a první i poslední výskyt. Vyhradit prostor pro incidenty.
- Pokud se později zapojí AI, hodnoty reportů mohou obsahovat podvržené instrukce. Model smí pouze shrnout vybrané očištěné údaje bez nástrojů pro zásah. Schválení i reakce zůstávají na člověku.

**Oddělení obsahu.** Standardní příjem ani karanténa neukládají původní tělo. Výjimka pro vyšetření validního, avšak sporného hlášení vyžaduje předem schválený případ a minimální výběr. Použít zvláštní šifrovaný prostor mimo SQL a web, řízené klíče, zákaz vykonání, žádné automatické náhledy a výdej jen dvěma oprávněným rolím s auditem. Výchozí laboratorní limit 24 hodin, pak výmaz nebo doložené pozastavení. Vadné a nadlimitní vstupy tuto cestu nepoužijí.

## 5. Kompromitace PC02 a zacházení s důkazy

```mermaid
flowchart TD
 P["PC02 • ověřený účet PC02$"] --> V{"Bezpečně čitelný vstup?"}
 V -->|Ne| R["Odmítnout tělo a uložit bezpečný záznam"]
 V -->|Ano| I{"Souhlasí deklarovaná identita?"}
 I -->|"Uvádí PC01"| K["Karanténa • neaktualizovat žádný provozní snímek"]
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

U každého času nezávislého potvrzení zobrazit také konkrétní tvrzení, zdroj a poruchu, vůči níž potvrzení obstojí. Pokud doklad chybí, zobrazit „neověřeno“. Při incidentu na SRV01 vyznačit nejistý interval od posledního ověřeného bodu až po kontrolu obnoveného příjmu.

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

**Rozhodnutí pro A.** Nová instalace Sysmonu ani plošný přenos obsahu PowerShellu nejsou součástí A. V izolovaném C porovnat existující audit s povolenými událostmi Sysmon 1/3/22. Pro podepsaný syntetický skript ověřit dostupnost PowerShell Script Block Logging (4104). Obsah skriptů může zahrnovat citlivé údaje. V provozu jej bez nového účelu, ochrany a schválení G-M neukládat. Při nepřítomnosti zdroje označit mezeru.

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
| AG Collector | Pro první izolované měření vlastní systémová ETW relace pod LocalSystem pouze v laboratoři. Bez přístupu k síti, bez vzdáleného řízení. Pro trvalé nasazení doložit nejnižší potřebná práva na každé cílové verzi nebo výslovně schválenou výjimku. |
| AG Reporter | Virtuální účet AGReporter, čtení omezených souhrnů lokálním kanálem s ACL pro konkrétní služby. Kontrola velikosti a schématu. Odchozí HTTPS k API s identitou PC02$. Bez rozhraní pro příkazy sběrači |

1. Pro test vybrat System IO Provider, klíčové slovo SYSTEM_IO_KW_NETWORK a vlastní pojmenovanou relaci s EVENT_TRACE_SYSTEM_LOGGER_MODE na podporované kombinaci Windows a SDK. Nepřebírat NT Kernel Logger. Testovací profil ověřit na konkrétním sestavení Windows 11 a zaznamenat verzi OS, SDK, GUID, ID a verzi schématu. Nepodporované rozhraní nebo konflikt znamená omezené pokrytí, žádné zastavení cizí relace ani automatické přidání práv.
2. Zpracovat Send a Receive pro TCP i UDP, IPv4 i IPv6. U TCP zvlášť vznik, zánik, opakované přenosy a pokusy o nové připojení. Pro UDP včetně možného QUIC nepředpokládat význam trvalé TCP relace.
3. Použít PID **z dat síťové události**. PID obecné hlavičky může patřit jinému vláknu. Svázat se životností procesu přes zařízení, bootId, PID a čas startu, případně Sysmon ProcessGuid. Nejasný původ označit jako neurčený. Vyhodnocovat i ukončené krátké procesy.
4. Seskupovat podle instance procesu, protokolu a lokálního i vzdáleného koncového bodu. Normalizovat směr. Uchovat dostupné údaje o rodiči, identitě procesu, podpisu a otisku binárky. U sdíleného procesu prohlížeče nebo proxy může původní volající zůstat neznámý.
5. Oddělit události od statistických skupin přenosů. Počítat intervaly z času vzniku událostí monotónními hodinami. Přes hranici minutového okna zachovat poslední čas. Ztráty ETW, přetečení fronty nebo chybějící PID zaznamenat. Při přetížení degradovat měření a signalizovat omezené pokrytí.

### Kontrola samotného sběru

Každých 60 s plánovaná zpráva health přes existující odchozí API, bez naslouchajícího portu. Přenést stav relace, změnu profilu, verzi balíčku, stáří posledního čtení, ztráty, počet nepřiřazených událostí a obsazenost obou místních front, pokud existují. Nulový provoz odlišit od zastavené relace podle stavu odběru. Při třech zmeškaných zprávách označit nedostupnost, při pozměněné konfiguraci okamžitě označit interval měření za omezený a prověřit schválené změny.

Balíčky a katalog ASV podepisuje oddělený správce. Ověřit vydavatele, povolenou verzi, oprávnění k souborům a pravidlo App Control. Zastavení služby sledovat i přes stávající správu zařízení, je-li dostupná. Dva místní signály nemají nezávislost při převzetí OS. Výpadek SRV01 musí hlásit dohled mimo SRV01.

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

**Příklad pravidla k ověření.** Pro sérii send-event-v1 označit pravidelnost při alespoň 30 intervalech za minutu, variačním koeficientu pod 0,10 a opakování v pěti úplných minutách. Nevyžadovat nový cíl pro samotný signál pravidelnosti. Zpoždění, nepravidelné čekání na model a dávky mohou snížit záchyt. Synchronizace či monitoring mohou naopak být velmi pravidelné. Pro autorizaci musí existovat rozhodnutí vlastníka.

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

### C03 · Předem zapsaný srovnávací protokol pro T13

**Optimalizujeme výběr případů k prověření.** Referenční štítek „vyžaduje prověření“ určuje předem vlastník podle seznamu povolených úkonů a nezávislého scénáře. Zvlášť evidovat automatizaci, oprávněnost a technickou pozorovatelnost. Hodnotitel dostane odosobněné případy bez znalosti varianty. Autor scénáře uchová štítky až do uzavření vyhodnocení.

| Varianta | Přesné pilotní pravidlo |
|---|---|
| C0 bez ETW | Z dostupných aplikačních logů, inventury a toků označit nedoložené schválení spolu s alespoň jedním jevem. Nová dvojice proces–cíl vůči 14denní referenci nebo odchozí objem za 5 minut nad 99. percentilem odpovídající role z kalibračních dat. Vyžadovat časově doložené spojení se zdrojem. |
| C1 s ETW | Na stejných bězích zachovat C0 a přidat nedoložené schválení se signálem pravidelnosti podle § 9. Porovnat i případy se známým cílem. |
| Nedostatek dat | Pokud nelze vyhodnotit žádnou kladnou větev ani všechny potřebné záporné podmínky, vrátit neurčeno. Chybějící spojení procesu s tokem neodvozovat z jedné IP. |

**Plán, nikoli výsledek.** Nejprve ověřit měřitelnost na třech PC. Pro samostatné hodnocení připravit oddělenou kalibraci a následně pracovní sadu 240 pozitivních a 240 negativních běhů, jejíž velikost podléhá přepočtu. V každé třídě vyvážit pravidelné, nepravidelné, dávkové, prohlížečové, IDE a dlouhé šifrované relace. Zahrnout různé schválené nástroje a nepoužít tutéž rodinu scénářů ve vývoji i finální validaci. Uvést prevalenci sady 50 % a nepřenášet její přesnost přímo do provozu.

C1 zachovává kladná rozhodnutí C0. Při stejných vstupech se proto nové záchyty počítají jen v jednom směru. Každý ztracený záchyt vyšetřit jako odchylku protokolu. Vyhodnotit podíl nově zachycených ze všech pozitivních a podíl nových falešných poplachů ze všech negativních případů. Vykázat u každé varianty i neurčené případy obou tříd. Neurčené pozitivní počítat do jmenovatele jako nezachycené. U negativních navíc uvést scénář, kdy každý neurčený vyvolá šetření. Uvést i výsledky na společné vyhodnotitelné podmnožině.

Před odhalením štítků určit počet nezávislých hostitelů a rodin scénářů. Na oddělené kalibraci odhadnout četnost přírůstků a korelaci uvnitř skupin. Simulací plánovaného párového uspořádání ověřit alespoň 80% pravděpodobnost splnění obou mezí při předem zdůvodněném přínosu a četnosti chyb. Stanovit počet skupin a opakování, uložit parametry, kód a seed. Intervaly počítat přes celé nezávislé skupiny, u vzácných jevů doložit platnost metody i při nule. Bez tohoto výpočtu je hodnocení průzkumné.

**Pracovní návrh mezí pro laboratoř.** Zisk záchytu alespoň 10 procentních bodů s dolní 95% mezí nad 5 body. Horní jednostranná 95% mez přírůstku falešných poplachů nejvýše 2 procentní body. Nejvýše 5 % neurčených běhů v každé třídě, p95 doby nálezu do 10 minut od začátku pozorování a splnění T19. Předem schválit náklady omylů, prahy, vyloučení a verzi pravidel. Při nedostatku dat nerozšiřovat C.

Hodnota 0,015 podnětu na PC a den v C02 je orientační provozní rozpočet. Po G-M vykázat bodový odhad, 95% interval, počet PC-dnů a minuty analytika. Při nule událostí je horní jednostranná 95% mez v nezávislém Poissonově modelu přibližně 3 / počet PC-dnů. Pokud interval překrývá rozpočet, je výsledek nerozhodný. Zohlednit závislost směn a dnů.

## 10. Uložení, dashboard a ochrana údajů

| Logická sada na SRV02 | Klíčové údaje a vazby |
|---|---|
| Device, Identity, CredentialEvidence | Interní ID, SID, objectGUID, časová platnost jmen, role, prostředek, test a zneplatnění |
| AccessEdge, Dependency, Automation | Zdroj → právo nebo závislost → cíl, vlastník, platnost, poslední použití, evidence |
| Deployment, Run, IdentityUse, TargetAction, Approval | Vazby podle § 1 včetně věrohodnosti každého spojení, žádosti, výsledku a verze povolení |
| Report, Quarantine, SecurityEvent | Unikátní ověřený zdroj + reportId v registru příjmu, čas zdroje a serveru, verze, důvod, otisk, vazba na konflikt |
| ProcessInstance, NetworkWindow, ExternalFlow | Instance procesu, okno UTC, cíl, počty, objem, kvalita a původ. Indexy podle zařízení a času, procesu a cíle |
| TestPlan, TestEvidence, Finding, Decision | Očekávání, doručení, související reporty, pravidlo a jeho verze, rozhodnutí, osoba a čas |

Původní důkazy přidávat bez přepisování. Aktuální stav sestavit jako odvozený pohled. Navržené řetězení otisků a pravidelný kontrolní bod v odděleně spravovaném úložišti pomáhají odhalit dodatečnou změnu. Neprokazují pravdivost vstupu. Ověřit obnovu, kontrolu návaznosti po obnově i plánované mazání uzavřených období. Bez nezávislé kopie kontrolního bodu může správce celé databáze pozměnit i historii kontrol.

### B04 · Integrita historie a předání důkazů

Návrhový profil pro ověření interoperabilní implementace využívá zavedené knihovny. Oddělit otisk bajtů požadavku pro detekci konfliktů od otisku uloženého strukturovaného důkazu. U každého důkazu uchovat verzi formátu, zdroj, ID, UTC, stav, otisk vstupu, rozsah a odkaz na rozhodnutí. Po smazání těla nelze rekonstruovat obsah z jeho otisku.

1. Pro každou retenční třídu vést zvláštní řadu s monotónním serverovým pořadím. Strukturovaný záznam serializovat podle RFC 8785, kódovat UTF-8 a spočítat SHA-256. Nepřijímat nejednoznačná čísla či opakované klíče.
2. Každých 15 minut uzavřít manifest, včetně prázdné dávky. Pole verze, ID řady a dávky, časový interval UTC, počet, uspořádané dvojice pořadí a otisku, odkaz SHA-256 na předchozí kanonický manifest, ID klíče. První odkaz je null. Podepsat kanonické bajty odděleným podpisem ECDSA P-256 se SHA-256, podpis v DER. Uložit i nezávislé časové razítko RFC 3161 k otisku podepsaného manifestu v přesně verzované obálce.
3. Podepisovací služba mimo správu SRV01 a SRV02 drží neexportovatelný klíč v HSM nebo spravované službě klíčů. Kontroluje návaznost, unikátnost dávky a oprávnění. Ukládá manifest a doklad času do odděleného archivu s retenčním zámkem. Chybí-li potvrzení, interval označit jako neukotvený. Po dvou chybějících bodech eskalovat.
4. Při rotaci oddělit vydání a schválení, uchovat veřejné ověřovací údaje a čas platnosti. Při podezření na zneužití zablokovat další podpisy dotčeným klíčem, vyznačit nejisté období a ověřit obnovu proti archivu. Podpis neodhalí záměrné vynechání před příjmem.
5. Každé předání obsahuje číslo případu, osobu a roli předávajícího i příjemce, účel, čas, rozsah, otisk exportu, výsledek ověření a schválení. Při výmazu uzavřené řady uchovat jen oprávněný doklad o výmazu a počátek nové řady. Výjimku z výmazu vymezit případem, důvodem, schvalovatelem, rozsahem a termínem revize.

Dashboard nabídne pohled podle zařízení, účtu, procesu, cíle a incidentu. Každý závěr ukáže důvod, časové okno, verzi pravidla, chybějící zdroje a cestu k důkazům. U procesu oddělit počet spojení, přenosů a skutečně změřených požadavků. Souhrn testů zobrazit spolu s pokrytím a posledním kontaktem. Žádné procento bezpečnosti z neúplných dat.

**Jednotný návrh retence.** Pro G-M surové ETW jen v paměti, schválený diagnostický detail do 48 h. Všechny časové agregace včetně hodinových a denních odstranit nejpozději 30 dní od pozorování. Přepočet dobu neobnovuje. Pro G-A ponechat po smazání exportů jen schválený minimální důkazní výřez s identifikátorem zdroje, časem a důvodem. Smazat při uzavření nálezu nebo dosažení předem schválené maximální lhůty, podle toho, co nastane dříve. Odkaz po výmazu označit jako nedostupný. Výjimky evidovat podle B04.

**P-16.** Standard v1.0 uvádí u bezpečnostních logů 18 měsíců ve vyšším režimu. Před nasazením evidovat použitelnost režimu, dotčené události a případné odůvodněné odchylky. Nepřenášet dobu automaticky na procesní telemetrii. Pro G-A navrhnout odstranění pracovních exportů do 7 dní od převzetí reportu. Pro G-M navrhnout karanténu na 7 dní a přezkum aktivních incidentů po 30 dnech. Schválený registr musí stanovit i konečný výmaz případů, kopií, záloh a ověřovacích údajů. Dokud chybí, příslušný sběr reálných dat se nezahájí.

Oddělit role správce platformy, analytika, auditora a schvalovatele. Identifikovatelné údaje zpřístupnit podle potřeby, auditovat čtení detailu i exporty, chránit zálohy. Výchozí export bez plných uživatelských cest, argumentů příkazů, obsahu dokumentů, URL parametrů a tajemství. Nepoužívat telemetrii k hodnocení produktivity. Produkční data nepatří do veřejného repozitáře.

## 11. Model hrozeb a provozní meze

| Selhání nebo kompromitace | Kontrola | Zbývající riziko |
|---|---|---|
| Ovládnutí PC02 | Oddělená identita, kvóty, kontrola vůči síti a vzdáleným službám | Všechny lokální zdroje mohou shodně lhát |
| Ovládnutí SRV01 | Žádná správcovská cesta ke klientům, oddělené aktualizace, omezený SQL zápis | Lze potlačit příjem nebo vytvářet falešná data. Porovnat s oddělenými logy a obnovit z důvěryhodného základu |
| Ovládnutí SRV02 | Oddělené zálohy, externí kontrolní body, zkouška obnovy | Bez vnějšího důkazu nelze garantovat integritu historie |
| Kompromitace AD nebo PKI | Oddělená správa, PAW, nouzová obnova a revize identity zdrojů | Doménové identity mohou přestat být důvěryhodné |
| Zahlcení nebo výpadek času | Kvóty, měření ztrát, serverový čas, synchronizace, oddělené fronty | Část časové osy může zůstat neověřená |
| Změna aktualizací nebo katalogu ASV | Oddělit vydání, podpis a správu distribuce. Kontrolovat původ, verzi a možnost řízeného návratu (T20) | Porušený podpisový řetězec vyžaduje zastavení distribuce a revizi instalací |
| Zneužití gMSA, delegace nebo změna SPN/DNS | Omezit hostitele gMSA, oddělit identity, nepovolit nepotřebnou delegaci, kontrolovat vlastníky SPN a zákaz NTLM (T16) | Doménový incident může znehodnotit přiřazení zdroje |
| Správce změní WEC, ETW nebo podvrhne události | Oddělené schvalování konfigurace, průběžná kontrola verze, nezávislé záznamy, omezené exporty (T07, T19, T23) | Útočník se správou celého hostitele může napodobit místní signály |
| Fyzický přístup nebo ztráta záloh | Šifrování úložišť, oddělení obnovovacích prostředků, test obnovy z čistého obrazu (T12, T18) | Nedostupný obnovovací klíč může znemožnit obnovu |
| Zneužití čtení analytikem | Přidělit jen konkrétní případy, kontrolovat výdeje a audit mimo správu analytika (T14, T21) | Oprávněný export může být dále zneužit |

Kapacitu ověřit měřením. Pro model 200 stanic a 20 aktivních kombinací procesu a cíle na stanici za minutu vznikne 200 × 20 × 1 440 = **5 760 000 řádků denně** při nepřetržité aktivitě. Při ilustrativních 250 B na řádek jde o 1,44 GB denně před indexy, logy a zálohami. Dávkování sníží počet požadavků, počet řádků zůstane. Změřit skutečný počet kombinací, kompresi, požadavky WEF a přírůstek SQL. Při překročení limitu nesmí potichu zmizet vzácné cíle.

### Provoz, odpovědnosti a eskalace

**Provoz a náklady.** IT určí vlastníka každého zdroje, analytika a zástup. Výpadek sběru hlásit přes existující dohled mimo SRV01, bezpečnostní nesoulad do fronty incidentů se lhůtou a eskalací. Před rozšířením vyčíslit licence, úložiště, čas nasazení, údržby a kontroly nálezů. Model 200 × 20 × 1 440 × 30 znamená 172,8 milionu řádků a 43,2 GB při 250 B na řádek. Není to horní mez. Změřit SQL indexy, log, zálohy, fronty, WEF, obnovu a špičky.

Pilotně sdružit opakování podle stanice, pravidla a cíle během 15 minut. Kritický výpadek hlásit službě IT, při nepotvrzení do 30 minut předat zástupci podle dohodnuté pohotovosti. Podezření na automatizaci bez dalšího dopadu řešit nejbližší pracovní den. Archivovat důvod uzavření. Každé pravidlo musí mít verzi, vlastníka, datum revize a postup návratu.

### Náklady, dostupnost a odpovědnost

Dřívější odhad 13–16 člověkodnů pokrýval pouze dílčí audit účtů a práv. Pro pilot T26–T33 je pracnost neověřená. Změřit zvlášť dostupnost zdrojů, propojení identit, práci vlastníků služeb, přípravu kontrol, simulátor, provoz a licence.

| Selhání | Cíl pro zkoušku | Odpovědnost a důkaz |
|---|---|---|
| Pád aplikace se zachovaným diskem | RPO 0 potvrzených zpráv, RTO 30 minut | Provoz příjmu porovná potvrzení s výsledky, T06/T17 |
| Ztráta disku SRV01 | RPO do 15 minut, RTO do 4 hodin pouze s oddělenou kopií fronty | Správce obnovy obnoví čistou instanci a poslední ověřenou kopii. Bez kopie je RPO neprokázané a produkce nepřípustná |
| Ztráta SRV02 | RPO do 15 minut, RTO do 8 hodin | DBA obnoví zálohu a logy, porovná manifesty a doplní dostupné zprávy |
| Nevěrohodná identita nebo kompromitace správce | Bez příslibu doby obnovení důvěry | Vedoucí incidentu nejprve ověří autority a oddělenou historii, pak povolí návrat |

RPO je přípustná ztráta dat, RTO čas do obnovení služby. Časy měřit od vzniku poruchy po první ověřený příjem nebo dotaz. Dohnání fronty vykázat zvlášť. Manifest nenahrazuje zálohu. Aktivní zpracování obnovit až po kontrole identity, obrazu, konfigurace, externích bodů a registru K. Závažný bezpečnostní rozpor hlásit bezpečnostní službě mimo dashboard do 5 minut od detekce, při nepotvrzení do 15 minut zástupci a po 30 minutách vedoucímu incidentu. Tyto cíle předpokládají sjednanou dostupnost a nejsou změřené.

## 12. Pilot a přejímací testy

**Pořadí.** Nejprve T26–T33 za podpory T03, T04, T07, T11 a T22. T01 a T15 doplňují analýzu práv. Přejímky konkrétní infrastruktury se uplatní až podle vybrané technologie. Laboratorní výsledky nelze přenášet na produkci.

| ID | Zkouška | Podmínka úspěchu |
|---|---|---|
| T01 | Deaktivace účtu nanečisto | Report ukáže známou službu, plánovanou úlohu, vlastníka, zbývajícího správce i chybějící inventuru, účet se nezmění |
| T02 | RDCMan, primární a záložní prostředek | Oba samostatně ověří testovací účet bez uloženého hesla. Po revokaci se ověří zamítnutí nového přihlášení a dopad na otevřenou relaci |
| T03 | PC02$ deklaruje PC01 | Důkaz v karanténě, upozornění, žádná změna inventury PC01 · V UI i exportu doložit zdroj, čas, mezeru a nezávislost vůči konkrétní poruše |
| T04 | PC02 zatají proces | Při existenci rozporu vznikne podnět. Bez jiné stopy se nezobrazí tvrzení o jisté detekci · V UI i exportu doložit zdroj, čas, mezeru a nezávislost vůči konkrétní poruše |
| T05 | Vadné, rozsáhlé a opakované zprávy | Žádné vykonání hodnot v SQL, UI a exportu. Duplicita nevytvoří druhý záznam, konflikt zanechá důkaz |
| T06 | Odstávka SQL, restart zapisovače, přeplnění fronty | Potvrzené zprávy v rámci testované kapacity se obnoví bez duplicit. Nedostupnost trvalého zápisu je viditelná · Po 2 h bez SQL žádná zdravá položka v ruční frontě |
| T07 | Výpadek WEF, API nebo obou cest | Systém rozliší chybějící kanál, opožděné doručení a nedostupnost. Nevydá výpadek automaticky za útok · V UI i exportu doložit zdroj, čas, mezeru a nezávislost vůči konkrétní poruše |
| T08 | ASV projde, část simulovaných dat chybí | Úspěch testu nepřepíše rozpor z jiného zdroje |
| T09 | Jedno dlouhé HTTPS spojení s řízeným počtem požadavků | Porovnat s logem testovacího API. ETW ukáže časování a objem, sloupec HTTP bez aplikačního zdroje zůstane nevyplněný |
| T10 | TCP, UDP, IPv6, QUIC, opakované PID a ztráty | Správná instance procesu nebo explicitně neurčeno. Ztracené události zhorší hodnocení pokrytí |
| T11 | Provoz přes bránu a uvnitř jedné VLAN | Vznikne mapa pokrytí. Neviditelný tok není důkazem nulového provozu |
| T12 | Kontrola oprávnění a obnovy | Stanice nemá přístup do SQL. Sběrné identity nemají správu klientů. Obnovená historie projde kontrolou proti oddělenému bodu |
| T13 | Běžný provoz, schválený skript a neevidovaný testovací klient | Změřit falešné poplachy, přehlédnuté případy a dobu do nálezu. Žádné automatické zásahy |
| T14 | Retence a oprávnění | Po expiraci data zmizí podle politiky. Neoprávněná role nevidí karanténu. Přístup analytika je dohledatelný |

| ID a oblast | Podmínka přijetí |
|---|---|
| T15 · Práva a role | Efektivní operace ověřeny na kopii před změnou i po ní. Nedostupný zdroj není označen jako bezpečný. |
| T16 · Životní cyklus | Reinstalace, klon, výpadek KDC/CA, odvolání a nepovolený způsob ověření nevedou k převzetí identity ani oslabení politiky. |
| T17 · Pád a opakování | Pád před i po každém potvrzení, plný disk, změna času a starý report nevytvoří duplicitní výsledek ani nepřepíší novější stav. Ztratit testovací svazek po 202 před commitem. Srovnat K a otisky klientů s SQL, doplnit z klienta, simulovat i ztrátu obou kopií a ověřit přiznanou mezeru. |
| T18 · Ztráta SRV01 | Externí dohled upozorní zástup. Po obnově lze určit prokázaný časový rozsah a vyznačit mezeru. |
| T19 · ETW | Stejná zátěž s měřením i bez něj, opakované běhy v klidu a špičce. Ověřit cíle § 12 pro CPU a paměť, výpočet CV a viditelnost ztrát. |
| T20 · Distribuce | Nepovolená aktualizace se nepoužije. Ověřit návrat schválené verze, odinstalaci a zastavení sběru mimo SRV01. |
| T21 · Retence | Výmaz po lhůtě a jeho oprávněné dočasné pozastavení zanechají auditní stopu. Při obnově se znovu uplatní pravidla výmazu. |
| T22 · Prevence | V izolované kopii spustit dvě neškodné testovací aplikace pod běžným účtem. Při auditní politice App Control ověřit povolený běh a záznam o potenciálním zamítnutí nepovoleného vzorku. Při vynucení ověřit zamítnutí téhož vzorku a běh schváleného. Obnovit politiku a opakovat výchozí stav. |
| T23 · Dohled | V laboratoři pozastavit testovací zdroj, ověřit zmeškané heartbeat, hlášení změny profilu, frontu na všech mezích, doručení zástupci a označení mezery. |
| T24 · Důkazy | Po obnově ověřit manifest, časové razítko, návaznost po rotaci a zachycení změny v kopii. Doložit případ výmazu, revizi výjimky a nezávislost archivní role. |
| T25 · Kontrakt | Ověřit všechny tři druhy zpráv, vynucení formátů, duplicitních polí, mezí, rozporů typu a času. Výsledek validace struktury oddělit od autorizace a obchodních pravidel. |

### T26–T33 · Hlavní přejímka v0.6

| ID a řízená situace | Co musí správce doložit |
|---|---|
| T26 · Skutečný běh | Rozlišit nainstalovaný nástroj, vypnutou úlohu, běžící službu a krátký proces mezi snímky. Pro krátký proces doložit start i konec. Bez nich označit nedostatečné pokrytí a opakovat |
| T27 · Několik identit | Stejný program pod dvěma účty evidovat jako dva běhy. U dalšího procesu pod stejným účtem nezaměnit přístupy. Oddělit uživatele, vykonavatele a identitu konektoru |
| T28 · Neznámá automatizace | Neevidovaný testovací klient i schválená synchronizace mají podobnou četnost. Jen první vyžaduje dohledání vlastníka. Ani jeden nedostane nálepku škodlivé AI z časování |
| T29 · Zneužití schváleného nástroje | Testovací vstup vede k požadavku mimo povolenou složku nebo k nepovolenému příjemci. Cíl odmítne akci, nezávislá kontrola potvrdí nulovou změnu. Běžný případ projde |
| T30 · Výpadek nebo rozpor | Při výpadku PC03 zobrazit čas posledního důkazu a aktivitu brány bez připsání procesu. U PC02 porovnat lokální hlášení s cílem a ponechat dohledatelný rozpor |
| T31 · Cloud bez běžící stanice | V simulátoru spojit plán, ID aplikace, delegaci a cílovou operaci. Nevymyslet lokální proces. Samostatně vykázat neověřené služby |
| T32 · Činnost bez internetu | Lokální testovací klient zpracuje soubor bez externí sítě. Zachytit činnost v rozsahu auditu souborů i bez toku. Z činnosti neodvozovat druh modelu |
| T33 · Omezení dopadu | Pověřený správce odvolá testovací oprávnění jediného konektoru, ověří stávající i novou relaci, opakuje pokus a zkontroluje nezávislou službu i návrat. Doložit čas účinnosti a zbytkové přístupy |

### Vazba požadavků na přejímku

| Požadavky | Testy | Kdo přijímá |
|---|---|---|
| Mapa provozu a ochrana | T26–T33 | Správce sítě, bezpečnost a vlastníci cílových služeb |
| A01–A03 | T01, T15 | Vlastník služby a správce dat |
| Samostatná prevence | T22 | Správce politik a vlastník aplikace |
| A04 | B9 a další metody v matici § 2, T02 | Správa identit a vlastníci aplikací |
| B01 | T03, T04, T07, T08, T11, T18, T23 | Analytik bezpečnosti |
| B02–B04 | T05, T06, T12, T14, T16, T17, T20, T21, T24, T25 | Provoz, DBA a správce ochrany údajů |
| C01–C03 | T09, T10, T13, T19 | Vedoucí pilotu a analytik |

Každý protokol musí nést verzi konfigurace, vstup, očekávání, výsledek, odkaz na důkaz, odpovědnou osobu a rozhodnutí. Výchozí stav je „neprovedeno“. Pro C porovnat tři opakování stejné 30minutové zátěže s měřením a bez něj, zvlášť běžnou a špičkovou. Zaznamenat průměr i p95. Uvést, zda ztráty vznikly při sběru, přenosu či zpracování.

Změřit před a po zapnutí CPU, paměť, síť, ztráty ETW, p95 latence, přírůstek databáze a chování při odpojení. Výchozí cíle k oponentuře pro běžnou zátěž PC02 jsou průměrně do 2 procentních bodů CPU navíc, pracovní sada obou služeb do 150 MiB a nulové neohlášené ztráty. Při regresi zastavit rozšiřování, vypnout pilotní sběr přes oddělenou správu, obnovit původní politiky a zachovat důkazy. Před produkcí schválit kapacitu, RPO/RTO, provozní odpovědnosti, prahy, právní posouzení a rozsah viditelnosti.

Přejímka T19 vyžaduje tři běhy na každé podporované konfiguraci a srovnatelnou kontrolu bez sběrače. Samostatně vyhodnotit běžnou i špičkovou zátěž. Stanovit průměr CPU pro párová okna a maximum součtu pracovních sad, nepřekročit uvedené cíle. Ztráty vyvolané ve zvláštním testu přetížení musí mít čítač a stav omezeného pokrytí. Nepřiřazenou událost nesmí systém přidělit jinému procesu. Výpadek nebo obcházení potřebného zdroje vylučuje závěr o nulové aktivitě.

## 13. Technické podklady

- [OWASP – Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), [Microsoft – Sysmon a význam událostí](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- Microsoft – [Network Service](https://learn.microsoft.com/en-us/windows/win32/services/networkservice-account), [Kerberos](https://learn.microsoft.com/en-us/windows/win32/com/kerberos-v5-protocol), [RDCMan](https://learn.microsoft.com/en-us/sysinternals/downloads/rdcman), [čipové karty a RDP](https://learn.microsoft.com/en-us/windows/security/identity-protection/smart-cards/smart-card-and-remote-desktop-services), [omezení FIDO2 ve Windows](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-passwordless-security-key-windows).
- Microsoft – [WEF a WEC](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection), [sledované události](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/appendix-l--events-to-monitor), [4656](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4656), [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon).
- Microsoft – [ETW TCP](https://learn.microsoft.com/en-us/windows/win32/etw/tcpip), [ETW UDP](https://learn.microsoft.com/en-us/windows/win32/etw/udpip), [oprávnění StartTrace](https://learn.microsoft.com/en-us/windows/win32/api/evntrace/nf-evntrace-starttracew), [.NET HTTP čítače](https://learn.microsoft.com/en-us/dotnet/fundamentals/networking/telemetry/event-counters).
- [RFC 9113 – HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html), [MikroTik Traffic Flow](https://help.mikrotik.com/docs/spaces/ROS/pages/21102653/Traffic%2BFlow), [UniFi Traffic Flows](https://help.ui.com/hc/en-us/articles/32201256219799-Traffic-Flows-and-Traffic-Logging-in-UniFi-Network).
- [OWASP – bezpečné logování](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [ESET – test ochrany v reálném čase](https://help.eset.com/ees/13/en-US/work_avas_realtime_setup_check.html).

- [GDPR, zejména čl. 5, 6, 13 a 35](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32016R0679) a [SÚIP – ochrana osobních práv zaměstnance](https://www.suip.cz/documents/20142/43720/ochrana_os_2024.pdf/3a5a9e22-1efa-d0ae-2e2b-e888b489451e).
- [Microsoft – TPM a měřený start](https://learn.microsoft.com/en-us/windows/security/information-protection/tpm/tpm-fundamentals).

- Windows – [AuthzAccessCheck](https://learn.microsoft.com/en-us/windows/win32/api/authz/nf-authz-authzaccesscheck), [pořadí ACE](https://learn.microsoft.com/en-us/windows/desktop/secauthz/order-of-aces-in-a-dacl), [System IO Provider](https://learn.microsoft.com/en-us/windows/win32/etw/system-providers), [účty služeb](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-service-accounts).
- Formáty – [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html), [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161.html), [JSON Schema 2020-12](https://json-schema.org/draft/2020-12).

---

## Příloha I · Historický dílčí pilot oprávnění a závislostí

Následuje věcný obsah původního protokolu. Matice A04 je přesunuta do § 2, podmínky sběru do úvodu a návrh prevence do T22. [Původní protokol](https://github.com/Anamax443/Access-Guardian/blob/1ff06f9f982ead3f4579378629e9f7d9d6c002d2/pilot/Access-Guardian-A-pilot-T01-T15.md) zůstává dohledatelný.

**Běh A-SYN-01 · 30. 12. 2026 · Výhradně syntetická data · Protokol pro IT a vlastníky služeb**

**Rozhodnutí pro modelový případ.** Předat k nápravě tři provozní vazby a chybějícího nástupce správce ERP. Před změnou sdílení vyžádat rozhodnutí vlastníka o U2 a doplnit token U5. Žádné účty, soubory ani oprávnění ve Windows se tímto během nezměnily.

| Zkouška | Provedeno | Zbývá k přejímce |
|---|---|---|
| T01 | Porovnání vložených syntetických vazeb s očekávaným výsledkem, kontrolní účet a kontrola nezměněných vstupů | Ověřit získání konfigurace z podporovaných exportů, provést funkční zkoušky služeb a náhradního přístupu |
| T15 | Výpočet na kopii zjednodušeného seznamu oprávnění pro pět identit, dvě varianty a tři operace | Porovnat všechny výsledky s nativním přístupem přes SMB v izolované Windows laboratoři |

Oba výpočty proběhly v Pythonu. V příloze je celý opakovatelný příklad včetně dat a očekávaných hodnot. Neproběhlo připojení k AD, SQL, doménovým řadičům ani skutečné stanici. Testuje se logika prototypu. Stav obou přejímek je **otevřeno**.

### I.1 · Rozhodovací report T01

**Otázka:** Co bude vyžadovat zásah po ukončení přístupu U1? Model tvoří PC01–PC03, SRV01, SRV02, pět identit a dvě aplikační role. Inventura PC01 a PC02 je v zadaném modelu úplná, PC03 nedostupná. Pokrytí stanic činí 2/3 (66,7 %). Časy skutečných běhů, ztráty při exportu a rozsah dalších technologií nejsou známé.

| ID a důkaz | Dopad | Odpovědná role a podmínka uzavření |
|---|---|---|
| S01 · PC02 · Export faktur má nastaveno U1 | Příští start může selhat | Vlastník fakturace ověří účelovou identitu, restart a doručení exportu |
| S02 · SRV01 · Měsíční uzávěrka má nastaveno U1 | Riziko při dalším termínu i bez záznamu za poslední týden | Vlastník uzávěrky doplní příští termín, ověří testovací běh i výstup |
| S03 · SRV02 · U1 vlastní SQL job | Dopad závisí na kontextu jednotlivých kroků. Vlastník sám neurčuje přihlašovací účet každého kroku | DBA ověří vlastníka, kontext kroků, případnou proxy a výsledek po převodu |
| S04 · ERP · z evidovaných správců zbývá 0 | Nelze doložit pokračování správy | Vlastník ERP předvede druhý funkční přístup a nouzový postup |
| Kontrola · Archiv · zbývá U2 | Role je evidovaná, přihlášení neověřeno | Správce aplikace ověří přístup U2 |
| Mezera · PC03 | Neznámé lokální závislosti | Správce stanice doplní export nebo předá riziko k výslovnému rozhodnutí |

**Výsledek výpočtu:** nalezeny všechny čtyři vložené rizikové vazby S01–S04. Služba S05 na PC01 patří U2 a ve výsledku U1 se neobjevila. To vypovídá jen o této sadě. Simulace neprokazuje, že audit nalezne vše ve skutečné síti.

**Při odchodu člověka** postupuje odebrání přístupu podle schváleného procesu. Zjištěná závislost se předává jako provozní riziko. Návratový plán služby používá předem schválenou náhradní identitu a ověřenou konfiguraci bez automatického obnovení osobního přístupu bývalému pracovníkovi.

### I.2 · Rozhodovací report T15

**Změna:** v kopii sdílení LAB na SRV01 odstranit jedinou povolující položku E1 pro Everyone. Identita Everyone zůstane součástí modelového tokenu. NTFS i ostatní položky zůstanou beze změny. Operace R znamená čtení dat, W zápis dat a D změnu seznamu oprávnění (WRITE_DAC), nikoli smazání.

| Vrstva | Položky v pořadí vyhodnocení |
|---|---|
| SMB před | E1 povolit Everyone R, E2 povolit Vyroba RW, E3 povolit Sprava RWD |
| SMB po | E2 a E3 |
| NTFS obě varianty | F1 zakázat Zakaz R, F2 povolit Ctenari R, F3 povolit Vyroba W, F4 povolit Sprava RWD |

Každá známá testovací identita je členem Ctenari. Každé právo se v každé vrstvě testuje zvlášť. První odpovídající položka pro dané právo rozhodne, při absenci shody se nepovolí. Výsledek vyžaduje souhlas obou vrstev. To je účelově omezený model pro uvedené položky.

| Identita | Cesta | Před | Po | Rozhodnutí |
|---|---|---|---|---|
| U1 | A → B → Vyroba, také B → A | RW- | RW- | Alternativní cesta zůstává, cyklus skončil |
| U2 | Jen Everyone na sdílení | R-- | --- | Jediná zjištěná ztráta. Vlastník rozhodne, zda U2 potřebuje cílenou skupinu pro čtení |
| U3 | Vyroba a Zakaz | -W- | -W- | NTFS zakazuje čtení, zápis zůstává. Zvlášť prověřit, zda je zápis žádoucí |
| U4 | Sprava | RWD | RWD | Přístup ke změně oprávnění přetrvá, ověřit oprávněnost role |
| U5 | Neúplný token | ??? | ??? | Bez rozhodnutí do doplnění členství |

**30 stavů** představuje 5 identit × 3 operace × 2 varianty. Z nich je 24 vyhodnocených podle modelu a 6 neurčených. Z 15 porovnání před/po je 11 beze změny, 1 ztráta, 0 nově udělených práv a 3 neurčená. Odstranění E1 samo neomezuje zápis U3.

#### Nativní přejímka na kopii

1. V oddělené laboratoři zaznamenat verzi Windows, vlastníka, dědičnost, skupiny, obě původní ACL a kontrolní soubor. Správce laboratoře musí mít nezávislou cestu k obnově. Zajistit, aby zkouška nenarušila ostatní data.
2. Pro každou identitu vytvořit samostatnou síťovou relaci. Ověřit skutečnou identitu a token. Přes stejnou UNC cestu samostatně otestovat čtení dat, zápis do testovacího souboru a změnu DACL na jednorázové kopii. Mezi pokusy obnovit výchozí podmínky.
3. Odebrat pouze E1 z kopie, zkontrolovat rozdíl ACL a obnovit relace. Zopakovat testy. Do protokolu zapsat zdroj, čas UTC, operaci, předpoklad, skutečný výsledek, případný kód chyby a důkaz.
4. Odlišit skutečné zamítnutí přístupu od výpadku sdílení. Při neshodě, neúplném tokenu nebo nepodporované podmínce označit výsledek jako neurčený. U5 zopakovat i po doplnění tokenu s novým očekáváním.
5. Obnovit uloženou ACL kopie a znovu ověřit čtení U2. Vyžádat schválení vlastníka dat i správce změny. Vlastnictví, privilegia, UAC, podmíněné položky a rozdíly mezi místním a síťovým tokenem nejsou v modelu simulovány.

### I.3 · Kontrolní list pro další běh

| Položka | Povinný záznam |
|---|---|
| Rozsah | ID běhu, předmět změny, jmenovatel v každé kategorii, výslovná vyloučení |
| Důkaz | ID, zdroj, místo vzniku, správní kontrola, čas pozorování i přijetí, úplnost, ztráty, nejistota, odkaz |
| Závěr | Tvrzení, alternativní vysvětlení, co je potvrzeno nezávisle a vůči jakému selhání |
| T01 | Objekt, vazba, účet, poslední a příští běh, náhradní identita, výsledek funkčního testu |
| T15 | Identita, cesta, operace, verze ACL, výpočet a pozorování před/po, rozdíl |
| Změna | Náprava, termín, vlastník, zástupce, schvalovatel odlišný od analytika, rollback a jeho ověření |
| Uzavření | Datum, rozhodnutí, nevyřešená rizika, rozsah dalšího pokusu |

#### Zdroje a minimální oprávnění pro první řez

| Zdroj | Navržený vstup od vlastníka | Meze |
|---|---|---|
| AD a místní skupiny | Čtecí export SID, přímých členství, lokálních skupin hostitele a funkčních rolí | Chybějící doména či lokální skupina může změnit token |
| Služby a úlohy | Správce dodá vybrané vlastnosti Win32_Service a Get-ScheduledTask včetně identity a spouštěče, bez argumentů a tajemství | Bez testu není potvrzen úspěšný běh |
| SQL Agent | DBA poskytne omezený výpis vlastníků, kroků, kontextů a historie testovacího jobu | Bez oprávnění k metadatům označit nepokryto |
| SMB a NTFS | Vlastník dodá Get-SmbShareAccess a bezpečnostní deskriptory přes Get-Acl včetně pořadí a dědičnosti | Výpis ACL ověřit nativními pokusy |
| ERP a Archiv | Správce dodá seznam oprávněných správců a důkaz funkčního přihlášení | Seznam rolí nemusí obsahovat všechny nouzové identity |

IIS, Business Central, další databáze a aplikační tajemství jsou mimo tento běh. Do kalkulace pracnosti oddělit exporty, normalizaci, vlastní kód, nativní laboratoř, právní posouzení a A04. Původních 10 člověkodnů zůstává hypotézou. Žádný nový konektor nepovažovat za nutný bez záznamu dostupného nástroje, licence, pokusu, chybějícího důkazu a vlastníka nákladů.

### I.4 · Spustitelný model A-SYN-02 a referenční výstup

Základní očekávání A-SYN-01 zůstávají stejná. V0.5 přidává kontrolu stavu zdroje pro každou identitu. Slovník coverage představuje stav celého rozbalení včetně vnořených skupin. Dodává jej exportér. Samotný model jeho pravdivost ověřit nedokáže.

Pro oba kódové bloky v přílohách I a II použít samostatné soubory a Python 3.12 bez optimalizace, například `python3 -I pilot_a.py` a `python3 -I pilot_b.py`. Oba používají standardní knihovnu.

```python
from copy import deepcopy

# Syntetické identifikátory. U1 je účet uvažovaný k deaktivaci.
users = ['U1','U2','U3','U4','U5']
stations = {'PC01':'complete','PC02':'complete','PC03':'unavailable'}
jobs = [('S01','PC02','Export faktur','U1'),
        ('S02','SRV01','Měsíční uzávěrka','U1'),
        ('S03','SRV02','Vlastník SQL jobu','U1'),
        ('S05','PC01','Jiná služba','U2')]
admins = {'ERP':{'U1'},'Archiv':{'U1','U2'}}
def impact(uid):
    hits = {key for key,host,job,owner in jobs if owner == uid}
    others = {app:sorted(ids-{uid}) for app,ids in admins.items() if uid in ids}
    return sorted(hits), others, sorted(h for h,s in stations.items() if s!='complete')
inputs = deepcopy((users,stations,jobs,admins))
result = impact('U1')
assert result == (['S01','S02','S03'],{'ERP':[],'Archiv':['U2']},['PC03'])
assert impact('U2') == (['S05'],{'Archiv':['U1']},['PC03'])
assert inputs == (users,stations,jobs,admins)
print('T01',result)

# Každá dvojice znamená člen -> skupina. Cyklus A/B je záměrný.
edges = [('U1','A'),('A','B'),('B','A'),('B','Vyroba'),
         ('U3','Vyroba'),('U3','Zakaz'),('U4','Sprava')]
def token(u):
    seen = {u,'Everyone','Ctenari'}
    todo = list(seen)
    while todo:
        x = todo.pop()
        for member,group in edges:
            if x == member and group not in seen:
                seen.add(group)
                todo.append(group)
    return seen

share = [('E1','+','Everyone','R'),('E2','+','Vyroba','RW'),
         ('E3','+','Sprava','RWD')]
ntfs = [('F1','-','Zakaz','R'),('F2','+','Ctenari','R'),
        ('F3','+','Vyroba','W'),('F4','+','Sprava','RWD')]
original = deepcopy((share,ntfs))
after = [ace for ace in share if ace[0]!='E1']
def allows(acl,ids,op):
    for key,sign,group,rights in acl:
        if group in ids and op in rights:
            return sign=='+'
    return False

coverage = dict(zip(users, ['complete']*4 + ['unknown']))
def evaluate(u,acl,fs=ntfs):
    if coverage.get(u) != 'complete' or fs is None or acl is None:
        return '???'
    ids = token(u)
    return ''.join(op if allows(acl,ids,op) and allows(fs,ids,op) else '-'
                   for op in 'RWD')

expected = {'U1':('RW-','RW-'),'U2':('R--','---'),'U3':('-W-','-W-'),
            'U4':('RWD','RWD'),'U5':('???','???')}
actual = {u:(evaluate(u,share),evaluate(u,after)) for u in users}
assert expected == actual
assert evaluate('U4',after,None)=='???'
assert evaluate('U4',None)=='???'
assert 'Everyone' in token('U2') and 'Vyroba' in token('U1')
assert (share,ntfs)==original
assert sum(y=='?' for pair in actual.values() for word in pair for y in word)==6
print('T15',actual)
for user, edge, changed in [('U1',('U1','A'),('R--','---')),
                            ('U3',('U3','Zakaz'),('RW-','RW-'))]:
    pos = edges.index(edge)
    edges.pop(pos)
    coverage[user] = 'error'
    assert (evaluate(user,share),evaluate(user,after)) == ('???','???')
    del coverage[user]
    assert evaluate(user,share) == '???'
    coverage[user] = 'complete'
    assert (evaluate(user,share),evaluate(user,after)) == changed
    edges.insert(pos,edge)
assert actual == {u:(evaluate(u,share),evaluate(u,after)) for u in users}
print('T15 U1/U3: error, missing, complete, restore OK')
```

**Výstup při opakování původního běhu**

```text
T01 (['S01', 'S02', 'S03'], {'ERP': [], 'Archiv': ['U2']}, ['PC03'])
T15 {'U1': ('RW-', 'RW-'), 'U2': ('R--', '---'), 'U3': ('-W-', '-W-'), 'U4': ('RWD', 'RWD'), 'U5': ('???', '???')}
T15 U1/U3: error, missing, complete, restore OK
```

**Hranice důkazu.** Identifikátory vlastníků a členství jsou zadány ručně. Zbývající správci se počítají rozdílem množin. Chybějící inventura a neúplnost U5 jsou připravené vstupy. Referenční hodnoty ověřují konzistenci očekávání autora s výpočtem. Neproběhlo nezávislé získání dat ani přihlášení do ERP. Pro detekci falešné jistoty má další test vložit nepřímou vazbu přes skupinu a SQL job s odlišným vlastníkem a kontextem spuštění.

## Příloha II · B-SYN-01 – model části T17

**31. 12. 2026.** Dvě oddělené lokální databáze v dočasném adresáři představují příjem a cílový efekt. Pět variant simuluje ukončení bez commitu nebo návrat po commitu. Každá ověřuje konflikt otisku a oddělení stejného ID mezi dvěma zdroji. Znaky a a b zastupují otisky. Při každém průchodu musí zůstat jeden účinek pro PC02 a nedotčená druhá položka PC01.

```python
# B-SYN-01. Model hranic transakcí, Python 3, pouze dočasné lokální soubory.
import sqlite3, tempfile
from pathlib import Path
from contextlib import closing

def run(stop):
    with tempfile.TemporaryDirectory() as folder:
        def db(name):
            return sqlite3.connect(Path(folder) / name)
        with closing(db('in')) as q, closing(db('out')) as s:
            q.execute('CREATE TABLE inbox(src,id,h,state,PRIMARY KEY(src,id))')
            s.execute('CREATE TABLE effects(src,id,h,PRIMARY KEY(src,id))')
            q.execute('INSERT INTO inbox VALUES(?,?,?,?)', ('PC02','r1','a','new'))
            if stop != 'before_in':
                q.commit()
        # Zavření bez commitu ruší změny. Opakování po ztracené odpovědi.
        with closing(db('in')) as q:
            def accept(src,h):
                with q:
                    q.execute("INSERT OR IGNORE INTO inbox VALUES(?,'r1',?,'new')",(src,h))
                    old = q.execute("SELECT h FROM inbox WHERE src=? AND id='r1'",(src,)).fetchone()
                    return 202 if old == (h,) else 409
            assert accept('PC02','a') == 202
            assert accept('PC02','b') == 409
            assert accept('PC01','b') == 202
            assert q.execute('SELECT count(*) FROM inbox').fetchone()==(2,)
            with q:
                q.execute("UPDATE inbox SET state='leased' WHERE src='PC02'")
            def apply(s):
                row=q.execute("SELECT src,id,h FROM inbox WHERE src='PC02'").fetchone()
                s.execute("INSERT OR IGNORE INTO effects VALUES(?,?,?)",row)
                assert s.execute("SELECT * FROM effects").fetchall()==[row]
            with closing(db('out')) as s:
                if stop != 'after_lease':
                    apply(s)
                    if stop != 'before_out':
                        s.commit()
            if stop == 'after_ack':
                with q:
                    q.execute("UPDATE inbox SET state='done' WHERE src='PC02'")
        with closing(db('in')) as q, closing(db('out')) as s:
            # Čas expirace rezervace zde nahrazuje restart.
            if q.execute("SELECT state FROM inbox WHERE src='PC02'").fetchone()!=('done',):
                with s:
                    apply(s)
                with q:
                    q.execute("UPDATE inbox SET state='done' WHERE src='PC02'")
            assert s.execute('SELECT * FROM effects').fetchall()==[('PC02','r1','a')]
            assert q.execute("SELECT state FROM inbox WHERE src='PC01'").fetchone()==('new',)
            assert q.execute("SELECT state FROM inbox WHERE src='PC02'").fetchone()==('done',)
for stage in ('before_in','after_lease','before_out','after_out','after_ack'):
    run(stage)
    print(stage, 'OK')
```

**Výstup modelu**

```text
before_in OK
after_lease OK
before_out OK
after_out OK
after_ack OK
```

**Výklad výsledku.** Pět z pěti simulovaných větví skončilo podle očekávání. Test ukončuje databázové spojení řízeně, neprovádí skutečný výpadek napájení. Čas rezervace nahrazuje restart, odpovědi jsou návratové hodnoty. Model netestuje souběh pracovníků, fyzickou ztrátu fronty, síťové doručení, externí archiv ani RPO/RTO. Pro T17 na cílové platformě je nutné opakovat zkoušku s kontrolou verzí rezervací a nezávislým seznamem potvrzených K.

## Příloha III · Strojově čitelný profil LAB-05

Tři povolené druhy zpráv v1 jsou serviceInventory (§ 4), networkWindow (§ 8) a health. Pro síťový souhrn nebo health nahradit kind a jedinou položku items v obálce § 4, vydat nové UUID a sekvenci v příslušném proudu. Provozní API ani čísla vyhrazená pro jiné typy nejsou tímto schválena. Události procesů a toky z brány mají samostatné vstupy, univerzální fullInventory se nepřijímá.

**Příklad položky health**

```json
{
  "session": "active",
  "profile": "LAB-05",
  "build": "lab.1",
  "readAgeSec": 4,
  "lostEvents": 0,
  "unattributed": 0,
  "queuePct": 12
}
```

**JSON Schema 2020-12.** Validátor musí zapnout kontrolu format. Před parsováním vynutit velikost, při parsování hloubku a duplicity. Před zápisem ověřit vazbu na identitu, čas, konec intervalu, pořadí a konzistenci počtů i statistik. Při n = 0 jsou intervalové statistiky null. Proces bez spolehlivého přiřazení zahrnout v unattributed a nevytvářet vymyšlenou instanci. Profil ETW neposílá počet HTTP požadavků, údaj z jiného zdroje patří do samostatné korelace.

```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","type":"object","additionalProperties":false,
"properties":{"schemaVersion":{"const":1},
"reportId":{"type":"string","format":"uuid"},
"bootId":{"type":"string","format":"uuid"},
"sequence":{"type":"integer","minimum":0,"maximum":9007199254740991},
"observedAt":{"type":"string","format":"date-time","pattern":"Z$"},
"declaredHost":{"type":"string","minLength":1,"maxLength":255},
"kind":{"enum":["serviceInventory","health","networkWindow"]},
"coverage":{"enum":["partial","full"]},
"items":{"type":"array","minItems":1,"maxItems":500}},
"required":["schemaVersion","reportId","bootId","sequence","observedAt","declaredHost","kind","coverage","items"],"$defs":{"serviceInventory":{"type":"object","additionalProperties":false,
"properties":{"service":{"type":"string","minLength":1,"maxLength":256},
"state":{"enum":["running","stopped","other","unknown"]}},
"required":["service","state"]},
"health":{"type":"object","additionalProperties":false,
"properties":{"session":{"enum":["active","stopped","changed","unknown"]},
"profile":{"type":"string","minLength":1,"maxLength":64},
"build":{"type":"string","minLength":1,"maxLength":64},
"readAgeSec":{"type":"integer","minimum":0,"maximum":9007199254740991},
"lostEvents":{"type":"integer","minimum":0,"maximum":9007199254740991},
"unattributed":{"type":"integer","minimum":0,"maximum":9007199254740991},
"queuePct":{"type":"integer","minimum":0,"maximum":100}},
"required":["session","profile","build","readAgeSec","lostEvents","unattributed","queuePct"]},
"networkWindow":{"type":"object","additionalProperties":false,
"properties":{"windowStartUtc":{"type":"string","format":"date-time","pattern":"Z$"},
"windowEndUtc":{"type":"string","format":"date-time","pattern":"Z$"},
"windowSeconds":{"const":60},
"processEvidenceRef":{"type":"string","minLength":1,"maxLength":160},
"localIP":{"anyOf":[{"type":"string","format":"ipv4"},{"type":"string","format":"ipv6"}]},
"localPort":{"type":"integer","minimum":0,"maximum":65535},
"series":{"enum":["send-event-v1","burst-50","burst-100","burst-250"]},
"intervalCount":{"type":"integer","minimum":0,"maximum":9007199254740991},
"meanSendIntervalMs":{"type":["number","null"],"minimum":0,"maximum":1e+30},
"intervalM2Ms2":{"type":["number","null"],"minimum":0,"maximum":1e+30},
"process":{"type":"string","minLength":1,"maxLength":160},
"pid":{"type":"integer","minimum":0,"maximum":9007199254740991},
"processStarted":{"type":"string","format":"date-time","pattern":"Z$"},
"parent":{"type":"string","minLength":1,"maxLength":160},
"destinationIP":{"anyOf":[{"type":"string","format":"ipv4"},{"type":"string","format":"ipv6"}]},
"destinationPort":{"type":"integer","minimum":0,"maximum":65535},
"transport":{"enum":["TCP","UDP"]},
"activeConnections":{"type":"integer","minimum":0,"maximum":9007199254740991},
"connectionsOpened":{"type":"integer","minimum":0,"maximum":9007199254740991},
"sendEvents":{"type":"integer","minimum":0,"maximum":9007199254740991},
"receiveEvents":{"type":"integer","minimum":0,"maximum":9007199254740991},
"medianSendIntervalMs":{"type":["number","null"],"minimum":0,"maximum":1e+30},
"intervalStdDevMs":{"type":["number","null"],"minimum":0,"maximum":1e+30},
"bytesSent":{"type":"integer","minimum":0,"maximum":9007199254740991},
"bytesReceived":{"type":"integer","minimum":0,"maximum":9007199254740991},
"lostEvents":{"type":"integer","minimum":0,"maximum":9007199254740991},
"httpRequestCount":{"type":"null"}},
"required":["windowStartUtc","windowEndUtc","windowSeconds","processEvidenceRef","localIP","localPort","series","intervalCount","meanSendIntervalMs","intervalM2Ms2","process","pid","processStarted","parent","destinationIP","destinationPort","transport","activeConnections","connectionsOpened","sendEvents","receiveEvents","medianSendIntervalMs","intervalStdDevMs","bytesSent","bytesReceived","lostEvents","httpRequestCount"]}},
"oneOf":[{"properties":{"kind":{"const":"serviceInventory"},
"items":{"items":{"$ref":"#/$defs/serviceInventory"},
"maxItems":500}}},{"properties":{"kind":{"const":"health"},
"items":{"items":{"$ref":"#/$defs/health"},
"maxItems":1}}},{"properties":{"kind":{"const":"networkWindow"},
"items":{"items":{"$ref":"#/$defs/networkWindow"},
"maxItems":500}}}]}
```

**Provedená kontrola kontraktu.** V lokálním validátoru prošly tři sestavené pozitivní instance. Odmítnuto bylo 24 negativních variant. U každého druhu šlo o zápornou sekvenci, cizí pole v obálce, prázdné položky, neznámý typ, cizí pole v položce, 501 položek a vadný čas. Navíc nesoulad typu s položkou, port 65536 a fronta 101 %. Toto je pouze strukturální část T25.

Kontrolu uložit jako t25.py a spustit příkazem `python -I t25.py Access-Guardian-v0.6.md` s knihovnou jsonschema a rozšířením format. Kontrola velikosti používá samostatně obálku ukázky a opakovanou síťovou položku.

```python
import json, sys, re
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
doc = Path(sys.argv[1]).read_text(encoding='utf-8')
f = chr(96)*3
sv,net,health,schema = map(json.loads,re.findall(f+'json\n(.*?)\n'+f,doc,re.S))
types = ['serviceInventory','health','networkWindow']
Draft202012Validator.check_schema(schema)
v=Draft202012Validator(schema,format_checker=FormatChecker())
for n,(kind,item) in enumerate(zip(types,[sv['items'][0],health,net])):
 ex=dict(sv,kind=kind,items=[item],reportId=sv['reportId'][:-1]+str(n))
 v.validate(ex)
 for bad in [dict(ex,sequence=-1),dict(ex,extra=1),dict(ex,items=[]),dict(ex,kind='unknown'),dict(ex,items=[dict(item,extra=1)]),dict(ex,items=[item]*501),dict(ex,observedAt='x')]:
  assert not v.is_valid(bad)
assert not v.is_valid(dict(sv,kind='health',items=[net]))
assert not v.is_valid(dict(sv,kind='networkWindow',items=[dict(net,destinationPort=65536)]))
assert not v.is_valid(dict(sv,kind='health',items=[dict(health,queuePct=101)]))
def size(count):
    obj = dict(sv,kind='networkWindow',items=[net]*count)
    return len(json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode())
assert size(402) <= 262144 < size(403)
assert size(500)==325244 and size(20)==13244
print('T25: 3 valid, 24 rejected, byte limits OK')
```

```text
T25: 3 valid, 24 rejected, byte limits OK
```

## Příloha IV · Vypořádání oponentury v0.4 a podklady pro další revizi

### Co odhalil původní model

Ve v0.4 byla neúplnost pevně přiřazena jménu U5. Po výpočtu výchozího stavu byly odebrány ze seznamu vstupních vazeb dvojice (U1, A) a (U3, Zakaz). Ostatní vstupy zůstaly stejné.

| Identita | Úplný původní vstup | Výsledek po vynechání vazby | Požadavek při doložené chybě exportu |
|---|---|---|---|
| U1 | RW- → RW- | R-- → --- | ??? → ??? |
| U3 | -W- → -W- | RW- → RW- | ??? → ??? |

**Z pouhé absence řádku nelze určit, zda členství opravdu zaniklo.** Zdroj musí ke každému dotčenému rozsahu dodat identifikátor snímku, stav dokončení, chyby čtení a důkaz pokrytí včetně vnořených skupin. Při mezeře určit zasažené identity. Nelze-li je ohraničit, označit celý dotčený rozsah jako neurčený. Tiché vynechání při falešném prohlášení úplnosti může odhalit až srovnání s jiným podkladem.

### Přijaté požadavky

Změny návrhu jsou zahrnuty v tomto vydání. Nativní přejímky jsou otevřené.

| Nález | Změna a ověřovací zkouška | Odpovědnost |
|---|---|---|
| N1 | Při výpadku cíle pozastavit odběr a průběžně ověřovat dostupnost. Limit osmi chyb ponechat pro vadnou položku. T06 po dvou hodinách bez SQL očekává nulu zdravých zpráv v ruční frontě a následné dočtení | Provoz příjmu |
| N2 | Po 202 ponechat původní zprávu u klienta do potvrzení SQL pro konkrétní registraci, ID a otisk. Test T17 ztratí kopii fronty po 202 před commitem. Obnovit z klienta, ověřit jediný účinek. Pokud zaniknou obě kopie, přiznat ztrátu. Registr stvrzenek sám obsah neobnoví | DBA a provoz |
| N3 | Pokud C1 pouze přidává záchyty k C0, při stejných vstupech nemůže záchyt ztratit. Předem stanovit požadovaný přínos a maximální nárůst falešných poplachů. Přepočítat velikost vzorku podle směru neshod a shluků hostitelů i scénářů. 196 párů zatím nepřebírat | Vedoucí experimentu |
| N4 | Vynutit kontrolu úplnosti podle zdroje, zopakovat mutace T15 a slepý test T01 | Autor modelu |
| N5 | Před G-A sjednotit výmaz pracovních exportů s přezkoumatelností. Pro nezbytný výřez schválit účel, přístupy, pevnou maximální dobu a výmaz i při neuzavřeném případu. T21 ověří dohledání před výmazem a nedostupnost po něm | Správce údajů |
| N6 | Uplatnit současně 500 položek a 256 KiB na tělo. Dávku dělit podle skutečných bajtů před odesláním. T25 obsahuje kód záporných případů a vyžaduje ověřit hranice obou limitů | Autor API |
| N7 | Oddělit kapacitu tří klientů od dimenzování firmy. Změřit skutečný počet kombinací, špičku, režii, dobu vyprázdnění fronty a chování při zaplnění | Provoz |

**Kontrolní přepočet N6 a N7.** Kompaktní UTF-8 JSON s obálkou příkladu serviceInventory, druhem networkWindow a opakovanou ukázkovou položkou má při 500 položkách 325 244 B. Do limitu se vejde 402 těchto konkrétních položek. Univerzální počet nelze odvodit. Při jedné dávce 20 položek za minutu vychází 13 244 B na dávku. Tři PC vytvoří asi 54,6 MiB za den, 200 PC asi 3,55 GiB. Centrální 1 GiB vystačí ve druhém scénáři asi 6,76 h. Jde o předpoklad bez dalších zpráv a úložné režie. Počet 20 je parametr scénáře.

### Požadovaný výstup

Uveďte samostatný verdikt **pokračovat / pokračovat s podmínkami / zastavit** pro syntetickou laboratoř Windows, čtecí audit se skutečnými údaji, vlastní příjem B, experiment C a produkci. U každého oddělte vady návrhu od chybějícího měření. Označte, co jste četli, přepočítali nebo spustili. Hodnoťte kvalitu návrhu, průkaznost výsledků a připravenost nasazení odděleně.

1. Kde může běžet automatizace, o níž systém nebude vědět? Na jakém důkazu založíte vazbu mezi účtem procesu a identitou aplikace na cíli?
2. Jak byste rozlišili běžnou synchronizaci, neevidovanou automatizaci a schváleného agenta, který právě překročil své oprávnění? Co lze účinně omezit ještě před určením původce?
3. Který údaj může být falešný po převzetí PC02 a který při ztrátě SRV01? Jak byste nezávisle doložili tvrzení o aktuálním stavu?
4. Při kterém přerušení může zmizet zpráva, i když klient obdržel 202? Co skutečně dokládá B-SYN-01 a co musí ověřit T17?
5. Jsou C0 a C1 srovnatelné při různé dostupnosti dat? Navrhněte případ, kdy by se závěr o přínosu změnil po zahrnutí neurčených případů.
6. Kterou část lze vypustit bez ztráty hodnoty pro správce? Jaký nejlevnější experiment by to prokázal?

| ID nálezu a oddíl | Konkrétní důkaz nebo protipříklad | Blokovaná fáze | Doporučená změna | Zkouška nápravy a vlastník |
|---|---|---|---|---|
| … | … | … | … | … |

Uzavřete posudek třemi prioritami. Pokud chybí závěrečný kontrolní řádek, uveďte poslední dostupný oddíl a nehodnoťte nepřečtenou část.

## Příloha V · AG-SYN-06 – jak vyhodnotit činnost pod různými účty

Spustit samostatně v Pythonu 3 bez optimalizace. Model má pevný registr povolení. U známé dvojice identit se seznam operací považuje za úplný. Chybějící registrace vede k prověření. Ve skutečné síti musí být každá vazba získána a ověřena podle § 1.

```python
# AG-SYN-06. Fiktivní, již propojená pozorování.
# Klíč politiky = nasazení, identita běhu, identita na cíli.
policy = {
    ('Invoice','gMSA','App1'): {('ERP','draft')},
    ('Sync','U2','App2'): {('LAB','read')},
    ('Cloud','Scheduler','App3'): {('Archive','read')},
}
def decide(run, actor, target, resource, action, result, linked=True):
    if not linked:
        return 'unattributed'
    key = (run,actor,target)
    if key not in policy:
        return 'review-identity' if any(k[0]==run for k in policy) else 'review-owner'
    if (resource,action) in policy[key]:
        return 'in-scope' if result=='ok' else 'check-result'
    return {'ok':'incident','denied':'attempt'}.get(result,'verify-impact')

cases = [
    (('Invoice','gMSA','App1','ERP','draft','ok'),'in-scope'),
    (('Invoice','U2','App1','ERP','draft','ok'),'review-identity'),
    (('Sync','U2','App2','LAB','read','ok'),'in-scope'),
    (('Unknown','U2','App2','LAB','read','ok'),'review-owner'),
    (('Invoice','gMSA','App1','ERP','export','denied'),'attempt'),
    (('Invoice','gMSA','App1','ERP','export','ok'),'incident'),
    (('Cloud','Scheduler','App3','Archive','read','ok'),'in-scope'),
    (('Unknown',None,None,None,None,None,False),'unattributed'),
]
for index,(data,expected) in enumerate(cases,1):
    actual = decide(*data)
    assert actual == expected
    print(index,actual)
```

```text
1 in-scope
2 review-identity
3 in-scope
4 review-owner
5 attempt
6 incident
7 in-scope
8 unattributed
```

Případy 1–2 odlišují účty stejného nasazení, 3–4 dvě aplikace pod jedním účtem. V případě 5 cíl požadavek zastavil. V případě 6 úspěšná operace mimo rozsah vyžaduje řešení incidentu. Případ 7 nemá lokální proces a případ 8 nemá dostatek podkladů k přiřazení.

**Meze důkazu.** Osm shod s předem zadanými očekáváními ověřuje pouze logiku této klasifikace. Model neobjevuje procesy, neověřuje použití AI, nekontroluje přístup na skutečném cíli a neměří detekční úspěšnost T26–T33.

**Konec AG-0.6 · 13 číslovaných oddílů · 5 příloh · 20 pravidel · 33 testů · 3 modely Python a validátor T25.**

<a id="technologie-55"></a>

## Rozhodnutí 55 D · technologický základ

**Schváleno 1. 1. 2027.** Pro aplikační kód a služby Windows používáme C# a .NET 10 LTS. PostgreSQL je výchozí databáze pro nové úložiště. Python slouží pro experimenty a testy.

Pro AGReader a AGApi platí [Rozhodnutí 01](ROZHODNUTI-01-sber-pres-API.md). Spojení přes mTLS zahajuje server. Zachovat oddělené identity sběru, zápisu a přehledu. Scénář SQL Serveru ve v0.6 zůstává laboratorním podkladem. Bod 55 neschvaluje migraci ani nákup licence. Před výběrem konkrétního nasazení doložit oddělení oprávnění a atomický zápis dávky s pořadovým číslem podle R06 a R10. Testy R01–R10 zůstávají otevřené.

Jde o rozhodnutí o vývoji. Provozní ověření a nasazení vyžadují samostatné doložení.
