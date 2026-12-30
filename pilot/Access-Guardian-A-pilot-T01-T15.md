# Access Guardian v0.3 • Pilot A
## Dopad deaktivace účtu a změny oprávnění Everyone

**Běh A-SYN-01 · 30. 12. 2026 · Výhradně syntetická data · Protokol pro IT a vlastníky služeb**

**Rozhodnutí pro modelový případ.** Předat k nápravě tři provozní vazby a chybějícího nástupce správce ERP. Před změnou sdílení vyžádat rozhodnutí vlastníka o U2 a doplnit token U5. Žádné účty, soubory ani oprávnění ve Windows se tímto během nezměnily.

| Zkouška | Provedeno | Zbývá k přejímce |
|---|---|---|
| T01 | Porovnání vložených syntetických vazeb s očekávaným výsledkem, kontrolní účet a kontrola nezměněných vstupů | Ověřit získání konfigurace z podporovaných exportů, provést funkční zkoušky služeb a náhradního přístupu |
| T15 | Výpočet na kopii zjednodušeného seznamu oprávnění pro pět identit, dvě varianty a tři operace | Porovnat všechny výsledky s nativním přístupem přes SMB v izolované Windows laboratoři |

Oba výpočty proběhly v Pythonu. V příloze je celý opakovatelný příklad včetně dat a očekávaných hodnot. Neproběhlo připojení k AD, SQL, doménovým řadičům ani skutečné stanici. Testuje se logika prototypu. Stav obou přejímek je **otevřeno**.

## 1. Rozhodovací report T01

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

## 2. Rozhodovací report T15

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

### Nativní přejímka na kopii

1. V oddělené laboratoři zaznamenat verzi Windows, vlastníka, dědičnost, skupiny, obě původní ACL a kontrolní soubor. Správce laboratoře musí mít nezávislou cestu k obnově. Zajistit, aby zkouška nenarušila ostatní data.
2. Pro každou identitu vytvořit samostatnou síťovou relaci. Ověřit skutečnou identitu a token. Přes stejnou UNC cestu samostatně otestovat čtení dat, zápis do testovacího souboru a změnu DACL na jednorázové kopii. Mezi pokusy obnovit výchozí podmínky.
3. Odebrat pouze E1 z kopie, zkontrolovat rozdíl ACL a obnovit relace. Zopakovat testy. Do protokolu zapsat zdroj, čas UTC, operaci, předpoklad, skutečný výsledek, případný kód chyby a důkaz.
4. Odlišit skutečné zamítnutí přístupu od výpadku sdílení. Při neshodě, neúplném tokenu nebo nepodporované podmínce označit výsledek jako neurčený. U5 zopakovat i po doplnění tokenu s novým očekáváním.
5. Obnovit uloženou ACL kopie a znovu ověřit čtení U2. Vyžádat schválení vlastníka dat i správce změny. Vlastnictví, privilegia, UAC, podmíněné položky a rozdíly mezi místním a síťovým tokenem nejsou v modelu simulovány.

## 3. Kontrolní list pro další běh

| Položka | Povinný záznam |
|---|---|
| Rozsah | ID běhu, předmět změny, jmenovatel v každé kategorii, výslovná vyloučení |
| Důkaz | ID, zdroj, místo vzniku, správní kontrola, čas pozorování i přijetí, úplnost, ztráty, nejistota, odkaz |
| Závěr | Tvrzení, alternativní vysvětlení, co je potvrzeno nezávisle a vůči jakému selhání |
| T01 | Objekt, vazba, účet, poslední a příští běh, náhradní identita, výsledek funkčního testu |
| T15 | Identita, cesta, operace, verze ACL, výpočet a pozorování před/po, rozdíl |
| Změna | Náprava, termín, vlastník, zástupce, schvalovatel odlišný od analytika, rollback a jeho ověření |
| Uzavření | Datum, rozhodnutí, nevyřešená rizika, rozsah dalšího pokusu |

### Zdroje a minimální oprávnění pro první řez

| Zdroj | Navržený vstup od vlastníka | Meze |
|---|---|---|
| AD a místní skupiny | Čtecí export SID, přímých členství, lokálních skupin hostitele a funkčních rolí | Chybějící doména či lokální skupina může změnit token |
| Služby a úlohy | Správce dodá vybrané vlastnosti Win32_Service a Get-ScheduledTask včetně identity a spouštěče, bez argumentů a tajemství | Bez testu není potvrzen úspěšný běh |
| SQL Agent | DBA poskytne omezený výpis vlastníků, kroků, kontextů a historie testovacího jobu | Bez oprávnění k metadatům označit nepokryto |
| SMB a NTFS | Vlastník dodá Get-SmbShareAccess a bezpečnostní deskriptory přes Get-Acl včetně pořadí a dědičnosti | Výpis ACL ověřit nativními pokusy |
| ERP a Archiv | Správce dodá seznam oprávněných správců a důkaz funkčního přihlášení | Seznam rolí nemusí obsahovat všechny nouzové identity |

