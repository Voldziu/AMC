# Runda 4 (końcowa): decyzja sędziego

Oceny: hierarchia 8, wizualizacja 7, zwięzłość i język 8, wierność 8 (runda 3: 7, 7, 8, 7). Kontrole twarde przechodzą. To runda końcowa samej recenzji (workflow skrócony do 3 iteracji), więc poprawki trafiają do raportu dla zespołu. Wszystkie 9 sprawdzono razem na kopii repozytorium: check.py przechodzi, pola się mieszczą (metoda 208,8/210 mm, pozostałe bez zmian).

Przyjęte (wszystkie drobne):
- R4-1 (wierność + język): karta goniec.pl podaje też granicę niezależną od czułości („przy dowolnej czułości co najmniej 7,5%”), a znika powtórzenie „przy tej czułości”; nadal 4 wiersze. Preprint za wynik uznaje π_min, a plakat od R3-1 mówi, że czułość w danych jest inna.
- R4-2 (wizualizacja, obniżone z poważnej): notka przy czarnych kropkach nad linią przerywaną: udział niepewny, dane nie oddzielają kilku procent od kilkudziesięciu (zdanie preprintu; obejmuje 4 serwisy S1 i globalna.info). Plakat nie mówił nic błędnego, brakowało zastrzeżenia.
- R4-3 (wierność): nagłówek „W całej próbie celowej”; abstrakt i wnioski podają 4,0% z „celowo dobranej”.
- R4-4 (język): „(AUC 0,79–0,84 wobec 0,80)”, jak w preprincie.
- R4-5, R4-6 (hierarchia): 4,0% i 1,8% w kolorze akcentu; tytuł wykresu rocznego 24 pt ink, bo niesie wniosek „wzrost od 2024 r.”.
- R4-7 (wizualizacja): 7,1% i 8,5% nad własnymi wąsami.
- R4-8 (język): „poziom bazowy (krok 2)” w karcie zmianynaziemi.pl.
- R4-9 (hierarchia): 6 mm zamiast 4 mm między wstępem metody a krokiem 1.

Odrzucone:
- Nagłówek „Wynik zbiorczy”: ten nagłówek zmienia R4-3, a „W całej próbie” to brzmienie PLAN.md.
- Nowe brzmienie końca kroku 4: obecna forma jest jasna pod wzorem, a proponowana elipsa czyta się trudniej.
- Zdjęcie pogrubienia Pangrama: odrzucone w rundach 1 i 2, brak nowych dowodów.
- Osobny wiersz o globalna.info: obejmuje go R4-2.

Stop: tak (kontrole przechodzą, nie ma uwag krytycznych ani poważnych). Najważniejsze dla zespołu: decyzja o π_gold goniec.pl w preprincie (team_notes).

## Uwagi dla zespołu

- To runda końcowa samej recenzji: workflow skrócono na prośbę użytkownika do 3 iteracji, więc R4-1 – R4-9 (wszystkie drobne) nie zostały naniesione i trafiają do raportu. Sędzia sprawdził wszystkie 9 razem na kopii repozytorium w katalogu tymczasowym (repozytorium bez zmian poza docs/poster/review/iter-4/): uv run python src/poster_figures.py i check.py --renders przechodzą (ALL PASS, 37 liczb, wszystkie w preprincie); pola: nagłówek 72,6/73, teza i wynik 379,5/380, karty 322,9/339, metoda 208,8/210, detektory 200,1/210, cała próba 105,7/108, ograniczenia 99,9/108, materiały 97,6/108 mm. Kto je naniesie, powinien dostać te same liczby i obejrzeć build/render/band2_hero_left.png i band4_bottom.png.
- Nadal otwarte i najważniejsze (z rundy 3): czy π_gold ≈ 50% dla goniec.pl da się utrzymać przy danych tego serwisu z 2025 r. (ok. 36,5% oznaczonych tekstów, więcej niż TPR = 26%). To decyzja o preprincie; za nią poszłyby teza „2 z 37”, karta i etykieta na wykresie głównym. Do tego czasu R4-1 pokazuje w karcie granicę niezależną od czułości (7,5%), tak jak preprint w wynikach dla serwisów.
- GLOSSARY.md, hasło „Tekst AI”: dopisek „(wynik powyżej progu)” nadal przeczy hasłu „TPR” i zdaniu plakatu „Nie każdy tekst AI przekracza próg (krok 1)”; recenzenci języka i wierności zgłaszają to trzecią rundę z rzędu. Hasło „Serwis masowy” nadal nie podaje reguły z jednostronną ufnością 95%.
- „Poprawka Rogana–Gladena”: współautorką jest najpewniej Beth C. Gladen (do potwierdzenia); żeńskiego nazwiska zakończonego spółgłoską się nie odmienia, więc poprawnie byłoby „Rogana–Gladen”. Zmieniać naraz w GLOSSARY.md, preprincie i kroku 4 plakatu albo wcale.
- Niepewność na wykresie głównym: R4-2 dodaje tylko zdanie z preprintu. Jeśli zespół chce ją narysować, wiernym sposobem są przedziały udziału jak na rys. 6 preprintu, nie wąsy odsetków; to zmiana uzgodnionego wykresu.
- Gęstość: tekst ciągły ma ok. 406 słów (górna granica dla A1), dwie trzecie w prawej kolumnie pasa 2 i w metodzie. Po R4-9 metoda ma 1,2 mm zapasu. Przy końcowej redakcji zespołu (PLAN.md) każdy zwolniony wiersz w metodzie warto przeznaczyć na odstęp między krokami (spacing 5 → 8 mm), żeby kroki miały ten sam rytm co punkty ograniczeń.
- Do rozmowy przy plakacie: globalna.info leży na samym progu (dolna granica π_gold 19,5% wobec 20%, w granicach błędu Monte Carlo) i preprint traktuje go jako nierozstrzygnięty; money.pl i dziennik.pl mają szacunek warunkowy ok. 26% i 23%, ale dolny koniec przedziału poniżej 20%. Warto też mieć gotowe wyjaśnienie, czemu goniec.pl liczy się do „2 z 37”, choć przy dowolnej czułości ma co najmniej 7,5%.
- PLAN.md nadal opisuje czerwoną „linię 20%”, „pas marginesu dryfu” i nagłówek „Wybór detektora zmienia odpowiedź”, których na plakacie nie ma (rundy 1 i 3); warto poprawić PLAN.md, żeby opisywał plakat.

Pełne uwagi recenzentów: `reviews.json`; poprawki z instrukcjami i odrzucone uwagi: `decision.json`.
