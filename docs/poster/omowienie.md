# Omówienie plakatu (8 minut)

Scenariusz dla jednej osoby. Czasy są orientacyjne, razem 8 minut, około 1200 słów mówionych, czyli szybkie tempo. Jeśli na próbie wyjdzie za długo, skróć akapit „Niepewność” i przykład goniec.pl w części 2 (część 3 o wykresie i mapie odporności pokrywa ten przykład). Wskazówki w nawiasach kwadratowych mówią, co pokazać na plakacie; nie czyta się ich na głos. Liczby są z plakatu i preprintu.

---

## 1. Pytanie i teza (0:00–1:00)

[wskaż tytuł]

Nasze pytanie brzmi: ile polskich serwisów newsowych publikuje masowo teksty AI? Od premiery ChatGPT pod koniec 2022 r. napisanie artykułu po polsku kosztuje prawie nic, więc serwisy żyjące z ruchu z wyszukiwarek mają powód, żeby z tego korzystać. Chcieliśmy to zmierzyć osobno dla każdego serwisu.

„Masowo” zdefiniowaliśmy przed obejrzeniem wyników: co najmniej 20% artykułów z lat 2023–2025.

[wskaż tezę]

Odpowiedź jest na górze: masowe publikowanie tekstów AI widać w 2 z 37 serwisów, ale nie w największych. Dokładniej: chodzi o teksty, które detektor ocenia jako generowane przez AI, a w jednym z tych dwóch serwisów wynik zależy od założenia o czułości detektora. Zaraz pokażę, skąd te liczby, bo najciekawsze w tym projekcie jest to, jak mierzyć coś, czego nie widać w danych wprost.

## 2. Jak to liczyliśmy (1:00–4:30)

[wskaż sekcję „Jak mierzymy bez etykiet”]

**Dane.** Mamy 35 628 artykułów z 45 serwisów z lat 2020–2025, pobranych z Common Crawl. Problem polega na tym, że przy żadnym artykule nie wiemy, kto go napisał. Nie mamy etykiet.

**Detektor i jego błędy.** Każdy tekst ocenia detektor Pangram i daje mu wynik. Detektor myli się w dwie strony. Po pierwsze, oznacza część tekstów ludzkich: to fałszywe alarmy, FPR. Po drugie, nie łapie części tekstów AI: odsetek tekstów AI, które łapie, to czułość, TPR. Dlatego pojedynczy oznaczony artykuł niczego nie dowodzi. Przy naszym progu co dwudziesty tekst ludzki też jest oznaczony. Wnioskujemy więc tylko o całym serwisie.

[wskaż krok 1]

**Krok 1, próg.** Przyjmujemy, że teksty sprzed ChatGPT, z lat 2020–2022, napisali ludzie. Próg detektora ustawiamy tak, żeby przekraczało go 5% tych tekstów. To jest FPR równe 5%.

[wskaż krok 2]

**Krok 2, poziom bazowy b.** Dla każdego serwisu liczymy, jaki odsetek jego tekstów z lat 2020–2022 jest oznaczony. To jest *b*: fałszywe alarmy w tym konkretnym serwisie. Każdy serwis ma swój styl, więc porównujemy go tylko z nim samym.

[wskaż krok 3]

**Krok 3, nadwyżka.** *r* to odsetek oznaczonych tekstów tego samego serwisu w latach 2023–2025. Nadwyżka to *r* minus *b*. Żeby nie brać szumu za sygnał, sprawdziliśmy, jak bardzo ten odsetek waha się między latami, kiedy AI jeszcze nie było. Zrobiliśmy 110 takich porównań w latach 2020–2022. Ich 95. percentyl to 2,9 punktu procentowego i to jest nasz margines dryfu. Ponad ten margines wychodzi 17 serwisów.

[wskaż krok 4 i wzór]

