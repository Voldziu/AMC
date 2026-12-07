# Co mówić przy plakacie (wersja po poprawkach)

Krótkie omówienie na około 3–4 minuty, a pod nim odpowiedzi na pytania, które mogą paść. Wskazówki w nawiasach kwadratowych mówią, co pokazać na plakacie; nie czyta się ich na głos. Wszystkie liczby są z plakatu albo z preprintu.

---

## 1. Pytanie i odpowiedź (ok. 30 s)

[wskaż tytuł i tezę]

Pytamy, ile polskich serwisów newsowych publikuje masowo teksty AI. „Masowo” ustaliliśmy przed obejrzeniem wyników: co najmniej 20% tekstów serwisu z lat 2023–2025.

Odpowiedź: widać to w 2 z 37 serwisów, które da się porównać przed i po 2022 r., ale w żadnym z największych.

## 2. Jak mierzymy bez etykiet (ok. 1 min)

[wskaż sekcję „Jak mierzymy bez etykiet”]

Mamy 35 628 artykułów z 45 serwisów z Common Crawl i przy żadnym nie wiemy, kto go napisał. Dlatego nie oceniamy pojedynczych tekstów, tylko całe serwisy. „Tekst AI” to u nas tekst, który detektor Pangram ocenia jako generowany przez AI, także mocno zredagowany tekst ludzki.

[przejdź po krokach 1–4]

1. Próg detektora ustawiamy na tekstach sprzed ChatGPT, które uznajemy za ludzkie: przekracza go 5% z nich. To nasz odsetek fałszywych alarmów.
2. Dla każdego serwisu liczymy, ile jego tekstów z lat 2020–2022 przekracza próg. To poziom bazowy *b*, czyli fałszywe alarmy w tym konkretnym serwisie.
3. Potem patrzymy, o ile ten odsetek wzrósł w latach 2023–2025. Wzrost liczy się dopiero powyżej 2,9 punktu procentowego, bo tyle wynoszą zwykłe wahania między latami, kiedy AI jeszcze nie było.
4. Wzrost przeliczamy na udział tekstów AI poprawką Rogana–Gladen. Do tego potrzebna jest czułość detektora, czyli jaki odsetek tekstów AI łapie. Tego nie wiemy na pewno, więc liczymy dwa warianty: 100%, co daje dolną granicę, bo detektor nie złapie więcej niż wszystkie teksty AI, oraz 26%, zmierzone na 100 polskich newsach przerobionych przez GPT.

## 3. Wyniki (ok. 1,5 min)

[wskaż wykres główny]

Każdy wiersz to serwis. Lewy panel to dolna granica, przy czułości 100%, prawy to szacunek przy czułości z przeróbek. Wąsy to przedział niepewności. Serwis jest masowy, gdy lewy koniec wąsa leży za przerywaną linią 20%, a jego wzrost przekracza zwykłe wahania.

[wskaż kartę zmianynaziemi.pl]

zmianynaziemi.pl jest masowy nawet w lewym panelu, czyli bez żadnego założenia o czułości: co najmniej 29,8% tekstów, szacunek punktowy 34,5%. Ten serwis nie ma danych z 2025 r., więc chodzi o lata 2023–2024.

[wskaż kartę goniec.pl]

goniec.pl jest masowy tylko w prawym panelu: przy czułości z przeróbek co najmniej 31%, szacunek około 50%. Bez założenia o czułości dolna granica to tylko 7,5%. Dlatego to wynik słabszy niż zmianynaziemi.pl.

[wskaż tabelkę „Czy wynik zależy od naszych decyzji?”]

Niektóre decyzje mogliśmy podjąć inaczej: inny próg detektora, osobny próg dla tekstów różnej długości, inny margines wahań albo definicja „masowo” jako 10 lub 30%. Tabelka pokazuje 9 takich wariantów, a obwiedziona kolumna to analiza główna. Za wynik uznajemy tylko serwisy masowe we wszystkich wariantach. To właśnie zmianynaziemi.pl i goniec.pl. nczas.com, elblag.net i pap.pl są masowe tylko w części wariantów, więc to kandydaci, a nie wynik. Żaden z 11 największych serwisów nie jest masowy w analizie głównej.

[wskaż sekcję „W całej próbie celowej”]

W całej próbie dolna granica udziału tekstów AI to 4%, a w największych serwisach 1,8%. Na stałym zestawie 16 serwisów wyraźny wzrost zaczyna się dopiero w 2024 r.

## 4. Detektor i ograniczenia (ok. 45 s)

[wskaż sekcję „Wybór detektora zmienia wynik”]

Wniosek metodologiczny: detektor trzeba sprawdzić na tekstach z badanej dziedziny. Detektory na polskim modelu Bielik wypadają na ogólnym polskim teście tak samo dobrze jak Pangram, ale nie odróżniają przeróbek GPT od oryginałów: zgadują jak rzut monetą. Gdybyśmy je wybrali, wyszłoby, że wzrostu prawie nie ma.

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
