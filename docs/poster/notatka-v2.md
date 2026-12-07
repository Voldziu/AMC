# Ile polskich serwisów newsowych publikuje masowo teksty AI?

*Notatka do plakatu · Analiza Mediów Cyfrowych 2026 · Mikołaj Machalski, Mikołaj Czachorowski, Wojciech Makowski, Jan Szyndlarewicz*

## Po co to badanie

Od premiery ChatGPT pod koniec 2022 r. napisanie artykułu po polsku kosztuje prawie nic. Serwisy, które żyją z ruchu z wyszukiwarek i mediów społecznościowych, mają więc powód, żeby publikować teksty napisane przez modele językowe. Chcieliśmy sprawdzić, czy da się to zmierzyć w konkretnych polskich serwisach i w ilu z nich takie teksty to co najmniej 20% artykułów z lat 2023–2025. Taki serwis nazywamy masowym. Próg 20% ustaliliśmy przed obejrzeniem wyników.

## Co zrobiliśmy

Zebraliśmy 35 628 artykułów z 45 serwisów z lat 2020–2025 z Common Crawl, publicznego archiwum internetu. Nie wiemy, kto napisał który z nich. Każdy tekst ocenił detektor Pangram, program, który szacuje, czy tekst wygląda na napisany przez AI.

Detektor się myli w obie strony: oznacza część tekstów pisanych przez ludzi i przepuszcza część tekstów AI. Dlatego nie oceniamy pojedynczych artykułów, tylko cały serwis, porównując go z nim samym:

- **Próg detektora.** Zakładamy, że teksty sprzed ChatGPT (2020–2022) pisali ludzie. Próg ustawiamy tak, żeby przekraczało go 5% z nich. To odsetek fałszywych alarmów.
- **Przed ChatGPT** (2020–2022) liczymy, jaki odsetek tekstów danego serwisu przekracza próg. To jego poziom bazowy: fałszywe alarmy w tym konkretnym serwisie.
- **Po ChatGPT** (2023–2025) sprawdzamy, o ile ten odsetek wzrósł. Liczy się tylko wzrost powyżej 2,9 punktu procentowego, bo tyle wynoszą zwykłe wahania między latami, kiedy AI jeszcze nie było.
- **Przeliczenie.** Wzrost zamieniamy na udział tekstów AI poprawką Rogana–Gladen. To metoda z epidemiologii, którą szacuje się, ilu ludzi jest chorych, gdy test czasem się myli.

Do przeliczenia trzeba wiedzieć, jak często detektor łapie teksty AI. Sprawdziliśmy to sami: 100 polskich artykułów przerobiliśmy modelem GPT-4.1-mini i detektor oznaczył 26 przeróbek. Nie wiemy, czy w prawdziwych serwisach łapie tyle samo. Podajemy więc dwa szacunki: ostrożną dolną granicę, jakby detektor łapał wszystkie teksty AI, i szacunek przy zmierzonej skuteczności (26%).

Każdy szacunek ma przedział niepewności, bo opiera się na ograniczonej liczbie tekstów. Serwis uznajemy za masowy, gdy jego wzrost przekracza zwykłe wahania, a dolny koniec przedziału któregokolwiek z dwóch szacunków wynosi co najmniej 20%. Ten dolny koniec to jednostronna granica ufności 95%: tak liczona granica tylko w 5% przypadków wypada powyżej prawdziwego udziału. Część decyzji mogliśmy podjąć inaczej (próg detektora, osobny próg dla tekstów różnej długości, margines wahań, definicja „masowo” jako 10 lub 30%), dlatego powtórzyliśmy analizę w 9 wariantach. Za wynik uznajemy tylko serwisy masowe we wszystkich.

## Co wyszło

- **2 z 37 serwisów**, które da się porównać przed i po 2022 r., publikują masowo teksty, które detektor ocenia jako AI:
  - zmianynaziemi.pl: co najmniej 29,8% artykułów z lat 2023–2024 (szacunek 34,5%), niezależnie od skuteczności detektora; w 2025 r. serwis nie ma danych,
  - goniec.pl: co najmniej 31% (szacunek około 50%), ale tylko przy zmierzonej skuteczności detektora; bez tego założenia dolna granica to 7,5%, więc to wynik słabszy.
- **Trzech kandydatów** (nczas.com, elblag.net, pap.pl) jest masowych w analizie głównej, ale nie we wszystkich wariantach, więc nie zaliczamy ich do wyniku.
- **Żaden z 11 największych serwisów** nie jest masowy w analizie głównej. Cztery z nich są masowe tylko w pojedynczych wariantach.
- **W całej próbie** dolna granica udziału tekstów AI to 4,0% [2,4; 6,1], a wśród największych serwisów 1,8% [0,3; 3,4] (przedziały 95%). Na stałym zestawie 16 serwisów wyraźny wzrost widać dopiero od 2024 r.
- **Wybór detektora zmienia odpowiedź.** Detektory oparte na polskim modelu Bielik dobrze wypadają na ogólnym polskim teście PolEval Śmigiel (AUC 0,79–0,84, Pangram 0,80), ale nie odróżniają przeróbek GPT od oryginałów (AUC 0,49–0,56, Pangram 0,88). Gdybyśmy je wybrali, wyszłoby, że wzrostu prawie nie ma.

## Czego z tego nie wynika

- **To nie dowód autorstwa.** Wynik to szacunek statystyczny dla całego serwisu. Nie wskazuje, który artykuł napisała AI, i nie ocenia pracy redakcji. „Tekst AI” znaczy u nas: tekst, który detektor ocenia jako wygenerowany przez AI. Może to być też tekst ludzki mocno zredagowany przez AI.
- **Skuteczność detektora** znamy tylko dla przeróbek jednego modelu, a w prawdziwych serwisach jest inna.
- **Korelacja, nie przyczynowość.** Wzrost zbiega się z pojawieniem się ChatGPT, ale nie mamy ręcznej oceny tekstów ani deklaracji redakcji.
- **Przedziały zakładają niezależność artykułów.** Teksty jednego autora czy działu są do siebie podobne, więc prawdziwa niepewność może być większa. Dlatego wniosek opieramy na stabilności we wszystkich wariantach, a nie na jednej dolnej granicy.
- **Próba jest celowa.** Część serwisów wybraliśmy jako podejrzane, więc wyniki nie opisują polskich mediów w ogóle.

## Więcej

Kod, dane i preprint: <https://github.com/Voldziu/AMC>. Notatkę stworzono z pomocą AI.