**Krok 4, czym jest π.** π to prawdziwy udział tekstów AI wśród artykułów serwisu z lat 2023–2025. Na przykład π równe 0,3 znaczy, że 30 na 100 artykułów to teksty AI. Tej liczby nie widzimy, bo nie mamy etykiet. Widzimy tylko *r*, odsetek oznaczonych. Poprawka Rogana–Gladen łączy jedno z drugim.

Rozumowanie jest takie. Każdy artykuł jest albo tekstem AI, z prawdopodobieństwem π, albo ludzkim, z prawdopodobieństwem 1 minus π. Tekst AI detektor oznacza z prawdopodobieństwem TPR, tekst ludzki z prawdopodobieństwem *b*. Odsetek oznaczonych to więc średnia ważona: *r* równa się π razy TPR plus (1 minus π) razy *b*. Przekształcamy to równanie i dostajemy wzór z plakatu: π równa się (*r* minus *b*) przez (TPR minus *b*).

W liczniku jest nadwyżka oznaczonych. W mianowniku jest to, o ile częściej detektor oznacza tekst AI niż ludzki, czyli ile nadwyżki daje jeden tekst AI. Ten wzór to estymator Rogana–Gladen z epidemiologii. Tam służy do szacowania, ilu ludzi jest chorych, kiedy test raz daje fałszywy alarm, a raz przeoczy chorobę.

**Czułość i dwa szacunki.** Do wzoru potrzebujemy TPR. Zmierzyliśmy go sami: 100 polskich artykułów przerobiliśmy modelem GPT-4.1-mini i detektor oznaczył 26 przeróbek, czyli TPR to 26%. Nie wiemy jednak, czy prawdziwe teksty AI w serwisach są tak samo trudne do wykrycia. Dlatego liczymy dwa szacunki:

- **dolna granica**, przy TPR równym 100%: detektor nie może złapać więcej niż wszystkich tekstów AI, więc prawdziwy udział nie jest mniejszy, o ile bez AI poziom bazowy by się nie zmienił, a artykuły są od siebie niezależne; to lewy panel wykresu;
- **szacunek warunkowy**, przy TPR równym 26%: prawdziwy tylko wtedy, gdy teksty w serwisie są równie trudne do wykrycia jak nasze przeróbki; to prawy panel.

**Przykład.** W zmianynaziemi.pl *b* to 3,1%, a *r* to 36,5%. Przy TPR 100% wychodzi 36,5 minus 3,1, czyli 33,4, podzielone przez 96,9, czyli 34,5%. W goniec.pl *b* to 5,3%, a *r* to 15,7%. Przy TPR 26% mamy 10,4 przez 20,7, czyli około 50%, ale przy TPR 100% tylko około 11%. Widać, jak bardzo wynik goniec.pl zależy od założenia o czułości.

**Niepewność.** *r*, *b* i TPR pochodzą z ograniczonej liczby tekstów, więc każdą z nich losujemy 5000 razy i za każdym razem liczymy π. Serwis jest masowy, jeśli jego nadwyżka przekracza margines dryfu, a 5. percentyl symulacji dla jednego z dwóch szacunków, czyli granica z jednostronną ufnością 95%, wynosi co najmniej 20%. Za odpowiedź uznajemy tylko serwisy masowe we wszystkich 9 wariantach analizy.

## 3. Wyniki (4:30–6:30)

[wskaż wykres główny]

Wykres pokazuje 37 serwisów, które mają po co najmniej 50 tekstów przed i po 2022 r. Na osi jest od razu udział tekstów AI, czyli π. Lewy panel to dolna granica, prawy to szacunek warunkowy. Wąsy to przedział 90%, a ich lewy koniec to granica z jednostronną ufnością 95%. Reguła jest więc prosta do odczytania: serwis jest masowy, gdy lewy koniec wąsa leży za przerywaną linią 20%.

[wskaż zmianynaziemi.pl w lewym panelu i kartę obok]

