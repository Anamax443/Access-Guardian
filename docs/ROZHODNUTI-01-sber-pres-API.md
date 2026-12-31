# Rozhodnutí 01 · Vlastní hlídač a čtení přes API

**31. 12. 2026 · Doplňuje [Access Guardian v0.6](Access-Guardian-v0.6.md). Kde se liší, platí tento dokument.**

Stav: návrh k ověření v laboratoři. Nic z popsaného zatím neběží.

## Co se mění proti v0.6

| Oblast | v0.6 | Nově |
|---|---|---|
| Vlastní sběr (varianta B) | Odložit do doložení mezery | Základ řešení. Hlídač poběží na stanicích i serverech |
| Přenos (§ 3–4) | Stanice posílá `POST /v1/reports` | Server čte z počítače přes API jen pro čtení |
| Odesílač `AGReporter` (§ 3, § 8) | Odchozí HTTPS s identitou počítače | Nahrazuje ho `AGApi`. Hlídač nic neodesílá |
| Ověření (§ 3–4, B02) | Kerberos s účtem počítače, mTLS jen k posouzení pro zařízení mimo doménu | mTLS pro všechny počítače. Server eviduje certifikát každého počítače a jeho vazbu na SID a objectGUID účtu v AD. Nový certifikát přijme až po ověření této vazby |
| Izolace počítače | Systém počítače neizoluje | Beze změny: systém nic nepřepíná. Karanténu provede správce ručně ve správě sítě |

Beze změny zůstávají pravidla pro práci s nejistotou, ochranu údajů (G-A, G-M), retenci a přejímací testy, které nezávisí na směru přenosu. Podrobné sledování síťového provozu přes ETW zůstává odložené.

**Proč.** Hlavní otázka zní, kdo co v síti dělá. Bez hlídače na každém počítači na ni dnes nelze odpovědět.

## Kdo běží pod jakým účtem

| Část | Účet | Smí | Nesmí |
|---|---|---|---|
| Čtečka na PC | `NT SERVICE\AGReader` | Číst procesy, úlohy, služby, spojení a vybrané události. Zapsat hlášení do místní fronty | Na síť. Měnit nastavení Windows |
| API na PC | `NT SERVICE\AGApi` | Číst místní frontu a vydat ji serveru. Použít soukromý klíč certifikátu počítače pro TLS. Zapsat záznam o přístupu do vlastního protokolu | Číst protokol Zabezpečení, zapisovat do fronty, navazovat odchozí spojení. Kód API žádné protokoly událostí nečte a nespouští programy |
| Sběr na SRV01 | gMSA pro sběr | Volat API počítačů, předat data k zápisu | Přihlásit se na PC, přistupovat do SQL |
| Zápis na SRV01 | Jiná gMSA | Přidat záznam přes uloženou proceduru a převzít od ní poslední potvrzené číslo | Číst, měnit a mazat historii |
| Přehled na SRV01 | Třetí gMSA, jen pro konzoli správce | Číst data pro přehled z SQL přes určené pohledy nebo procedury | Zapisovat, měnit a mazat v SQL, volat API počítačů, měnit nastavení sítě |

Účty `NT SERVICE` jsou místní pro daný počítač a nemají heslo, které by někdo spravoval. Účty serveru jsou gMSA, každá služba má vlastní. Heslo spravuje doména a smí ho získat jen server, na kterém služba běží, tedy SRV01. Žádná gMSA nemá práva správce ani interaktivní přihlášení. Žádný účet serveru se na PC neukládá. Sběrný účet na PC nedostane žádná přidělená práva a zásady skupiny mu zakážou místní, síťové i vzdálené přihlášení. Čtení přes API to neomezí, protože server se prokazuje certifikátem, ne přihlášením do Windows.

**PC nemá na server právo zápisu a nikdy se k němu nepřipojuje.** Spojení vždy zahajuje SRV01. Do SQL zapisuje jen zápisová služba na SRV01. Firewall na SRV01 zakáže příchozí spojení z počítačů na sběrnou službu.

Protokol Zabezpečení (například událost 4688, spuštění procesu) účet `NT SERVICE\AGReader` ve výchozím stavu nepřečte. Pro tento zdroj se zařadí do místní skupiny Event Log Readers, což mu dovolí číst i ostatní protokoly událostí. Události 4688 vznikají jen při zapnutém auditu vytváření procesů, záznamy o zablokovaném spuštění jen při nasazené politice AppLocker nebo App Control.

## API na počítači