IIS, Business Central, další databáze a aplikační tajemství jsou mimo tento běh. Do kalkulace pracnosti oddělit exporty, normalizaci, vlastní kód, nativní laboratoř, právní posouzení a A04. Původních 10 člověkodnů zůstává hypotézou. Žádný nový konektor nepovažovat za nutný bez záznamu dostupného nástroje, licence, pokusu, chybějícího důkazu a vlastníka nákladů.

## 4. A04 – pracovní matice pro správce

Čísla ve sloupci B9 označují testy [standardu v1.0, strana 15](https://github.com/Anamax443/Access-Guardian/blob/main/docs/Autentizace_a_sprava_identit_vzorovy_standard_v1.0_.pdf). Projektové T01–T21 mají vlastní číslování. U P-19 vybírá testy třída aplikace a rozsah změny. Podmínky pravidel určuje plný standard. Syntetický scénář se do výsledku souladu nezapočítává.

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

U P-05 doplnit samostatně evidenci výdeje dvou fyzických prostředků a datum testu. U P-16 oddělit bezpečnostní logy podle režimu standardu od krátkodobé experimentální telemetrie. Standard zmiňuje 18 měsíců pro vyšší režim. Použitelnost na organizaci a konkrétní záznamy nebyla ověřena.

## 5. Rozhodnutí před přechodem na skutečná data

Oba rozsahy se schvalují zvlášť. Oddělení je návrh organizace práce. Právní posouzení může určit, že je nutné hodnotit společné dopady. Ani čtecí přístup k účtům automaticky neznamená anonymní data.

- [ ] **A – konfigurace.** Zapsat účel, právní základ, atributy, příjemce, omezení přístupu, informační povinnosti, retenci, postup výmazu, vlastníka a rozhodnutí o nutnosti posouzení vlivu (DPIA). Nepřebírat plošné historie aktivity.
- [ ] **B/C – průběžná telemetrie.** Samostatně doložit nezbytnost, méně invazivní alternativy, přiměřenost, posouzení § 316 zákoníku práce, případné přímé informování, oddělení identifikátorů, přístupy a audit exportu. Vyloučit hodnocení produktivity.
- [ ] **Obě části.** Při pravděpodobném vysokém riziku provést DPIA před zahájením zpracování. Zaznamenat rozhodnutí správce, datum a případné stanovisko pověřence. Tento dokument nepředstavuje schválení.

Podklady pro posouzení jsou [GDPR, zejména čl. 35](https://eur-lex.europa.eu/legal-content/CS/TXT/?uri=CELEX:32016R0679), [SÚIP k § 316](https://www.suip.cz/documents/20142/43720/ochrana_os_2024.pdf/3a5a9e22-1efa-d0ae-2e2b-e888b489451e) a [Microsoft k pořadí položek DACL](https://learn.microsoft.com/en-us/windows/desktop/secauthz/order-of-aces-in-a-dacl).

## 6. Co z oponentur odložit do dalšího rozhodnutí

- **B** otevřít jen pro doloženou mezeru. Zkoušet samostatně commit příjmu a commit výsledku SQL včetně pádu mezi nimi. Potvrzenou zprávu po obnově dohledat, při opakování nevytvořit druhý výsledek. Ztrátu lokální fronty posuzovat podle ověřené zálohy. Ověřit zdraví sběru mimo SRV01. Kopie ze SRV01 nedokládá úplnost původních událostí.
- **C** porovnat s výchozí variantou bez ETW. Například spojit první výskyt procesu mimo evidenci s novým cílem, pokud to existující zdroje dokládají. Na totožných bězích hodnotit přínos časování navíc. Zahrnout nepravidelnou automatizaci i legitimní synchronizaci. Předem určit velikost sady, minimální přínos, intervaly nejistoty a limit práce analytika. Bez přínosu nebo při neúplné atribuci nerozšiřovat.
- **Prevence – návrh T22.** Na izolovaném zařízení ověřit záznam neschváleného neškodného klienta při auditní politice, zamítnutí při vynucení a zachování funkce schváleného klienta. Poté ověřit návrat politiky. Neprovedeno.

## Příloha – spustitelná syntetická sada

Blok je určen pro Python 3 bez přepínače optimalizace. Využívá pouze data v paměti. Při odchylce od očekávání se zastaví na příslušné kontrole.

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

def evaluate(u,acl,fs=ntfs):
    if u=='U5' or fs is None or acl is None:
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
```
