___________________________________________________________________________________________

Podklady ke školení

M/TEXT TONIC
Šablony

Copyright © 2023 kühn & weyh Software GmbH

KadeL Data servis, spol. s r.o.

Republikánská 45

312 00 Plzeň

www.kadel.cz
____________________________________________________________________________________

Obsah
Úvod ............................................................................................................................................................... 3

Práce s M/Workbench .................................................................................................................................. 4

Eclipse ......................................................................................................................................................... 7

Založení projektu .................................................................................................................................... 10

Vytvoření stylů ......................................................................................................................................... 12

Vytvoření rozvržení stránky (Layout) .................................................................................................... 16

Datový model, mapování dat a zdroje dat ........................................................................................... 24

Datový model „Zákazník“ ................................................................................................................... 24

Vytvoření šablony dokumentu .............................................................................................................. 32

Záložky „Vlastnosti“, „Data“ a „Chyby“:.............................................................................................. 33

Uživatelská interakce .............................................................................................................................. 44

Průvodce uživatelskou interakcí ........................................................................................................ 47

Práva ......................................................................................................................................................... 48

Zobrazení šablony ve vyhledávacím stromu šablon .......................................................................... 49

Metadata projektu .............................................................................................................................. 49

Synchronizace projektu .......................................................................................................................... 51

Testování výsledku v prohlížeči ......................................................................................................... 56

Šablona Vyúčtování .................................................................................................................................... 57

Opakované využití zdrojů ....................................................................................................................... 60

Parametr pro modul ............................................................................................................................... 67

Styly ........................................................................................................................................................... 71

Tabulky ..................................................................................................................................................... 74

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 2 z 84

Úvod

Na začátku školení obdržíte od školitele odkaz na server (zpravidla e-mailem) vytvořený přímo
pro Vaše školení a zde si stáhnete veškeré potřebné podklady. Po kliknutí na odkaz se zobrazí
následující obrazovka, kde zvolíme možnost “Download client package”. Ve stažené složce se
nachází všechny aplikace a zdroje potřebné pro Vaši práci během školení.

Po rozbalení stažené složky vidíte následující strukturu:

Ze složky “clients” lze spustit Workbench, ze složky “skoleni” zase využijete různé zdroje, data,
logo, skripty, datové moduly, texty připravené ke zkopírování do šablony a podobně.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 3 z 84

Práce s M/Workbench

V rámci školení vytvoříte dvě šablony dokumentů, na kterých si vyzkoušíte všechny dostupné

funkce a zorientujete se v prostředí nástroje pro tvorbu šablon M/Workbench.

Základní scénář práce:

Firma „TONIC s.r.o.“ potřebuje pro svou zákaznickou korespondenci vytvořit šablonu pro
standardní dopis, jehož rámec se řídí Corporate Design (CD). Jako administrator máte za úkol
vytvořit rámec dokumentu (rozvržení a data):

  Spustit M/Workbench
  Nastavit styly
  Nastavit rozvržení
  Vytvořit šablony dokumentů
  Připojit datové modely
  Sestavit průvodce a datové oblasti pro interaktivní dokumenty
  Vytvořit metadata a vyhledávací strom šablon pro interaktivní výběr dokumentu
  Správa verzí a synchronizace

Cílový dokument pro firmu TONIC s.r.o. najdete ve školících podkladech a na následující stránce.

Detaily k nastevení budou popsány v jednotlivých úkolech.

1.  Otevřete dokument „UvitaciDopis.pdf“ ze složky „skoleni“ a prohlédněte si jej.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 4 z 84

Zde vidíte náhled dopisu, jehož šablonu společně vytvoříme:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 5 z 84

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 6 z 84

Eclipse

M/Workbench je založen na vývojové platformě Eclipse. Pokud využíváte prostředí v češtině,

může se stát, že občas narazíte v nabídkách menu na nepřeložené položky v anglickém jazyce. To

bohužel nemůžeme ovlivnit, je to dáno právě prostředím Eclipse, kde překlad chybí.

2.  Spusťte Workbench pomocí “run_workbench.cmd” ve složce “clients”

Po prvním spuštění se založí nový workspace - pracovní prostor. Workspace je lokální a určen

pouze vám. Ke zveřejnění vaší práce slouží:

-  přenos/commit do systemu správy verzí (SVN nebo Git)
-

synchronizace na M/TEXT-Server („aktivace“)

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 7 z 84

Po spuštění se zobrazí stránka Vítejte v M/Workbench:

3.  Zde zvolte možnost „Připojit se k systému správy verzí“.

Otevře se okno s dostupnými složkami.

4.  Rozbalte hlavní složku a označte v ní projekty “Configuration” a “Fonts”:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 8 z 84

5.  Zvolte „Dokončit“.

Nyní je váš pracovní prostor přidružený k systému správy verzí Subversion a zdroje, které

potřebujete pro toto školení, jsou staženy (check out). Jsou to například písma a některé

konfigurační soubory. Později během školení bude vše vysvětleno.

6.  Zavřete okno Vítejte.

Nyní jsme v jedné z perspektiv M/Workbench. Protože pracujeme s M/TEXT TONIC, otevřeme si

nejprve pro naši práci potřebnou perspektivu: Nejrychleji to je přes rychlý přístup vpravo nahoře

v panelu nástrojů

7.  V dialogu „Otevřít perspektivu“ vyberte M/TEXT TONIC:

Zobrazí se pohledy perspektivy TONIC. V levé části, v průzkumníku projektů se zobrazí vytvořené

zdroje. Ve střední části okna se otevírají editory a návrhy ke každému odpovídajícímu zdroji,

například návrh šablon. V pravé části okna se zobrazují vlastnosti, které se přizpůsobují

aktuálnímu kontextu.

Existují dvě M/TEXT-Perspektivy: Classic und TONIC. Tyto perspektivy se rozlišují ikonou:

M/TEXT-Classic:

M/TEXT TONIC:

Zavřete perspektivu M/TEXT-Classic, při tomto školení budeme používat pouze perspektivu

M/TEXT TONIC.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 9 z 84

Založení projektu

8.  Založte nový projekt z nabídky menu Soubor/Nový projekt a v průvodci vyberte „M/TEXT-

Projekt“

9.  Zvolte „Další“ a v následujícím okně zadejte název projektu „ZakaznickyServis“:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 10 z 84

  Použít výchozí umístění: Projekt bude uložen v systému souborů v uvedené složce. Pokud
potřebujete složku změnit, může být zaškrtávací políčko deaktivováno a zvolena jiná
cesta.

  Workingset: Workingset je filtr projektů v průzkumníku projektů. Pro různé pracovní

oblasti můžeme vytvářet pracovní sety, například v pracovním setu pro spolupracovníky
textové redakce v oblasti automobilů jsou viditelné pouze relevantní projekty pro
automobily.