| Volání | Vrací |
|---|---|
| `GET /v1/stav` | ID řady, verzi, čas posledního čtení, nejstarší dostupné číslo (u prázdné fronty žádné), poslední přidělené číslo, počet ztracených záznamů |
| `GET /v1/hlaseni?od=N` | ID řady a záznamy s číslem vyšším než N, nejvýše 500 a nejvýše 256 KiB |

1. Jiná metoda, cesta nebo parametr se odmítne. `N` je pouze nezáporné celé číslo. API nepřijímá tělo požadavku.
2. API nic nespouští, nemění ani nemaže. Neexistuje volání pro příkaz, nastavení ani aktualizaci.
3. Server si pro každý počítač a řadu pamatuje poslední číslo potvrzené v SQL. Uložená procedura zapíše dávku i toto číslo v jedné transakci a vrátí ho zápisové službě, ta ho předá sběru. Sběr se posune až po tomto potvrzení. Opakovaně přečtený záznam se podle počítače, ID řady a čísla neuloží dvakrát. Potvrzení na PC server neposílá. Fronta maže nejstarší záznamy po dosažení velikosti nebo stáří a ztrátu započítá.
4. Mezera vzniká, když je nejstarší dostupné číslo vyšší než poslední uložené + 1, nebo když je fronta prázdná a poslední přidělené číslo je vyšší než poslední uložené. Čísla se v řadě nikdy nepoužijí znovu.
5. Nová instalace zakládá novou řadu s novým ID. Při jiném ID začne server od nuly a zapíše přerušení.
6. Je-li ID stejné, ale poslední přidělené číslo nižší než uložené, jde o obnovu ze zálohy nebo o zásah. Server zapíše nález, čtení této řady pozastaví a počká na založení nové.

## Zabezpečení spojení

- **Oboustranné ověření certifikátem (mTLS).** PC pustí jen certifikát sběrného serveru. Server ověří certifikát konkrétního PC. Server při čtení neposílá doménové přihlášení, takže ho napadené PC nemůže zneužít.
- **Zneplatnění certifikátu.** API nekontroluje zneplatnění online, protože nesmí ven. Povolené otisky certifikátu sběrného serveru má v místním seznamu, který smí měnit jen oddělená správa. Zneplatnění znamená odebrat otisk na všech počítačích. Při výměně platí dočasně starý i nový otisk. Chybějící nebo nečitelný seznam znamená odmítnout všechna volání.
- **Webový server a klíče.** API používá Kestrel ve vlastním procesu, ne HTTP.sys, aby šlo pravidla firewallu vázat na službu AGApi. Každá služba běží v samostatném procesu a má zapnutý SID služby. Právo číst soukromý klíč certifikátu počítače dostane navíc jen `NT SERVICE\AGApi`, na SRV01 ke klíči sběrného certifikátu jen gMSA pro sběr. Po každé obnově certifikátu se právo ověří, protože nový klíč ho nemusí převzít.
- **Firewall.** Příchozí spojení na jediný port jen z adresy SRV01, v běžném provozu jen v doménovém profilu. Pro karanténu existuje druhé pravidlo pro soukromý a veřejný profil, omezené na adresu SRV01 a místní adresy karanténní sítě, protože bez řadiče domény se doménový profil nemusí použít. Adresa sama nenahrazuje certifikát. Čtečka má síť zakázanou v obou směrech, API má zakázaná odchozí spojení.
- **Identita počítače.** Určuje ji ověřený certifikát, nikdy jméno uvedené v hlášení.
- **Omezení zátěže.** Jedno souběžné spojení, krátké časové limity a nejvyšší počet požadavků za minutu.
- **Záznam přístupu.** Volání, která projdou firewallem, zapíše API do vlastního protokolu událostí, včetně neúspěšného ověření certifikátu. Spojení zablokovaná firewallem API nevidí. Zaznamená je audit Windows Filtering Platform (události 5152 a 5157), který je nutné zapnout jen pro neúspěšné pokusy a ověřit jeho objem. Čtečka oba zdroje přečte a předá v hlášení. Pokus odjinud než ze SRV01 je bezpečnostní nález.
- **Odpověď je nedůvěryhodný vstup.** Server kontroluje velikost a přesný formát, nesleduje přesměrování a nic z obsahu nespouští.
- **Aktualizace** jdou mimo API jako podepsaný balíček přes oddělenou správu.

