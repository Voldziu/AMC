# Ile polskich serwisów newsowych publikuje masowo teksty AI?

*Notatka do plakatu · Analiza Mediów Cyfrowych 2026 · Mikołaj Machalski, Mikołaj Czachorowski, Wojciech Makowski, Jan Szyndlarewicz*

## Po co to badanie

Od premiery ChatGPT pod koniec 2022 r. napisanie artykułu po polsku kosztuje prawie nic. Serwisy, które żyją z ruchu z wyszukiwarek i mediów społecznościowych, mają więc powód, żeby publikować teksty napisane przez modele językowe. Chcieliśmy sprawdzić, czy da się to zmierzyć w konkretnych polskich serwisach i w ilu z nich takie teksty to co najmniej 20% artykułów. Taki serwis nazywamy masowym.

## Co zrobiliśmy

Zebraliśmy 35 628 artykułów z 45 serwisów z lat 2020–2025 z Common Crawl, publicznego archiwum internetu. Nie wiemy, kto napisał który z nich. Każdy tekst ocenił detektor Pangram, program, który szacuje, czy tekst wygląda na napisany przez AI.

Detektor się myli w obie strony: oznacza część tekstów pisanych przez ludzi i przepuszcza część tekstów AI. Dlatego nie oceniamy pojedynczych artykułów, tylko cały serwis, porównując go z nim samym:

- **Przed ChatGPT** (2020–2022) zakładamy, że teksty pisali ludzie. Odsetek tekstów oznaczonych w tych latach mówi, ile fałszywych alarmów detektor daje w danym serwisie.
- **Po ChatGPT** (2023–2025) sprawdzamy, o ile ten odsetek wzrósł. Liczy się tylko wzrost większy niż zwykłe wahania z roku na rok.
- **Przeliczenie.** Wzrost zamieniamy na udział tekstów AI poprawką Rogana–Gladen. To metoda z epidemiologii, którą szacuje się, ilu ludzi jest chorych, gdy test czasem się myli.

Do przeliczenia trzeba wiedzieć, jak często detektor łapie teksty AI. Sprawdziliśmy to sami: 100 polskich artykułów przerobiliśmy modelem GPT-4.1-mini i detektor oznaczył 26 przeróbek. Nie wiemy, czy w prawdziwych serwisach łapie tyle samo. Podajemy więc dwa szacunki: ostrożną dolną granicę, jakby detektor łapał wszystkie teksty AI, i szacunek przy zmierzonej skuteczności.

## Co wyszło

- **2 z 37 serwisów**, które da się porównać przed i po 2022 r., publikują masowo teksty, które detektor ocenia jako AI:
  - zmianynaziemi.pl: z ufnością 95% co najmniej 29,8% artykułów z lat 2023–2024, niezależnie od skuteczności detektora, o ile bez AI liczba fałszywych alarmów w serwisie by się nie zmieniła,
  - goniec.pl: około 50%, ale tylko przy zmierzonej skuteczności detektora; bez tego założenia dolna granica to 7,5%.
- **Żaden z 11 największych serwisów** nie jest masowy w analizie głównej.
- **W całej próbie** dolna granica udziału tekstów AI to 4,0%, a wśród największych serwisów 1,8%. Wyraźny wzrost widać dopiero od 2024 r.
- **Wybór detektora zmienia odpowiedź.** Detektory oparte na polskim modelu Bielik dobrze wypadają na ogólnym teście, ale nie odróżniają przeróbek od oryginałów. Gdybyśmy je wybrali, wyszłoby, że wzrostu prawie nie ma.

## Czego z tego nie wynika

- **To nie dowód autorstwa.** Wynik to szacunek statystyczny dla całego serwisu. Nie wskazuje, który artykuł napisała AI, i nie ocenia pracy redakcji. „Tekst AI” znaczy u nas: tekst, który detektor ocenia jako wygenerowany. Może to być też tekst ludzki mocno poprawiony przez AI.
- **Skuteczność detektora** znamy tylko dla przeróbek jednego modelu, a w prawdziwych serwisach jest inna.
- **Wzrost w czasie to nie dowód przyczyny.** Ten sam efekt mogłaby dać np. zmiana szablonu strony albo działu, z którego pochodzą artykuły.
- **Próba jest celowa.** Część serwisów wybraliśmy jako podejrzane, więc wyniki nie opisują polskich mediów w ogóle.

## Więcej

Kod, dane i preprint: <https://github.com/Voldziu/AMC>. Notatkę stworzono z pomocą AI.