zmianynaziemi.pl ma, z jednostronną ufnością 95%, co najmniej 29,8%, niezależnie od czułości detektora: jego wąs w lewym panelu leży cały za linią. Warunki są dwa: bez AI jego poziom bazowy by się nie zmienił, a artykuły są od siebie niezależne. Serwis nie ma danych z 2025 r., więc liczba dotyczy lat 2023–2024. W prawym panelu szacunek przekracza 100%, bo oznaczonych jest więcej tekstów, niż wyłapuje detektor na naszych przeróbkach.

[wskaż goniec.pl w prawym panelu i kartę obok]

goniec.pl jest masowy tylko w prawym panelu: przy czułości z przeróbek dolna granica to 31%, a szacunek około 50%. W lewym panelu, przy dowolnej czułości, dolna granica to tylko 7,5%.

[wskaż puste czerwone kółka]

pap.pl, elblag.net i nczas.com to kandydaci: są masowe w analizie głównej, ale nie we wszystkich wariantach.

[wskaż mapę odporności pod kartami]

Mapa sprawdza, czy wynik przetrwa zmianę założeń. Każda kolumna to jeden z 9 wariantów: inny próg detektora, osobny próg dla klas długości tekstu, inny margines dryfu albo definicja „masowo” jako 10 lub 30%. Obwiedziona kolumna to analiza główna, a czerwone pole znaczy „masowy w tym wariancie”. zmianynaziemi.pl i goniec.pl są czerwone w każdej kolumnie, kandydaci tylko w części.

[wskaż cztery dolne wiersze mapy]

Cztery dolne wiersze to największe serwisy: money.pl, o2.pl, dziennik.pl i interia.pl. Żaden z 11 największych nie jest masowy w analizie głównej, a te cztery są czerwone tylko w pojedynczych wariantach.

[wskaż pas dolny]

W całej próbie dolna granica udziału tekstów AI to 4,0%, a wśród największych serwisów 1,8%. Na stałym składzie 16 serwisów widać, że wyraźny wzrost zaczyna się dopiero w 2024 r.

## 4. Wybór detektora i ograniczenia (6:30–8:00)

[wskaż sekcję „Wybór detektora zmienia wynik”]

Wniosek metodologiczny jest taki: detektor trzeba sprawdzić na tekstach z badanej dziedziny. Binoculars i Fast-DetectGPT na polskim modelu Bielik są na polskim zbiorze testowym Śmigiel równie dobre jak Pangram, z AUC 0,79–0,84 wobec 0,80. Na naszych przeróbkach newsów mają jednak AUC 0,49–0,56, czyli zgadują jak rzut monetą. Gdybyśmy wybrali detektor tylko na podstawie Śmigiela, napisalibyśmy, że wzrostu prawie nie ma.

[wskaż ograniczenia]

Trzy ograniczenia:

1. Czułość znamy tylko dla przeróbek jednego modelu, a w danych jest inna.
2. Mamy korelację w czasie, nie dowód: ten sam wzrost mogłaby dać zmiana szablonu strony albo działu, z którego crawl pobrał teksty.
3. Próba jest celowa, więc nie uogólniamy wyników na polskie media.

Dlatego nigdzie nie piszemy, że serwis „używa AI”. Mówimy o nadwyżce tekstów, które detektor ocenia jako generowane przez AI. To szacunek statystyczny, nie dowód autorstwa żadnego tekstu.

[wskaż QR]

Kod, dane i preprint są w repozytorium pod kodem QR. Dziękujemy.

---

## Pytania, które mogą paść

**Skąd wiadomo, że teksty z lat 2020–2022 są ludzkie?**
To założenie, nie fakt, i mówimy o nim wprost. Granicą jest premiera ChatGPT, 30 listopada 2022 r. Gdyby część tych tekstów była z AI, *b* byłoby zawyżone, a nasze szacunki zaniżone. Taki błąd osłabiałby więc tezę, a nie ją wzmacniał.

