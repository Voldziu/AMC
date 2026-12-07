# Co mówić przy plakacie (wersja po poprawkach)

Krótkie omówienie na około 3–4 minuty, a pod nim odpowiedzi na pytania, które mogą paść. Wskazówki w nawiasach kwadratowych mówią, co pokazać na plakacie; nie czyta się ich na głos. Wszystkie liczby są z plakatu albo z preprintu.

---

## 1. Pytanie i odpowiedź (ok. 30 s)

[wskaż tytuł]

Nasze pytanie brzmi: ile polskich serwisów newsowych publikuje masowo teksty AI? Od premiery ChatGPT pod koniec 2022 r. napisanie artykułu po polsku kosztuje prawie nic, więc serwisy żyjące z ruchu z wyszukiwarek mają powód, żeby z tego korzystać. Chcieliśmy to zmierzyć osobno dla każdego serwisu.

„Masowo” zdefiniowaliśmy przed obejrzeniem wyników: co najmniej 20% artykułów z lat 2023–2025.

[wskaż tezę]

Odpowiedź jest na górze: masowe publikowanie tekstów AI widać w 2 z 37 serwisów, ale nie w największych.

## 2. Jak mierzymy bez etykiet (ok. 1 min)

[wskaż sekcję „Jak mierzymy bez etykiet”]

**Dane.** Mamy 35 628 artykułów z 45 serwisów pobranych z Common Crawl z lat 2020-2025. Problem polega na tym, że przy żadnym artykule nie wiemy, kto go napisał. Nie mamy etykiet.

**Detektor i jego błędy.** Każdy tekst ocenia detektor Pangram i daje mu wynik. Detektor myli się w dwie strony. Po pierwsze, oznacza część tekstów ludzkich: to fałszywe alarmy, FPR. Po drugie, nie łapie części tekstów AI: odsetek tekstów AI, które łapie, to czułość, TPR. Dlatego pojedynczy oznaczony artykuł niczego nie dowodzi. Przy naszym progu co dwudziesty tekst ludzki też jest oznaczony. Wnioskujemy więc tylko o całym serwisie.

[przejdź po krokach 1–4]

1. Przyjmujemy, że teksty sprzed ChatGPT, z lat 2020–2022, napisali ludzie. Próg detektora ustawiamy tak, żeby przekraczało go 5% tych tekstów. To jest FPR równe 5%.
2. Dla każdego serwisu liczymy, ile jego tekstów z lat 2020–2022 przekracza próg. To poziom bazowy *b*, czyli fałszywe alarmy w tym konkretnym serwisie. Każdy serwis ma swój styl, więc porównujemy go tylko z nim samym.
3. Potem patrzymy, o ile ten odsetek wzrósł w latach 2023–2025. Wzrost liczy się dopiero powyżej 2,9 punktu procentowego, bo tyle wynoszą zwykłe wahania między latami, kiedy AI jeszcze nie było.
4. Wzrost przeliczamy na udział tekstów AI poprawką Rogana–Gladen. Do tego potrzebna jest czułość detektora, czyli jaki odsetek tekstów AI łapie. Tego nie wiemy na pewno, więc liczymy dwa warianty: 100%, co daje dolną granicę, bo detektor nie złapie więcej niż wszystkie teksty AI, oraz 26%, zmierzone na 100 polskich newsach przerobionych przez GPT.

(Trochę bardziej szczegółowo:)

Rozumowanie jest takie. Każdy artykuł jest albo tekstem AI, z prawdopodobieństwem π, albo ludzkim, z prawdopodobieństwem 1 minus π. Tekst AI detektor oznacza z prawdopodobieństwem TPR, tekst ludzki z prawdopodobieństwem *b*. Odsetek oznaczonych to więc średnia ważona: *r* równa się π razy TPR plus (1 minus π) razy *b*. Przekształcamy to równanie i dostajemy wzór z plakatu: π równa się (*r* minus *b*) przez (TPR minus *b*).

W liczniku jest nadwyżka oznaczonych. W mianowniku jest to, o ile częściej detektor oznacza tekst AI niż ludzki, czyli ile nadwyżki daje jeden tekst AI. Ten wzór to estymator Rogana–Gladen z epidemiologii. Tam służy do szacowania, ilu ludzi jest chorych, kiedy test raz daje fałszywy alarm, a raz przeoczy chorobę.

**Czułość i dwa szacunki.** Do wzoru potrzebujemy TPR. Zmierzyliśmy go sami: 100 polskich artykułów przerobiliśmy modelem GPT-4.1-mini i detektor oznaczył 26 przeróbek, czyli TPR to 26%. Nie wiemy jednak, czy prawdziwe teksty AI w serwisach są tak samo trudne do wykrycia. Dlatego liczymy dwa szacunki:

- **dolna granica**, przy TPR równym 100%: detektor nie może złapać więcej niż wszystkich tekstów AI, więc prawdziwy udział nie jest mniejszy, o ile bez AI poziom bazowy by się nie zmienił, a artykuły są od siebie niezależne; to lewy panel wykresu;
- **szacunek warunkowy**, przy TPR równym 26%: prawdziwy tylko wtedy, gdy teksty w serwisie są równie trudne do wykrycia jak nasze przeróbki; to prawy panel.

**Przykład.** W zmianynaziemi.pl *b* to 3,1%, a *r* to 36,5%. Przy TPR 100% wychodzi 36,5 minus 3,1, czyli 33,4, podzielone przez 96,9, czyli 34,5%. W goniec.pl *b* to 5,3%, a *r* to 15,7%. Przy TPR 26% mamy 10,4 przez 20,7, czyli około 50%, ale przy TPR 100% tylko około 11%. Widać, jak bardzo wynik goniec.pl zależy od założenia o czułości.

**Niepewność.** *r*, *b* i TPR pochodzą z ograniczonej liczby tekstów, więc każdą z nich losujemy 5000 razy i za każdym razem liczymy π. Serwis jest masowy, jeśli jego nadwyżka przekracza margines dryfu, a 5. percentyl symulacji dla jednego z dwóch szacunków, czyli granica z jednostronną ufnością 95%, wynosi co najmniej 20%. Za odpowiedź uznajemy tylko serwisy masowe we wszystkich 9 wariantach analizy.


## 3. Wyniki (ok. 1,5 min)

[wskaż wykres główny]

Każdy wiersz to serwis. Lewy panel to dolna granica, przy czułości 100%, prawy to szacunek przy czułości z przeróbek. Wąsy to przedział 90%, a ich lewy koniec to granica z jednostronną ufnością 95%. Serwis jest masowy, gdy lewy koniec wąsa leży za przerywaną linią 20%, a jego wzrost przekracza zwykłe wahania.

[wskaż kartę zmianynaziemi.pl]

zmianynaziemi.pl jest masowy nawet w lewym panelu, czyli bez żadnego założenia o czułości: co najmniej 29,8% tekstów, szacunek punktowy 34,5%. Ten serwis nie ma danych z 2025 r., więc chodzi o lata 2023–2024. W prawym panelu szacunek przekracza 100%, bo oznaczonych jest więcej tekstów, niż wyłapuje detektor na naszych przeróbkach.

[wskaż kartę goniec.pl]

goniec.pl jest masowy tylko w prawym panelu: przy czułości z przeróbek co najmniej 31%, szacunek około 50%. Bez założenia o czułości dolna granica to tylko 7,5%. Dlatego to wynik słabszy niż zmianynaziemi.pl.

[wskaż puste czerwone kółka]

pap.pl, elblag.net i nczas.com to kandydaci: są masowe w analizie głównej, ale nie we wszystkich wariantach.

[wskaż tabelkę „Czy wynik zależy od naszych decyzji?”]

Niektóre decyzje mogliśmy podjąć inaczej: inny próg detektora, osobny próg dla tekstów różnej długości, inny margines wahań albo definicja „masowo” jako 10 lub 30%. Tabelka pokazuje 9 takich wariantów, a obwiedziona kolumna to analiza główna. Za wynik uznajemy tylko serwisy masowe we wszystkich wariantach. To właśnie zmianynaziemi.pl i goniec.pl. nczas.com, elblag.net i pap.pl są masowe tylko w części wariantów, więc to kandydaci, a nie wynik. Żaden z 11 największych serwisów nie jest masowy w analizie głównej.

[wskaż sekcję „W całej próbie celowej”]

W całej próbie dolna granica udziału tekstów AI to 4%, a w największych serwisach 1,8%. Na stałym zestawie 16 serwisów wyraźny wzrost zaczyna się dopiero w 2024 r.

## 4. Detektor i ograniczenia (ok. 45 s)

[wskaż sekcję „Wybór detektora zmienia wynik”]

Wniosek metodologiczny jest taki: detektor trzeba sprawdzić na tekstach z badanej dziedziny. Binoculars i Fast-DetectGPT na polskim modelu Bielik są na polskim zbiorze testowym Śmigiel równie dobre jak Pangram, z AUC 0,79–0,84 wobec 0,80. Na naszych przeróbkach newsów mają jednak AUC 0,49–0,56, czyli zgadują jak rzut monetą. Gdybyśmy wybrali detektor tylko na podstawie Śmigiela, napisalibyśmy, że wzrostu prawie nie ma.

[wskaż ograniczenia]

Ograniczenia: czułość znamy tylko dla przeróbek jednego modelu. Wzrost zbiega się w czasie z pojawieniem się ChatGPT, ale to korelacja, nie dowód: nie mamy ręcznej oceny tekstów ani deklaracji redakcji. Próba jest celowa, więc nie uogólniamy na polskie media. Dlatego nie mówimy, że jakiś serwis „używa AI”, tylko że ma nadwyżkę tekstów, które detektor ocenia jako AI.