10.  Zvolte „další“.

Odkazy projektu jsou rozšířením možnosti hledání zdrojů v jiných projektech. To může být
užitečné, když vytváříme projekty pro odborné oblasti (jako např. automobily) s odkazem na náš
projekt „ZakaznickyServis“, aby tímto způsobem rámec, který jsme si zadali jako úkol, byl
k dispozici pro celou firmu. Pro náš příklad tu ještě nic hotového není, takže nic nevybereme.

11.  Zvolte „další“.

Zde je třeba vložit smysluplný komentář.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 11 z 84

Existují tři typy projektů:

  Aplikace: vhodný pro všechny zdroje včetně šablon dokumentů (startovní bod pro

hledání zdrojů šablony dokumentu = base)

  Knihovna: vhodná pro všechny zdroje kromě šablon dokumentů
  Fragment: vždy závislý na hlavním projektu. Zde nacházející se zdroje jsou při hledání
upřednostňovány před stejnojmennými zdroji v hlavním projektu, pokud jsou šablony
dokumentu správně vytvořeny. Tak mohou být použity například zdroje specifické pro
klienta (loga …).

12.  Zvolte „Dokončit“.

Vytvoření stylů

Kolekce stylů je pro každý projekt jen jedna. Ukládá se přímo do projektu, ne do žádné podsložky!

Styly, které jsou v kolekci definovány, jsou platné ve všech šablonách, popřípadě modulech
projektu.

Prvky, které tvoří dokumenty, získávají své vlastnosti (např. písmo, odsazení, ohraničení,
nastavení odstavce atd.) výhradně z přiřazených stylů.

13.  Vytvořte novou kolekci stylů pomocí kontextového menu na projektu “ZakaznickyServis” -

Nový/Další/TONIC-kolekce stylů.

14.  Pokud zadáte v horní řádce jako filtr „TONIC“, zobrazí se průvodci pouze pro TONIC:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 12 z 84

15.  V následujícím okně zaškrtněte „Zahrnout výchozí styly do TONIC kolekce stylů“.

Po potvrzení tlačítka „Dokončit“ se vytvoří zdroj jménem „Default.styleCollection“ a otevře se
v okně:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 13 z 84

Zde vytvořené styly pro tabulky a odstavce mohou být použity při vytváření šablon. Později je
ještě podrobněji probereme.

16.  Zavřete okno editoru „Default.styleCollection“.

Nyní budeme vytvářet další nové zdroje. Pro přehlednost vytvoříme složky, do kterých je budeme
ukládat:

17.  Zvolte v projektu ZakaznickyServis přes kontextové menu Soubor/Nový/Složka a vytvořte

složku s názvem „Layouty“:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 14 z 84

18.  Stejným způsobem vytvořte další složky:

-  Moduly
-  Grafika
-
-  Data

Šablony

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 15 z 84

Vytvoření rozvržení stránky (Layout)

Layout slouží k rozvržení stránky dokumentu, většinou podle pravidel Corporate Design. Jedná se
například o umístění prvků jako je:

firemní logo


  údaje o firmě
  předmět
  oslovení

text
  obchodně právní údaje
  uspořádání následující strany

V prvním kroku se definuje rozvržení a regiony. Regiony jsou ohraničené oblasti, které jsou
rozmístěny na stránce. Jsou připraveny pro záznam obsahu. Region pro text, například pro obsah
dopisu, musí umožňovat rozdělení na více stránek – podle délky textu. Veškerý obsah musí být
zásadně uvnitř regionu. Mimo definovaný region nelze umístit žádný výstup.

Velikost regionu se řídí velikostí zamýšleného obsahu. Při měření velikosti rozvržení je důležité
znát předem obsah, například u loga znát výšku a šířku. Pokud vložíte do regionu příliš velký
obsah, zobrazí se chybová hláška.

Existují následující rozvržení podle typu stránky:

standardní strana

  první strana

  přední strana


zadní strana

Ty jsou pak společně zahrnuty do Layout-Package – rozvržení skupiny stránek. Takto může být
odstavec dokumentu nastaven i přes hranice stránky s rozvržením určeným pro aktuální stránku.

Začneme s rozvržením pro první stranu.

19.  Vytvořte ve složce „Layouty“ rozvržení stránky s názvem „DopisPrvniStrana“ pomocí

kontextového menu Nový/TONIC layout

Otevře se okno pro návrh layoutu.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 16 z 84

20.  Vytvořte pomocí kontextového menu v návrhu „Nový region“.

Každý region má název a různé velikostní parametry. Poloha a velikost se nastavuje myší nebo
v okně vlastnosti. Zde se take zadává název.

21.  První region v okně vlastnosti pojmenujte „Logo“. Všechny rozměry se vkládají s čárkou

jako desetinným znakem. Zvolte následující rozměry:

Desetinná čárka se mimochodem v kódu ukládá jako desetinná tečka.

Při návrhu rozvržení se osvědčilo využívat vodící čáry – průvodce:

22.  Kliknitím na pravítko přes kontextové menu vytvořte u hodnoty 2cm průvodce - vodící

čáru. Opakujte postup u 19cm.

Můžete přidávat další čáry dle libosti a pomocí myši připnout regiony na tyto vodící čáry.

23. Takto by mělo rozvržení vypadat:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 17 z 84

,

3
2
c
m

,

6
2
5
c
m

,

8
6
4
c
m

,

2
7
c
m

2,0cm

8,5cm

m
c
7
6
1

,

m
c
6
6
0

,

m
c
5
5
0

,

,

1
1
1
5
c
m
  1
2
4
1
c
m

,

m
c
5
2

,

m
c
1
4
3

,

,

2
0
6
c
m

,

5
2
3
c
m

3,5cm

2,0cm

6,29m

,

1
3
2
c
m

,

2
2
1
c
m

24.  Ve složce „Layouty“ přes kontextové menu vytvořte nový TONIC-Layout s názvem

„DopisVychozi“:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 18 z 84

Pro druhou stranu, která jako standardní strana má zahrnout všechny další stránky, bude
následující rozvržení:

2,0cm

2,0cm

,

2
6
2
c
m

6,07cm

2,0cm

,

1
9
6
c
m

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 19 z 84

Jednotlivá rozvržení stránek se spojí do rozvržení skupiny stránek a pak se na ně lze odkazovat
v šablonách dokumentů.

25.  Přes kontextové menu vytvořte ve složce nové “Rozvržení skupiny stránek” a pojmenujte

je „Dopis“:

V editoru se otevře návrh pro rozvržení skupiny stránek a již obsahuje předpřipravený region
„Body“.

26.  Smažte předpřipravený region „Body“.

Rozvržení skupiny stránek nyní přiřadíme naše standardní rozvržení:

27.  Najeďte myší v okně vlastností na nadřazený layout a otevřete okno pro výběr souboru

(úplně vpravo na řádce „nadřazený layout“):

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 20 z 84

28.  V okně pro výběr souboru vyberte DopisVychozi.pageLayout:

Existující regiony se zobrazí vlevo v okně struktur:

Na dolní liště návrhu se nachází tlačítko „Přidat“, pomocí kterého můžete přidávat další typy
stránek:

29.  Stiskněte tlačitko „Přidat“ a v menu zvolte „První strana“. Smažte opět předpřipravený

region „Body“. V okně “Vlastnosti” nastavte jako nadřazený layout náš

„DopisPrvniStrana.pageLayout“.

Rozvržení skupiny stránek „Dopis“ je nyní připravené k použití v šabloně dokumentu. Než se
přiřadí, uloží se jako styl pro odstavce do Default.styleCollection:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 21 z 84

30.  Otevřete Default.styleCollection

31.  Pomocí tlačítka

 vpravo na horní liště okna „Default.styleCollection“ přidejte nový

styl pro sekci -“SectionStyle”

32.  Najeďte myší na záhlaví nového stylu ”SectionStyle”, zobrazí se ikona pomocí které

můžete přidávat vlastnosti stylu.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 22 z 84

33.  Přidejte vlastnost “Název” a zadejte hodnotu „Dopis“.

34.  Dále přidejte vlastnost “Rozvržení stránky”, klikněte na šipku před názvem “Rozvržení

stránky”, rozbalí se možnost “Nadřazené rozvržení”, kde můžete přidat své rozvžení pro

skupinu stránek “Dopis.pageLayouts”. Jinak by bylo nutné přidávat pomocí ikony “+”

layout pro jednotlivé typy stránek.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 23 z 84

Datový model, mapování dat a zdroje dat

Data mohou být obecně smluvní údaje, osobní údaje a řídící data. Data budou dodána z aplikace
zákazníka.

V textu šablony dokumentu jsou data variabilní pole. Jsou rozpoznána a označena při analýze
textu. Před vytvořením šablony dokumentu musí být připraven datový model. Poté mohou být
data použita v textu.

Zdroje dat ze specializovaných aplikací musí být strukturovaná. Před vytvořením šablon
dokumentů potřebujete vzorová data ve formátu XML. Data z aplikace zákazníka a datový model
se propojí pomocí mapování dat.

Datový model „Zákazník“

Takto vypadá region „Adresát“, pro který budeme vytvářet datový model:

35.  Ve složce Data vytvořte datový model s názvem “Zakaznik”

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 24 z 84

36.  Založte následující uzly pro datový model Zákazník:

V datovém modelu je vytvořeno více uzlů, než je skutečně použito v regionu Adresát. To je zcela
běžné, lze-li očekávat, že budou na jiném místě dopisu využity zase jiné údaje zákazníka.

37.  Uzel „Oslovení“ může mít pouze hodnoty „Pan“, „Paní“ a “Slečna”. V okně “Pdrobnosti” se

přepněte na záložku „Validace“ a zadejte tyto hodnoty do seznamu:

38.  Nakopírujte do složky Data soubor Zakaznik.xml, který mate k dispozici v podkladech ke

školení.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 25 z 84

39.  Vytvořte mapování dat s názvem „Zakaznik“

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 26 z 84

40.  Jako zdroj dat nastavte dokument Zákaznik.xml a u položky datový model vyberte

Zakaznik.datamodel

41.  Přetáhněte se stisknutým levým tlačítkem myši uzel s názvem „Zákazník“ z XML v levé

části obrazovky na uzel „Zákazník“ vpravo.

42.  Zkontrolujte výsledek mapování na záložce „Výsledek mapování“ v dolní části okna.

V dopisu jsou další data, které je třeba nadefinovat v datovém modelu:

  Předmět
  Datum
  Oslovení

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 27 z 84

Datový model nazveme „Dopis.datamodel“.

Protože dopis bude obsahovat i data zákazníků, odkážeme se zde i na datový model „Zákazník“.

43.  Vytvořte ve složce „Data“ nový datový model s názvem „Dopis“

44.  Vytvořte první uzel „Dokument“ a poté zadejte podřízené uzly podle obrázku.

45.  Vložte referenci na uzel "Dopis". Vyberte datový model Zakaznik.datamodel.

Uzly "Datum" a "Oslovení" se vypočítávají v závislosti na aktuální situaci:

  Datum: aktuální datum ve tvaru DD.MM.RRRR, tj. ve středně dlouhém formátu.
  Oslovení: Pokud není uvedeno příjmení, pak "Vážený zákazníku", jinak v závislosti na

zákazníkovi. Pozdrav "Vážená ..." nebo "Vážený ...".

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 28 z 84

46.  Pro zadání data použijte funkci new Date() v jazyce Javascript.

47.  Na záložce Formát vyberte středně dlouhý styl:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 29 z 84

48.  Pro další počítaný uzel “Oslovení” použijte následující Javascript. Můžete ho zkopírovat

a vložit ze souboru osloveni_script.txt, ve stažených školících materiálech.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 30 z 84

49.  Ve složce “Data” vytvořte mapování “Dopis.mapping” a jako zdroj dat použijte

"Zakaznik.xml" a "Dopis.datamodel" jako datový model.

50.  Výsledek mapování by měl vypadat takto:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 31 z 84

Vytvoření šablony dokumentu

Šablony dokumentu jsou stavební plány pro vytvoření dokumentu. V nich se určuje, jak má
dokument za běhu vypadat. Šablony určují např.:

rozvržení


  data
  průvodce
  workflow
  předání na výstupní kanály

Šablony dokumentu jsou dynamické. V závislosti na datech se mohou ze stejné šablony vytvořit
různé dokumenty. Pro to existují dvě logické konstrukce:

  podmínka viditelnosti (VisibleIf)


smyčka (ForEach)

Šablony dokumentů mohou obsahovat metadata, která jsou univerzálně použitelná.

51.  Ve složce „Šablony“ přes kontextové menu vytvořte novou TONIC šablonu dokumentu

a pojmenujte ji „UvitaciDopis“.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 32 z 84

Otevře se návrh šablony. Ten se skládá z různých částí oken, které jsou podle potřeby a aktuální
činnosti zobrazeny nebo skryty.

Strom struktury: Zde se zobrazuje struktura šablony dokumentu a slouží k navigaci uvnitř

dokumentu. K zobrazení a skrytí slouží ikona

Uživatelská interakce: Zde se definují prvky, které později uživateli slouží k orientaci a vkládání dat:

Průvodce a datová oblast. K zobrazení a skrytí slouží ikona

Obsah: Zde se utváří dokument. Zde je možné vkládat a formátovat obrázky, data a texty.

Záložky „Vlastnosti“, „Data“ a „Chyby“:







„vlastnosti“ zobrazují vlastnosti aktualního prvku. V případě textu to jsou formátovací
styly. Okno vlastností obsahuje pokročilé vlastnosti jako samostatné okno, jehož prvky
jsou rovněž závislé na kontextu.
„data“ zobrazují data přiřazená šabloně. Data mohou být vkládána jako parametr
a následně jsou v dokumentu k dispozici.
„chyby“: Zde se zobrazují chyby, varování a informace.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 33 z 84

V předchozích kapitolách jste vytvořili rozvržení skupiny stránek a jako styl sekce (SectionStyle) ho
vložili do kolekce stylů. V šabloně dokumentu tento styl včetně vlastností využijeme:

52.  Nastavte kurzor ve stromu struktury na „Sekci“. V okně vlastností se nachází záložka

„Pokročilé“. Zvolte v dolní oblasti „definované styly“:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 34 z 84

53.  U položky „Nadřazený styl“ vyberte náš styl „Dopis“.

Ve stromu struktury se nyní zobrazuje sktruktura. Pro každý z regionů se zobrazí kontejner. Pouze
přes kontejner a jeho napojení na region se může vyplňovat obsah v regionech.

Statické kontejnery mohou být v šabloně používány opakovaně a obsahují pak vždy stejný obsah.
Tak můžeme vypsat statický kontejner „logo“ v rozvržení na první straně a všech následujících
stran (standardní strana).

Kontejnery (nestatické) se vypisují na stránce, na které se přiřazený region objeví poprvé. Pokud se
obsah kontejneru nevejde do regionu na aktuální stránce, přejde na další stranu a výpis
kontejneru pokračuje na další stránce v adekvátním regionu.

Začněme s logem. Logo naší vzorové firmy TONIC s.r.o. musí být nejprve naimportováno do
workspace.

54.  Otevřete složku s podklady ke školení, kde se nachází grafika Logo.jpg. Zkopírujte ji do

složky “Grafiky”. Můžete to udělat pomocí drag&drop nebo přes import.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 35 z 84

55.  Nyní klikněte v okně “Obsah” do regionu “Logo” a otevřete kontextové menu pro vložení

grafiky:

56.  V následujícím dialogu vyberte „Logo.jpg“.

Jako další kontejner vytvoříme informace o odesílateli.

57.  Ve stromu struktury klikněte na „Adresa“. Zde zadejte následující text (všechny texty máte

stažené v dokuemtu texty.txt a můžete je zkopírovat):

TONIC s.r.o. – Republikánská 45, 312 00 Plzeň

Text má být naformátován písmem „SANS“, velikost 9,0. K tomu využijeme okno vlastností:

Abychom mohli vyplnit region "Adresát", musíme do šablony dokumentu přidat data. Bez ohledu
na to, zda adresáta zadává koncový uživatel, nebo zda data pocházejí ze specializované aplikace,
data musí být modelována a jsou zadávána jako parametr. Již jsme vytvořili Dopis.datamodel a
zde jej využijeme:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 36 z 84

58.  Ve stromu struktury zvolte nejvyšší položku „Dokument“. V pravém okně vlastností se

přepněte na záložku „Data“.

59.  Pomocí dolní ikony „+“ vložte parametr

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 37 z 84

60.  Vyplňte okno následujícím způsobem:

Po stisknutí OK jsou v datovém okně vidět vybrané datové modely. Pro naše účely, pro adresáta,
potřebujeme některá data z uzlu „Zakaznik“:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 38 z 84

Nyní ještě přidáme testovací data.

61.  Najeďte myší na záložce Data na „Dopis“ a přidejte testovací případ. K tomu slouží ikona

„+“ v horní řádce:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 39 z 84

62.  V následujícím dialogu vložte Zakaznik.xml:

Položky jsou nyní vyplněny daty ze souboru Zakaznik.xml:

63.  V editoru klikněte do regionu “Prijemce” a vložte tří prázdné odstavce.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 40 z 84

64.  Otevřete v regionu Adresát kontextové menu a zvolte Vložit/Data. Vyberte položky Titul,

Jméno a Příjmení (Ctrl + kliknutí myši) a potvrďte klávesou Enter (písmo SANS 11)

65.  Na další řádce zvolte jako vkládaná data Ulici a v následující řádce PSČ a Město (písmo

SANS 11)

Podle toho, jaký režim návrhu je aktivní, uvidíte obsah dat

nebo uvidíte názvy uzlů datového modelu.

K přepínámí mezi oběma pohledy najdete v panelu nástrojů ikonu „režim návrhu“

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 41 z 84

66.  Vyplňte zbylé kontejnery v regionech hodnotami:

Info se skládá z pevného textu, písmo SANS, velikost 12 a 9. Texty najdete v souboru Texty.txt:

Předmět bude vyplněn uzlem datového modelu (písmo SANS 11)

-
-

$Dopis.Dokument.Předmět1

$Dopis.Dokument.Předmět2

-  Datum je uzel datového modelu $Dopis.Dokument.Datum (písmo SANS 11)

Oslovení se skládá z uzlu datového modelu $Dopis.Dokument.Oslovení (písmo SANS 11)

Prozatím zůstává region „Body“ prázdný. V interaktivním dopise bude vyplněn textem koncovým
uživatelem.

67.  Zkopírujte následující pevný text do kontejneru „Zápatí“ (centrováno, písmo SANS 7).

Najdete ho v podkladech ke školení, v dokumentu „Texty.txt“.

Společnost je vedená u rejstříkového soudu v Plzni, oddíl C, vložka 1312
IČ: 40526348, DIČ: CZ40526348
Jednatel: Jindřich Böhm

Nyní chybí už jen sestavení dalších stránek dopisu. K tomu se musíme přepnout z “První strany”
na “Výchozí stranu”. To můžeme pouze ve správném režimu návrhu. Ten je otevřený, pokud
v horní řádce editoru vidíte údaj o stránce:

Jinak musíte přepnout režim návrhu přes ikonu:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 42 z 84

68.  Přepněte editor z „první strana” na „standardní strana“:

Nyní vidíte region Hlavička. Pomocí kontextového menu do něj vložíme číslo strany a celkový
počet stran. Tyto budou během tvorby dokumentu vyplněny správnými hodnotami.

69.  Napište text „Strana“, písmo SANS 11 a vložte za něj “Číslo stránky”.

70.  Zadejte text „z“ a “Počet stránek”.

Kontejner (nestatický) „Body“ nebude vyplněný. Ten obsahuje automatické pokračování textu
z kontejneru „Body“ z předchozí strany.

71.  Přepněte se opět na „První stranu“.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 43 z 84

Uživatelská interakce

Během vytváření dokumentu mohou být použita data z datového zdroje nebo ručně zadána
uživatelem. Pro naši současnou šablonu budeme data konfigurovat prostřednictvím
uživatelského vstupu.