SRV01 slouží jen Access Guardianu. Soukromý klíč sběrného certifikátu bude uložený v TPM serveru SRV01. Samotné označení klíče jako neexportovatelného proti správci serveru nestačí. Ani TPM nezabrání útočníkovi použít klíč přímo na ovládnutém SRV01.

## Zbývající rizika

| Riziko | Dopad | Omezení |
|---|---|---|
| Otevřený port na každém PC | Chyba v API by byla dostupná na všech počítačích | Malé API, omezený účet, firewall, certifikát, testy neplatných vstupů |
| Ovládnutý SRV01 | Útočník přečte hlášení všech počítačů a může zkoušet chyby v API | Žádná přidělená práva na PC, zakázané přihlášení, vyhrazený server, možnost odebrat otisk certifikátu |
| Ovládnuté PC | Správce počítače může hlášení zfalšovat nebo zastavit | Porovnání s bránou a cílovými službami, mezera se zobrazí jako neznámý stav |
| Vypnuté PC nebo notebook mimo firmu | Data přijdou později, při zaplnění fronty část chybí | Dočtení po návratu, započtená ztráta |
| Účet `NT SERVICE` nevidí vše | Mohou chybět údaje o cizích procesech a některých úlohách, bez členství v Event Log Readers i celý protokol Zabezpečení | Změřit v prvním kroku. Vyšší práva jen pro doloženou mezeru, jen čtečce bez sítě |

## Karanténa

Konzole nemá tlačítko pro karanténu a žádná část Access Guardianu nemá přístup ke správě sítě. Konzole ukáže důkazy. Správce je posoudí a počítač přesune do izolované VLAN pro kabel i Wi-Fi sám, pod svým účtem ve správě sítě. Z ní zůstane povolené jen čtení ze SRV01 a správa antiviru. SRV01 musí znát novou adresu počítače, například z DHCP karanténní sítě. Totožnost počítače dál ověřuje podle certifikátu. Servery se neizolují jako celek, řadiče domény se neizolují nikdy automaticky. Karanténa nezastaví cloudového agenta, mobilní hotspot ani počítač mimo firmu. Každý přesun i návrat správce zaznamená: kdo, kdy a proč. Přesný postup závisí na použitých switchích a Wi-Fi a není ještě sepsán.

## Ověření před rozšířením

| ID | Zkouška | Podmínka přijetí |
|---|---|---|
| R01 | Čtečka pod `NT SERVICE\AGReader` | Seznam toho, co přečte a co ne, porovnaný s výpisem správce |
| R02 | Volání z jiného počítače | Firewall spojení nepustí. Se zkušebně otevřeným firewallem ho odmítne ověření certifikátu. Oba pokusy jsou zapsány |
| R03 | Volání bez certifikátu, s cizím a s certifikátem, jehož otisk byl odebrán. Chybějící seznam otisků | Žádná data, pokus je zapsán |
| R04 | Jiná metoda, cesta, parametr, záporné a příliš velké číslo | Odmítnuto, služba běží dál |
| R05 | API se pokusí číst protokol Zabezpečení, zapsat do fronty a spojit se na jiný počítač včetně SRV01. Čtečka se pokusí spojit s jiným počítačem | Vše zamítnuto. Protokoly Application a System smějí ve výchozím stavu číst všechny služby, zbytkový přístup se zapíše do výsledku |
| R06 | Vypnuté PC, zaplněná i prázdná fronta, nová instalace, obnova ze zálohy, výpadek SQL během zápisu | Mezera je vidět, nic se nevydává za aktuální stav, žádný záznam se neztratí bez započtení ani neuloží dvakrát |
| R07 | PC vydává hlášení se jménem jiného počítače | Záznam druhého počítače se nezmění, vznikne nález |
| R08 | Vadná a příliš velká odpověď z PC | Server ji odmítne a pokračuje dalším počítačem |
| R09 | Čtení počítače přesunutého do karantény | SRV01 hlášení přečte, jiný počítač se nepřipojí |
| R10 | Účet přehledu se pokusí v SQL zapsat, změnit a smazat záznam a zavolat API počítače | Vše zamítnuto, přehled dál čte |

## Postup

1. Hlídač na jednom počítači bez sítě, měření R01.
2. API a čtení z jednoho serveru, R02–R05, R07 a R08.
3. SQL a stránka „Co kde běží“, R06 a R10.
4. Další počítač a server.
5. Upozornění na novinky a postup ruční karantény, R09.

Skutečné údaje zaměstnanců až po rozhodnutích G-A a G-M podle v0.6. Na řadiče domény se zkušební hlídač neinstaluje.