[wskaż QR]

Kod, dane i preprint są pod kodem QR.

---

## Pytania, które mogą paść

**Skąd wiecie, że teksty z lat 2020–2022 są ludzkie?**
To założenie, nie fakt. Granicą jest premiera ChatGPT pod koniec 2022 r. Gdyby część tych tekstów była z AI, poziom bazowy byłby zawyżony, a nasze szacunki zaniżone. Ten błąd osłabiałby więc tezę, a nie ją wzmacniał.

**Czy oznaczony artykuł to tekst AI?**
Nie. Przy naszym progu co dwudziesty tekst ludzki też jest oznaczony. Dlatego wnioskujemy tylko o nadwyżce w całym serwisie.

**Dlaczego legenda mówi o przedziale 90%, a na dole plakatu jest 95%?**
Dla serwisu pytamy tylko, czy udział AI wynosi *co najmniej* 20%, więc liczy się wyłącznie dolna granica. Lewy koniec przedziału 90% (5. percentyl) to jednostronna granica z ufnością 95%. Dla całej próby nie stosujemy progu, tylko opisujemy wynik, więc podajemy zwykły dwustronny przedział 95%.

**Na czym polega ta niepewność na wąsach?**
Odsetki przed i po oraz czułość pochodzą z ograniczonej liczby tekstów. Losujemy je 5000 razy i za każdym razem liczymy udział AI. Wąs to przedział od 5. do 95. percentyla tych symulacji.

**Dlaczego goniec.pl liczy się do „2 z 37”, skoro bez założenia o czułości ma tylko 7,5%?**
Reguła uznaje serwis za masowy, gdy dolna granica w którymkolwiek z dwóch paneli wynosi co najmniej 20%. goniec.pl spełnia ją w prawym panelu (31%) i to we wszystkich 9 wariantach. W preprincie nazywamy to „masowo: prawdopodobnie”, a zmianynaziemi.pl „masowo: mocne dowody”. Na tabelce odporności widać to jako jedną kropkę zamiast dwóch.

**Dlaczego dla zmianynaziemi.pl w prawym panelu jest „> 100%”?**
W tym serwisie oznaczonych jest więcej tekstów, niż detektor łapie na naszych przeróbkach. Znaczy to, że tamtejsze teksty AI są łatwiejsze do wykrycia niż nasze przeróbki, prawdopodobnie generowane od zera. Dlatego dla tego serwisu podajemy wynik z lewego panelu.

**Skąd wiecie, że to AI, a nie np. zmiana szablonu strony?**
Nie wiemy na pewno i właśnie to mówi ograniczenie „korelacja, nie przyczynowość”. Skoki przypadają w różnych serwisach na różne lata, więc nie tłumaczy ich jedno wspólne zdarzenie. Ale bez ręcznego przejrzenia tekstów nie odróżnimy skoku od np. nowego szablonu albo nowego działu.

**Czy artykuły w serwisie są od siebie niezależne?**
Przedziały to zakładają, a w praktyce teksty jednego autora czy działu są do siebie podobne. Symulacja w preprincie pokazuje, że przy zależnych artykułach dolna granica trafia w 85–87% przypadków zamiast w 95%. Dlatego wniosek opieramy na stabilności we wszystkich wariantach, a nie na jednej dolnej granicy.

**Dlaczego próg 20%?**
Ustaliliśmy go przed obejrzeniem wyników. Sprawdziliśmy też 10% i 30%: oba serwisy z tezy zostają masowe.

**Dlaczego 37, a nie 45 serwisów?**
Porównanie przed i po wymaga co najmniej 50 tekstów w obu okresach. Osiem serwisów tego nie spełnia.

**Dlaczego nie Bielik, skoro to polski model?**
Bo na przeróbkach polskich newsów detektory na Bieliku mają AUC 0,49–0,56, czyli zgadują, a Pangram ma 0,88.

**37 serwisów to 37 testów. Czy część wyników nie jest przypadkowa?**
W najgorszym razie około dwóch dolnych granic przekroczyłoby próg przypadkiem. Ryzyko dotyczy serwisów bliskich progu, czyli kandydatów, a nie dwóch serwisów z tezy. Dlatego za wynik uznajemy tylko serwisy stabilne we wszystkich wariantach.

**Co z globalna.info?**
Leży tuż pod progiem: dolna granica w prawym panelu to 19,5% wobec wymaganych 20%. Traktujemy go jako przypadek nierozstrzygnięty.

**Czy 4% to dużo?**
To dolna granica dla celowo dobranej próby, a nie wynik dla polskich mediów. Przy czułości z przeróbek szacunek dla całej próby to około 18% [9,7; 32,2].