Oblast pro vkládání dat obsahuje různá datová pole, která budou během zpracování dokumentu
ručně vyplněna. Pro lepší přehled lze datová pole shlukovat do skupin polí.

Jednomu datovému poli je vždy přiřazen jeden uzel datového modelu, který obsahuje hodnotu
pole, popř. přebírá změněnou hodnotu.

V našem úkolu budeme potřebovat dvě skupiny polí:

  adresát
  předmět

V návrhu šablony může být oblast pro vkládání pro uživatelskou interakci zobrazena nebo skryta

pomocí ikony:

72.  Zobrazte návrh pro uživatelskou interakci.

73.  Ve stromu struktury přes kontextové menu u „Dokument“ vložte uživatelskou interakci:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 44 z 84

74.  Na záložce „Data“ v nově přidaném prvku „Vítejte“ otevřete kontextové menu a zvolte

„Vložit skupinu polí“:

75.  Na záložce Vlastnosti nové skupina polí zadejte označení „Adresát“.

76.  Označte skupinu polí Adresát v okně Uživatelské interakce – Data a otevřete kontextové

menu. Zvolte „vložit pole“.

V následujícím poli se zobrazí existující uzly datového modelu.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 45 z 84

77.  Zvolte uzly pomocí vícenásobného výběru (Ctrl +kliknutí myší)

V datové oblasti se nyní nacházejí pro všechny vybrané uzly vstupní pole.

78.  Vytvořte pro „Předmět“ další skupinu polí s názvem „Předmět“ a vložte jako pole oba uzly

$Dopis.Dokument.Predmet1 a 2.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 46 z 84

Průvodce uživatelskou interakcí

Průvodce slouží koncovému uživateli a obsahuje seznam pracovních kroků, které musí být
provedeny při vytváření dokumentu. Existují dva druhy:

  Propojení obsahu vede do textové oblasti nebo do datové oblasti
  Propojení akce vede k dalšímu pracovnímu kroku

V první části naší šablony se omezíme na propojení obsahu. Základní myšlenka je taková, že
uživatel má text zpracovávat v následujícím pořadí:

  Vložit data adresáta
  Vložit předmět
  Vložit volný text

79.  Otevřete kontextové menu v oblasti Průvodce a zvolte možnost „Vložit odkaz na obsah“.

80.  Odkaz na obsah v okně Vlastnosti pojmenujte „Adresát“. Nastavte zde uzel

$Dopis.Zakaznik.Osloveni.

Pokud uživatel v editoru zvolí položku průvodce „Adresát“, kurzor se nastaví na první vstupní pole
(červený rámeček).

81.  Vložte stejným způsobem druhý Odkaz na obsah pro „Předmět“ a uzel

$Dopis.Dokument.Předmět1.

Třetí položka v průvodci se liší od předchozích dvou, protože se nazadává do datové oblasti, ale
do textu. Text se nachází v (nestatickém) kontejneru. Tento kontejner bude mít libovolné ID.

82.  Ve stromu struktury najeďte myší na kontejner v region Body a do jeho vlastností vložte

ID „VolnyText“.

83.  V kontextovém menu v průvodci zvolte Vložit odkaz na obsah.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 47 z 84

84. V okně vlastností zadejte:

Práva

Dále je třeba nastavit práva pro koncového uživatele tak, aby mohl provádět změny v dokumentu.

Pro uživatele existují role, které se nastavují v perspektivě M/User. K autentifikaci a autorizaci
existuje speciální školení. Zde nám postačí, když nastavíme práva pro celou šablonu pro kohokoli.
Později se naučíme, jak můžeme práva omezit.

  EDIT:  editace kdekoliv v dokumentu po klinutí


INPUT: editace datových polí, která jsou přidána do oblasti pro zadávání dat „Data“

85.  Najeďte ve stromu struktury myší na “Dokument” a v okně Vlastnosti klikněte u položky

“Oprávnění k úpravě” na ikonu s tečkami na konci řádku EDIT.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 48 z 84

86.  V okně pak klinutím do pole “Edit” u role “KAŽDÝ” povolíte úpravy v dokumentu.

Standardně je povoleno pouze “INPUT”.

Zobrazení šablony ve vyhledávacím stromu šablon

Pro zobrazení šablony dokumentu v seznamu šablon mohou být přidány vlastnosti:

  popis: zobrazuje se ve sktruktuře šablon ve sloupci „popis“
  název: klikatelné jméno šablony dokumentu

87.  Najeďte ve stromu struktury myší na “Dokument” a v okně Vlastnosti zadejte tyto

hodnoty:

Metadata projektu

Aby se zobrazila šablona dokumentu uživateli v prohlížeči v seznamu šablon, musí se vytvořit dva
zdroje

vyhledávací strom šablon


  metadata projektu

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 49 z 84

Vyhledávací strom šablon slouží k tomu, aby šablony byly zobrazeny ve struktuře složek.
Metadata projektu jsou potřebná pro zobrazení šablon dokumentu v seznamu. K obojímu se
podrobněji dostaneme v kapitole „Konfigurace editoru“.

88.  Otevřete v průzkumníku projektů kontextové menu projektu project ZakaznickyServis

a zvolte Nový/další... V následujícím průvodci zvolte vyhledávací strom šablon:

89.  Stejným způsobem vytvořte metadata projektu.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 50 z 84

Synchronizace projektu

Nyní můžeme šablonu dokumentu použít v editoru. Proces synchronizace je dvojstupňový:

  Zdroje přenést do systému správy verzí
  Zdroje synchronizovat s M/TEXT-Serverem

Ve školicím prostředí použijeme jako systém správy verzí Subversion (SVN).

90.  Otevřete kontextové menu projektu ZakaznickyServis a zvolte Team/Sdílet project

91.  V následujícím dialogu zvolte SVN a nastavte následujícím způsobem:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 51 z 84

92.  Zvolte „Další“ a v dalším dialogu „Dokončit“:

93.  Pokud se zobrazí následující okno, můžete zaškrtávací políčko aktivovat a odpovědět

„Ne“:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 52 z 84

94.  Otevřete kontextové menu projektu ZakaznickyServis a zvolte Team/Commit

95.  V následujícím okně zadejte komentář, např.:

96.  Potvrďte OK

Pod tímto komentářem můžete později zaznamenat důvod změny nebo úpravy šablony.
Komentář by měl být formulován pečlivě, protože s přenosem do SVN je zveřejnění zdrojů
společné pro všechny vývojáře šablon.

97.  Přepněte se do perspektivy “M/TEXT Servery” přes rychlý přístup v panelu nástrojů

M/Workbenche:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 53 z 84

98.  V následujícím okně zvolte perspektivu M/TEXT Server