**Czy oznaczony artykuł to tekst AI?**
Nie. Przy FPR 5% co dwudziesty tekst ludzki też jest oznaczony. Dlatego wnioskujemy tylko o nadwyżce w całym serwisie.

**Dlaczego goniec.pl liczy się do „2 z 37”, skoro przy dowolnej czułości ma tylko 7,5%?**
Reguła z preprintu uznaje serwis za masowy, gdy nadwyżka przekracza margines dryfu, a dolna granica któregokolwiek z dwóch szacunków wynosi co najmniej 20%. goniec.pl spełnia ją szacunkiem warunkowym: dolna granica to 31%. Preprint nazywa to „masowy prawdopodobnie”, a nie „mocne dowody”. Dlatego na karcie stoi liczba z prawego panelu (≥ 31%), z dopiskiem, że przy dowolnej czułości to 7,5%. Na mapie odporności jest to pole z jedną kropką zamiast dwóch. Wynik jest stabilny we wszystkich 9 wariantach.

**W goniec.pl w 2025 r. oznaczonych jest około 36% tekstów, więcej niż TPR 26%. Czy 50% nie jest zawyżone?**
Możliwe, że tak. Gdy odsetek oznaczonych przekracza TPR, teksty AI w tym serwisie są łatwiejsze do wykrycia niż nasze przeróbki, a wtedy szacunek przy TPR 26% przeszacowuje udział. Ale sam rok 2025 daje w goniec.pl dolną granicę 27,0% bez żadnego założenia o czułości, czyli powyżej 20%. Za cały okres 2023–2025 kryterium spełnia tylko szacunek warunkowy, bo w latach 2023–2024 wzrostu nie było. Dlatego goniec.pl to „masowy prawdopodobnie”, a nie „mocne dowody”, a 50% podajemy jako szacunek warunkowy.

**Skąd wiecie, że to nie zmiana szablonu strony?**
Nie wiemy. To nasze ograniczenie 2. Skoki przypadają w różnych serwisach na różne lata, więc nie tłumaczy ich jedno wspólne zdarzenie. Bez ręcznego przejrzenia tekstów nie odróżnimy jednak skoku od zmiany szablonu albo działu. Dlatego mówimy o korelacji w czasie.

**Dlaczego próg 20%?**
Definicję ustaliliśmy przed obejrzeniem wyników. Sprawdziliśmy też próg 30%: dwa masowe serwisy zostają.

**Dlaczego 37, a nie 45 serwisów?**
Porównanie przed i po wymaga co najmniej 50 tekstów w obu okresach. Osiem serwisów tego nie spełnia.

**Dlaczego nie Bielik, skoro to polski model?**
Bo na naszych przeróbkach polskich newsów detektory na Bieliku zgadują jak rzut monetą (AUC 0,49–0,56), a Pangram ma AUC 0,88.

**Co z globalna.info?**
Leży na samym progu: dolna granica szacunku warunkowego to 19,5% wobec wymaganych 20%. Ta różnica mieści się w błędzie symulacji, więc traktujemy go jako przypadek nierozstrzygnięty.

**37 serwisów to 37 testów. Czy część wyników nie jest przypadkowa?**
W najgorszym razie około dwóch dolnych granic przekroczyłoby próg przypadkiem. Formalnej korekty nie stosujemy. Ryzyko dotyczy serwisów bliskich progu: pap.pl, elblag.net, nczas.com i globalna.info, czyli kandydatów, a nie dwóch serwisów z tezy. Szacunki punktowe serwisów wybranych jako masowe są też prawdopodobnie zawyżone, bo wybraliśmy je na tych samych danych.

**Czy 4,0% to dużo?**
To dolna granica dla celowo dobranej próby, a nie wynik dla polskich mediów. Szacunek warunkowy dla całej próby to 18,1% [9,7; 32,2].
