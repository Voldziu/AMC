# Runda 3: decyzja sędziego

Oceny: hierarchia 7, wizualizacja 7, zwięzłość i język 8, wierność 7 (runda 2: 7, 6, 7, 7). Kontrole twarde przechodzą. To ostatnia iteracja z poprawkami (workflow skrócony do 3), więc wszystkie 14 poprawek sprawdzono razem na kopii repozytorium: check.py przechodzi w całości, każde pole się mieści.

Przyjęte, poważne:
- R3-1 (wierność): ograniczenie 1 z wnioskiem preprintu „a w danych jest inna”. Od tej czułości zależy ≈ 50% goniec.pl, a w 2025 r. serwis ma więcej oznaczonych tekstów niż TPR z przeróbek. Rundy 1–2 odrzuciły to z powodu brzmienia z PLAN.md; to brzmienie zostaje, dochodzą 4 słowa preprintu.
- R3-2 (wierność): „≈ 50% (szacunek warunkowy)” na wykresie głównym, szarym zwykłym krojem jak w karcie. Powód odrzucenia z rundy 2 zniknął, bo R2-1 usunął z dopisku odesłanie do kart.
- R3-3 (hierarchia): pierwsza karta stała 1,4 mm pod tezą; teraz 7,6 mm i w linii z legendą wykresu.

Przyjęte, drobne:
- R3-4: odstępy między pasami 10 mm, pas 3 ma 210 mm, wniosek o detektorze bliżej wykresu (runda 2 odłożyła to do ostatniej rundy).
- R3-5–R3-7: podpis nad wykresem głównym zwykłym krojem, siatka tylko przy 10 (linia przy 20 udawała próg „masowo”), b i r w legendzie.
- R3-8–R3-11: przeróbka „z zachowaniem cytatów”, „Wyniki to szacunek statystyczny…”, „czyli FPR w tym serwisie”, twarde spacje w terminach i w ograniczeniu 3.
- R3-12–R3-14: interlinia i odesłanie „(krok 4)” w bloku „W całej próbie”, notka pod QR w 4 wierszach.

Odrzucone:
- Wąsy 95% dla b i r na wykresie głównym: o kolorze kropki decydują przedział udziału i stabilność w wariantach, a wąsy odsetków nie pokazują żadnego z nich; to też nowe przedziały spoza preprintu i 34 znaczniki więcej na najgęstszym wykresie.
- Szare nazwy serwisów spoza S1: trzecie, nigdzie nieobjaśnione kodowanie etykiet.
- Usunięcie „(S1)”: kod jest objaśniony na miejscu i łączy plakat z tabelami preprintu.
- Wariant „(warunkowo)” czerwonym pogrubieniem: zastąpiony terminem z karty (R3-2).

Stop: nie, bo przyjęto 3 poprawki poważne. Najważniejsza uwaga dla zespołu: π_gold = 50% dla goniec.pl przeczy danym tego serwisu z 2025 r. (team_notes).

## Uwagi dla zespołu

- Najważniejsze, do sprawdzenia w preprincie (sygnał recenzenta wierności, rachunek potwierdzony na tab. 8 i aneksie): goniec.pl ma w 2025 r. ok. 36,5% oznaczonych tekstów (π_min 32,9% przy b = 5,3%), czyli więcej niż TPR = 26%, a w latach 2023–2024 nadwyżki prawie nie ma (π_min 0,0 i 1,3%). Według sekcji 4.4 model z czułością z przeróbek nie opisuje więc tych danych: π_gold = 50% za lata 2023–2025 oznacza, że w 2025 r. tekstów AI byłoby ok. półtora raza więcej niż artykułów. Przy najniższej czułości zgodnej z danymi z 2025 r. (ok. 36%) udział za lata 2023–2025 wynosi najwyżej ok. 33%, a przy TPR = 100% 10,9%. Status „masowy” goniec.pl, karta „≈ 50%” i „2 z 37” w tezie zależą więc od założenia, któremu przeczą dane tego serwisu. Plakat musi mówić to samo co preprint, więc R3-1 i R3-2 tylko ujawniają warunkowość; decyzja, czy zmienić preprint (a za nim tezę, kartę i wykres główny), należy do zespołu.
- „Poprawka Rogana–Gladena”: współautorką jest najpewniej Beth C. Gladen (do potwierdzenia). Żeńskich nazwisk zakończonych spółgłoską się nie odmienia, więc poprawnie byłoby „poprawka Rogana–Gladen”. Zmieniać naraz w GLOSSARY.md, preprincie i kroku 4 plakatu albo wcale.
- GLOSSARY.md nadal ma usterki zgłoszone w rundzie 2: hasło „Tekst AI” z dopiskiem „(wynik powyżej progu)” przeczy hasłu „TPR” i zdaniu plakatu „Nie każdy tekst AI przekracza próg”, a hasło „Serwis masowy” nie podaje reguły z jednostronną ufnością 95% (tabela reguły w preprincie, ramka „Masowo” na plakacie).
- PLAN.md opisuje czerwoną „linię 20%” i „pas marginesu dryfu” na wykresie głównym. Linii 20% nie ma, bo oś pokazuje odsetek oznaczonych, a nie udział (po R3-6 nie ma też szarej linii siatki przy 20), a margines dryfu pokazuje przerywana linia podziału. Warto poprawić PLAN.md, żeby opisywał plakat.
- Niepewność na wykresie głównym (odrzucona uwaga 1 wizualizacji): jeśli zespół chce ją pokazać, wiernym sposobem byłby przedział udziału z rys. 6 preprintu, a nie wąsy odsetków. To zmiana uzgodnionego wykresu, więc decyzja zespołu.
- Plakat nie wspomina o założeniu niezależności artykułów (ograniczenie 8 preprintu). Przy trzech uzgodnionych ograniczeniach to dopuszczalne, ale warto mieć gotową odpowiedź ustną, tak jak wyjaśnienie, dlaczego ≈ 50% to szacunek warunkowy.
- To ostatnia iteracja z poprawkami (workflow skrócony do 3 iteracji). Sędzia sprawdził wszystkie 14 poprawek razem na kopii repozytorium: check.py przechodzi w całości, a pola mają: nagłówek 72,6/73, teza i wynik 379,5/380, karty 322,9/339, metoda 206,8/210, detektory 200,1/210, cała próba 105,7/108, ograniczenia 99,9/108, materiały 97,6/108 mm. Inne liczby po buildzie znaczą, że któraś zmiana weszła inaczej; warto też obejrzeć build/render/poster_mid.png.

Pełne uwagi recenzentów: `reviews.json`; poprawki z instrukcjami i odrzucone uwagi: `decision.json`.