Serverová perspektiva slouží k dohledu nad serverem. Nejdříve je nutné se přihlásit na server,
bez autorizace nemůže být perspektiva používána.

99.  V dolní části okna vyberte „server“ dvojklikem na název serveru, zobrazí se přihlašovací

dialog:

100.

Přihlaště se jako uživatel “mtext” s heslem “mtext”.

101.

S nastavením serverové perspektivy se budeme zabývat později. Pro začátek

vidíme, že složka „projekty“ je prázdná a na serveru zatím nemáme žádné zdroje.

Abychom to změnili, spustíme synchronizaci úložiště.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 54 z 84

102.

V kontextovém menu serveru (vlevo dole) zvolte položku “Synchronizovat

úložiště”.

103.

Doplňte dialog následovně:

Při synchronizaci úložiště můžeme zvolit různé možnosti.

Zobrazit výsledky: Po úspěšné synchronizaci se zobrazí všechny změněné zdroje


  Pouze testovací běh: Zdroje nebudou synchronizovány, v okně výsledku se zobrazí zdroje

příslušné k synchronizaci

  Vytvořit kompletní balíčky: Bez této možnosti budou změny porovnány s dosavadními

baličky, takže bude vytvořen balíček projektu se všemi aktuálními zdroji

o  Smazat staré verze balíčku na serveru a na klientech: Kdo vytváří kompletní balíčky,

může odstranit staré verze balíčků.



Smazat nepoužívané projekty: Smazané projekty v systému správy verzí budou smazány
také v databázi M/TEXT.

104.

Proveďte synchronizaci úložiště s nahoře zobrazenými nastaveními.

Když je synchronizace hotová, zobrazí se okno výsledků, kde můžete zkontrolovat, zda byly
přeneseny všechny potřebné zdroje:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 55 z 84

105.

Tím je synchronizace dokončena a v databázi M/TEXT jsou uloženy projekty:

Testování výsledku v prohlížeči

Pro otestování výsledku potřebujeme spustit TONIC Editor. Jde o HTML-Editor a spouští se přes

prohlížeč (Microsoft Edge, Mozilla Firefox, Google Chrome). URL jste obdrželi před začátkem

školení.

106.

Spusťte editor v prohlížeči, zobrazí se přihlašovací dialog.

S přihlášením jsou spojena práva a role.

107.

Přihlaště se jako uživatel “mtext” s heslem “mtext”.

Zobrazí se seznam šablon dokumentů, ve kterém se momentálně nachází pouze jedna šablona

„Uvítací dopis“. Zvolte šablonu a otestujte pečlivě její funkčnost . Používejte průvodce a datové

oblasti, editujte a formátujte text.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 56 z 84

Šablona Vyúčtování

Náš výchozí scénář:

Firma TONIC s.r.o.“ vytváří pro své telekomunikační zákazníky faktury. Jejich rámec (rozvržení atd.)

se řídí Corporate Design (CD). Odborný obsah je poněkud komplexnější, protože každý zákazník

může mít více telefoních přípojek a ke každé přípojce četná spojení.

  Outsourcing částí šablon do modulů
  Outsourcing interaktivních součástí (průvodce a datová oblast) do modelů
  Editování kódu
  Používání existujících modulů v šablonách dokumentu
  Předávání dat z šablon do modulů
  Propojení více datových modelů do jedné šablony
  Předávání parametrů do modulů
  Podmínky (VisibleIf)

Jednoduché tabulky
  Tabulky s opakujícími se strukturami
  Vnořené tabulky
  Box modul

Cílový dokument se vzorovým vyúčtováním najdete ve školících podkladech a na následující

straně.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 57 z 84

108.

Otevřete dokument se vzorovým vyúčtováním a prohlédněte si ho

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 58 z 84

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 59 z 84

Opakované využití zdrojů

Abychom mohli rozvržení dokumentu z šablony „UvitaciDopis“ využívat v jiných šablonách,
exportujeme regiony do modulů.

109.

Označte ve stromu struktury šablony “UvitaciDopis” následující čtyři kontejnery:

110.

Přes kontextové menu zvolte „Extrahovat modul“ a zadejte v následujícím okně

název “Hlavicka”:

Ve třetí řádce dialogu necháte klíčové slovo „Sekce“: tento modul byl extrahovám z výše
uvedených kontejnerů a tyto byly ve stromě struktury nastaveny pro „sekci“. Podle toho může být
tento modul používán pouze v sekcích. M/TEXT TONIC se postará o to, aby při vkládání modulů
do šablony mohly být zvoleny pouze moduly, které jsou vhodné pro aktuální kontext.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 60 z 84

111.  Přeneste zbylých pět statických kontejnerů rovněž do modulu do složky “Moduly” pod

názvem “Zahlaví”.

V šabloně „Uvítací dopis“ jsou vytvořeny uživatelské interakce pro interaktivní práci koncového
uživatele. Tyto by neměly být již uloženy v šabloně, ale v modulu „Zahlavi“. Je třeba interakce
vyjmout a vložit vložit sem, protože tato funkce už není v návrháři uložená, musíme se přepnout
do zdrojového kódu.

112.

Dole v okně šablony se nachází záložky, vyberte záložku zdrojový kód:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 61 z 84

113.

Označte celou oblast <UIContribution> a vyjměte ji (Ctrl. + x)

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 62 z 84

114.

115.

116.

Otevřete Moduly/Zahlavi.model a přepněte se do pohledu zdrojového kódu.

Vložte vyjmutou oblast pod </DataDefinition>.

Přepněte obět do šablony UvitaciDopis a tam do záložky „Návrh“. Ve stromu

struktury se nyní zobrazí do modulu přesunutá uživatelská interakce:

Nyní je rámec dokumentů kompletně přesunut do modulů a může být použit v ostatních
šablonách.

117.

Naimportujte datové modely, mapování dat a datové zdroje ze složky materiálů

ke školení. V průzkumníku projektů označte složku “Data” v projektu Zákaznický servis

a z kontextového menu vyberte “Importovat”.

Poté vyberte umístění složky s poklady ke školení a naimportujte:

  Datový model - Vyuctovani.datamodel

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 63 z 84

  Související mapování - Vyuctovani.mapping
  Data – Vyuctovani.xml a Vyuctovani_1

118.

Vytvořte ve složce „Šablony“ TONIC Šablonu dokumentu s názvem „Vyuctovani“.

119.  Ve stromu struktury označte nejvyšší úroveň “Dokument” a na záložce “Data” v pravé

části obrazovky přidejte parametr „Dopis“:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 64 z 84

120.

Vložte další parametr s názvem „Vyuctovani“:

Pozor na název Zdroje dat: je třeba mít pouze jeden datový zdroj, proto odkazuje tento parametr
na zdroj dat „Dopis“.

121.

