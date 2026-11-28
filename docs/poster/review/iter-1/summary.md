# Runda 1: decyzja sędziego

Kontrole twarde: wszystkie przechodzą (build/check.json).
Oceny: hierarchia 6/10, wizualizacja 5/10, zwięzłość i język 6/10, wierność 5/10.

Przyjęte: 13 poprawek (2 krytyczne, 5 poważnych, 6 drobnych). Szczegóły w decision.json.
- R1-1 (krytyczna): osie wykresów pokazują surowy odsetek oznaczonych, a karty, teza i definicja „masowo” udział po poprawce. Czerwony goniec.pl stoi na osi poniżej 20%. Zgłosili to wszyscy czterej recenzenci.
- R1-2 (krytyczna): karta 1 gubi warunek niezmienionego poziomu bazowego. „Dolna granica 31%” w karcie 2 to koniec przedziału π_gold, a stoi tuż pod definicją dolnej granicy jako niezależnej od czułości.
- R1-3: opis kandydata w legendzie przeczył karcie „0 z 11”.
- R1-4: w metodzie brakowało definicji r i nazwy marginesu dryfu, a krok 4 nie mówił, że dolna granica to TPR 100%.
- R1-5: karty (80 pt) były większe niż teza (60 pt); teraz 56 pt, a kolumna kart ma czytelne grupy.
- R1-6: między metodą a „W całej próbie” było 5 mm; teraz ok. 14 mm, bez zmian w check.py.
- R1-7: blok detektorów ma nagłówek bliski PLAN.md, precyzyjny akapit i pogrubiony wniosek.
- R1-8 do R1-13 (drobne): liczba 37 przy wykresie, przesłanie wykresu rocznego, wyrównanie pasa 4 i „95% CI”, „lub działu” w ograniczeniu 2, zastrzeżenie o tekstach redagowanych przez AI, typografia.
Wszystkie poprawki razem sprawdziłem na kopii roboczej. Pola się mieszczą: teza 379,5/380, metoda 206,8/216, detektory 206,1/216, cała próba 105,3/108, ograniczenia 104,7/108. Kontrola liczb przechodzi.

Odrzucone (14 uwag lub ich części):
- kreski dryfu i przedziały na wykresie głównym, bo zagęszczają najgęstszy wykres;
- dodatkowe liczby w kartach (7,5%, 95% ufności, [31; 77]);
- zmiany ograniczenia 1 i zwrotu „nie dowód”, bo to ustalenia z PLAN.md;
- zmiana kodowania wykresu AUC i dopisek w karcie „0 z 11”, bo dają mały zysk;
- „37 porównywalnych” zamiast „cała próba”, bo preprint mówi „cała próba”;
- osobny odstęp nad pasem dolnym ze zmianą check.py, bo zastępuje go R1-6.

Stop: nie, bo zostają 2 poprawki krytyczne i 5 poważnych.

## Uwagi dla zespołu

- PLAN.md: nagłówek „Wybór detektora zmienia odpowiedź” ma przy 48 pt 295 mm, a kolumna 269 mm, więc R1-7 daje „Wybór detektora zmienia wynik”. Jeśli zespół chce dokładnego brzmienia z planu, trzeba przyjąć nagłówek w dwóch wierszach albo poprawić PLAN.md.
- GLOSSARY.md: hasła „Poziom bazowy”, „Nadwyżka” i „Margines dryfu” mówią o „odsetku tekstów AI”, czyli o surowym odsetku oznaczonych. Preprint i plakat po R1-1 mówią „odsetek oznaczonych”, a „udział tekstów AI” zostawiają dla wielkości po poprawce. Warto ujednolicić słownik, także hasło „Serwis masowy” (reguła z tab. 3 preprintu używa dolnej granicy przedziału udziału).
- Preprint: abstrakt podaje 29,8% artykułów zmianynaziemi.pl „z lat 2023–2025”, a sekcja 6.3 precyzuje, że w praktyce chodzi o lata 2023–2024 (brak danych z 2025 r.). Plakat podaje 2023–2024; warto poprawić abstrakt.
- check.py: kontrola liczb odejmuje liczby z tekstów wykresów bez sprawdzania ich w preprincie, a kontrola źródła nie wykrywa liczb wpisanych w poster.typ wprost. Zasada „każda liczba z numbers.json” nie jest więc w pełni pilnowana. Po poprawkach tej rundy wszystkie liczby z wykresów są w preprincie (sprawdzone na próbnym PDF), ale warto rozszerzyć kontrolę.
- PLAN.md: wykres główny miał mieć „pas marginesu dryfu”; jest przerywana linia podziału z liczbą serwisów po obu stronach. Recenzent proponował kreskę b + 2,9 pp w każdym wierszu (odrzucone jako zagęszczenie). Jeśli zespół rozumiał „pas” inaczej, trzeba to doprecyzować.
- Przy plakacie warto mieć gotowe ustne wyjaśnienie, dlaczego ≈ 50% dla goniec.pl to szacunek warunkowy: preprint (7.1) pokazuje, że π_gold maleje z progiem, więc przy FPR 5% najpewniej przeszacowuje udział.

Pełne uwagi recenzentów: `reviews.json`; poprawki z instrukcjami i odrzucone uwagi: `decision.json`.