V okně Data zvolte u modelového případu „Výchozí“ funkci „Upravit modelový

případ“

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 65 z 84

122.

Zvolte v datových zdrojích „Dopis“ Vyuctovani.xml:

123.

Vložte druhý modelový případ, pojmenujte ho „Vyúčtování 1“ a zvolte pro něj

Vyuctovani_1.xml.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 66 z 84

124.

Ve stromu struktury se přepněte na „Sekci“. V okně “Vlastnosti” na záložce

Pokročilé nastavte v části “Definované styly” u položky “Nadřazený styl” výchozí styl sekce

„Dopis“.

125.

V kontextovém menu Sekce zvolte funkci vložit/modul a zvolte postupně oba

moduly Hlavicka a Zahlavi.

126.

Posuňte oba moduly pomocí šipek „nahoru“

, aby byly nad kontejnerem.

I přes uspořádání modelových případů není dokument v pohledu návrh
souvisí s tím, že data nejsou nyní vypisována šablonou, ale modulem “Zahlavi”. Modulu musí být
data předána jako parametr.

 vyplněn daty. To

Parametr pro modul

Aktuálně je v šabloně region „Předmět“ nastaven tak, že bude bude vyplněn uživatelem. V běžné
praxi je ovšem jiný případ mnohem běžnější: Předmět má být vyplněn přednastavenou hodnotou
z šablony, pouze pokud uživatel zadá předmět ručně, nahradí přednastavenou hodnotu
z šablony. Potřebujeme tedy následující funkce:

  Modul „Zahlavi“, který vyplní předmět, přijímá z šablony dva parametry (řádka předmětu

1 a 2)

  V modulu je kontrola, která zjišťuje, že předmět ze šablony je přebrán ze šablony nebo

jako doposud z datové oblasti.

127.

Najeďte myší ve stromu struktury šablon na modul “Zahlavi”.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 67 z 84

128.

V okně “Data” zvolte funkci „Přidat parametr“. Parametr nazvěte Predmet_1

129.

Opakujte akci a vytvořte parametr Predmet_2.

Oba parametry budou v šabloně vyúčtování vyplněny předmětem určeným pro vyúčtování. Jiné
šablony mohou použít stejný modul s jiným předmětem.

130.

Zadejte parametru “Predmet_1” hodnotu ‘Vyúčtování za telefon‘. Dejte pozor na

apostrofy. Parametru ” Predmet_2” zadejte ‚‘Váš osobní rozpis‘.

Zadání znělo, že tyto dvě hodnoty by měly být převzaty do předmětu, pokud uživatel nezadá
v datové oblasti do vstupního pole $Dopis.Dokument.Předmět_1 nebo 2 nějakou hodnotu.
Podmínku zadáte následujícím způsobem:

131.

Najeďte myší ve stromu struktury na první odstavec ve statickém kontejneru

„Předmět“

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 68 z 84

132.

Zvolte v kontextovém menu Logika/Podmínka.

$Dopis.Dokument.Predmet1 reprezentuje hodnotu zadanou koncovým uživatelem a pokud není
vyplněná, má být použita výchozí hodnota:

133.

Vložte uzel datového modelu jako vidíte v následujícím obrázku:

Pokud je prázdný, bude vypsán $Predmet_1, tedy parametr ze šablony:

134.

V kontextovém menu IF-podmínky vyberte možnost Logika/ELSE Podmínka:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 69 z 84

135.

Ve struktuře dokumentu se nyní zobrazí ELSE větev:

136.

137.

Zaškrtněte – pokud již automaticky aktivní není – zaškrtávací políčko vedle ELSE

Nastavte kurzor na “Odstavec” pod ELSE větví

138.

V okně “Obsah” vložte přes Vložit/Data Predmet_1.

Nyní je podmínka kompletní.

139.

Implementujte stejně podmínku pro předmět_2

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 70 z 84

Styly

Nyní se budeme zabývat formátováním tabulek na vyúčtování. Pro začátek je užitečné, podívat se
na jednoduchém případě na dva pomocníky formátování:

  Default.styleCollection
  Rozšířené vlastnosti

140.

Otevřete šablonu „Vyuctovani“ a nastavte kurzor ve stromu struktury na první

odstavec v (nestatickém) kontejneru. Zadejte následující text:

„Váš měsíční přehled:“

Text se automaticky objeví písmem SANS, velikosti 12, protože je to výchozí hodnota
z Default.styleCollection (styl bez jména). Pokud chceme konkrétní styly odstavců využívat
opakovaně, musíme si je vytvořit v Default.styleCollection. Tyto styly pak můžeme editovat
v Default.styleCollection a nebo přímo přes šablonu.

141.

Otevřete Default.styleCollection a pomocí ikony “+” v horní liště okna vytvořte

nový styl pro část odstavce - SpanStyle

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 71 z 84

142.

Pomocí ikony “+” na záhlaví nového sytlu SpanStyle přidejte nový atribur stylu –

“Název” a zadejte mu hodnotu „Standart“

143.

Stejným způsobem vložte následující vlastnosti stylu:

144.

Přidejte nový styl pro odstavec - ParStyle:

145.

Zadejte stylu název „Text“.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 72 z 84

146.

Vložte SpanStyle a nechte ho přes atribut „Nadřazený styl“ odkazovat na výše

vytvořený Standart:

147.

Uložte Default.styleCollection a přepněte opět do šablony.

Nyní lze nově nadefinovaný styl „Text“ zvolit přes okno “Vlastnosti”.

148.

Pro textovou řádku zvolte styl odstavce Text.

Nastavte kurzor ve stromu struktury na text „Váš měsíční přehled“ a otevřete v okně Vlastnosti
záložku „Pokročilé“.  Tam se přepněte na „Použité styly“. Odtud můžete měnit vlastnosti stylu
a ukládat je do Default.styleCollection.

149.

Změňte velikost písma na 11,0

Když následně uložíte šablonu, budou změny stylu převzaty do Default.styleCollection.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 73 z 84

150.

Ověřte v Default.styleCollection, že změny byly uloženy:

Tabulky

První ze tří vytvářených tabulek obsahuje Vaše data z datového modelu vyúčtování. Ta byla již
připojena k šabloně jako parametr.

151.

Přes kontextové menu v obsahu vložte tabulku:

152.

Potřebujeme tabulku se 4 sloupci, 1 řádkem a jedním řádkem hlavičky:

Pro formátování tabulky byly při založení Default.styleCollection vytvořeny tři styly.

153.

V okně Vlastnosti tabulky zvolte styl s šedými pruhy.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 74 z 84

154.

Do hlavičky dopište popisky a použijte pro ně náš styl „Text“

155.

Nastavte kurzor do prázdné řádky a vložte data z datového modelu Vyuctovani.

  Období: $Vyuctovani.Obdobi
  Celková doba: $Vyuctovani.CelkemTrvani
  Cena bez DPH: $Vyuctovani.CelkemBezDPH
  DPH: $Vyuctovani.DPH

156.

Označtě celou řádku tabulky, zvolte styl „Text“ a zvolte navíc zarovnání „vpravo“.

Tím je první tabulka hotová.

V další tabulce se seznámíme s jednoduchou strukturou opakování. V závislosti na tom, kolik
produktů zákazník využívá, takový bude mít tabulka počet řádků – pro každý produkt jeden řádek.

157.

Přes strom struktury vložte do kontejneru další odstavec

158.

Zvolte styl odstavce „Text“ a napište následující text:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 75 z 84

Zde je přehled Vašich produktů:

V datovém modelu je každý z produktů reprezentuje jedno připojení a představuje jednu řádku
tabulky.

159.

V dokumentu za textovou řádkou zvolte kontextové menu a zde Vložit/Data:

160.

V následujícím okně vyberte položku Pripojeni

Protože jde o opakující se strukturu, je zde k dispozici položka „Tabulka“ vpravo nahoře.

161.

Otevřete menu „Tabulka“ a zvolte styl tabulky s šedými pruhy

Tato vlastnost M/TEXT TONICu je dobrý příklad pro deklarativní použití. Hlavička je naplněna
poduzly datového modelu „Pripojeni“ a existuje tolik sloupců, kolik je v něm podřízených uzlů.
Hodnoty podřízených uzlů byly vloženy do řádků tabulky. A v zápatí jsou uvedeny součty všech
numericky definovaných poduzlů.

162.

Odmažte přebytečné sloupce, aby tabulka odpovídala vzorovému dokumentu:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 76 z 84

163.

Před vytvořením třetí tabulky vložte konec stránky z kontextového menu

Vložit/Zalomení stránky, napiště následující textovou řádku a naformátujte ji stylem

„Text“:

A zde je výpis jednotlivých připojení:

164.

Stejným způsobem jako v předchozím cvičení vložte tabulku pro opakující se

strukturu „Pripojeni“ a smažte všechny sloupce kromě sloupce „Produkt“. Vložte další

prázdný sloupec. Změňte popisky sloupců na:

  Produkt
  Spojení

Spojení jsou vytvořena v datovém modelu jako opakující se struktury pod připojením. Aby se
mohla vypisovat opakující se jednotlivá spojení v pravém sloupci naší tabulky, musí být vložena
další „vnitřní“ tabulka.

165.

Zvolte v první buňce tabulky pod „Spojení“ kontextové menu a zde Vložit/Tabulku

s pěti sloupci, jedním řádkem a jedním řádkem hlavičky.

Takto by měly sloupce tabulky vypadat:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 77 z 84

Zde je vidět standardní nastavení odsazení tabulek: zleva, zprava, nahoře a dole. My však
potřebujeme, aby byla vnitřní tabulka zcela bez odsazení. Proto zkopírujeme styl tabulky, uložíme
ho pod jiným jménem a upravíme ho.

166.

Otevřete Default.styleCollection, přepněte se v dolní části okna za záložku “Code”

vyhledejte kód stylu se jménem „Stripes“, zkopírujte celou definici stylu a vložte ji pod ni:

Přepněte se zpátky na záložku Design, mezi styly nyní vidíte další nový styl tabulky „Stripes“.

167.

168.

Změňte název stylu na „PruhyUvnitr“

Vložte následující vlastnosti stylu:

  Odsazení před: standardní hodnotu přepište na 0.0cm
  Odsazení za: standardní hodnotu přepište na 0.0cm

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 78 z 84

169.

Najeďte kurzorem do okna obsahu vnitřní tabulky:

170.

V okně Vlastnosti změňte v záložce tabulka styl tabulky na „PruhyUvnitr“

Výsledek je o něco lepší, aby však vnitřní tabulka vyplnila celý prostor vnější buňky, musíme ještě
dále upravit její nastavení.

171.

Ve stromu struktury najděte buňku, ve které je vložená tabulka. Poté v okně

Vlastnosti/Pokročilé přidáte pro styl buňky nastavení vnitřního okraje – Padding a

nastavte všechny hodnoty na 0.0cm:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 79 z 84

Na obrázku je vidět rozdíl, zda měníte samotnou definici stylu v Default.styleCollection a nebo
pouze poupravujete definici daného stylu pro potřeby aktuální šablony. Tato informace je
viditelná v hlavičce stylu ve ikony “+”. V tomto případě jsme změny provedli pouze pro tuto
šablonu.

Tabulka by nyní měla vypadat takto:

Pokud máte prázdný prostor nad vnitřní tabulkou, jako vidíte na obrázku nahoře, ve stromu
struktury vidíte řešení: v kontejneru je prázdný odstavec navíc.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 80 z 84

172.

Smažte odstavec nad vnitřní tabulkou.

173.

Do řádky vnitřní tabulky nyní vložíme opakující se strukturu pro jednotlivá spojení.

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 81 z 84

V okně „Vlastnosti“ se zobrazí možnosti vkládání pro smyčku:

174.

Otevřete okno vedle položky smyčka nad a zvolte v následujícím okně uzel

datového modelu “Hovory”.

V horní oblasti tohoto okna je vidět položka „Pripojeni“. Položka „Hovory“ pod ní je naše reference
pro vnitřní tabulku. Pozor: „Pripojeni“ je vidět ještě jednou pod „Vyuctovanim“. My však nyní
potřebujeme horní položku „Pripojeni“ s opakující se strukturou:

175.

Doplňte následující hodnoty do vnitřní tabulky a naformátujte je stylem “Text”.

Upravte šířku sloupců:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 82 z 84

  Datum: $Hovory.Datum
  Začátek: $Hovory.Začátek
  Trvání: $Hovory.Trvani
  Cíl: $Hovory.Cíl
  Tarif: $Hovory.Tarif

176.

Smažte zápatí vnější tabulky.

Ještě je třeba odstranit jednu estetickou vadu tabulky - ve druhém produktu by měla být první
řádka tabulky bílá. Problém je, že ve stylu tabulky je nastavena barva pouze pro sudé řádky,
zatímco liché řádky přebírají zděděný styl. To je pro vnitřní tabulku nevhodné, protože zde se dědí
styl z druhé řádky vnější tabulky a ten je v této sudé řádce šedý.

177.

Otevřete Default.styleCollection a přidejte do stylu tabulky „PruhyUvnitr“ vlastnost

stylu “Index”. Poté nastavte bílou barvu pozadí pro liché řádky:

Tak bude styl kompletní:

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 83 z 84

Podklady ke školení M/TEXT TONIC Šablony

KadeL Data servis, spol. s r.o.  Republikánská 45  312 00 Plzeň  www.kadel.cz

Strana 84 z 84

