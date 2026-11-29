# Runda 2: decyzja sędziego

Oceny: hierarchia 7, wizualizacja 6, zwięzłość i język 7, wierność 7 (runda 1: 6, 5, 6, 5). Kontrole twarde przechodzą. Runda 2 z 3.

Przyjęte poprawki (10). Każdą sprawdzono próbną kompilacją plakatu i próbnymi wykresami w katalogu tymczasowym.
- R2-1, krytyczna: „Masowo” z jednostronną ufnością 95% (nowy klucz site_conf). Dopisek na wykresie odsyła do tej reguły i stoi pod „≈ 50%”, bez białej ramki; linie siatki tylko przy 10 i 20. Bez tej zmiany z plakatu wychodzi 1 albo 14 serwisów masowych, w tym money.pl i dziennik.pl z S1.
- R2-2, poważna: ucięty tytuł osi wykresu głównego. Dolny margines 26 mm, podpis „odsetek tekstów oznaczonych przez detektor [%]”, kontrola granic figury w save(), lewy margines wykresu rocznego 26 mm.
- R2-3, poważna: ograniczenia i ramka definicji 28 pt (PLAN.md: tekst ≥ 28 pt). Zdanie o użyciu AI pod QR, kolumna QR 72 mm, punkt 3 w brzmieniu z PLAN.md.
- R2-4, poważna: „Nie każdy tekst AI przekracza próg” i TPR jako „odsetek tekstów AI, które przekraczają próg”. Zdanie etyczne z PLAN.md, krok 4 bez fontu matematycznego i z „(nie górna granica)”.
- R2-5, poważna: „goniec.pl (szacunek warunkowy)” w wierszu nazwy i objaśnienie przeróbki w notce.
- R2-6 do R2-10, drobne: wstęp i krok 3 metody, kursywa Helvetica zamiast fontu matematycznego, krótsza karta zmianynaziemi.pl, dokładna linia nad wykresem („z co najmniej 50 tekstami w obu okresach”), twarde spacje, szare znaczniki listy, „AMC” w nagłówku.

Zapełnienie po zmianach (próba): karty 319,9/339, metoda 206,8/216, detektory 206,1/216, cała próba 105,3/108, ograniczenia 99,9/108, materiały 106,4/108, nagłówek 72,6/73 mm.

Odrzucone:
- Wyrównanie odstępów między pasami: zabrałoby 6 mm z pasa 3, który nie ma zapasu; to kosmetyka.
- Etykieta „≈ 50% (≥ 31%)”: warunkowa granica obok bezwarunkowej „≥ 29,8%” wzmocniłaby słabszy przypadek.
- Wskazanie serwisów S1 w karcie „0 z 11”: po ramce 28 pt zostałoby ok. 4,7 mm na odstęp.
- Kodowanie wykresu AUC, rozszerzenie ograniczenia 1 i dopisek w karcie S1: odrzucone w R1, bez nowych dowodów.
- „goniec.pl zawsze tylko „prawdopodobnie”” i „skok w obu serwisach”: pojęcia, których plakat nie definiuje ani nie pokazuje.
- „ani ocena praktyk redakcji”: wraca zdanie uzgodnione w PLAN.md; decyzja dla zespołu.

stop = false: przyjęto poprawkę krytyczną i cztery poważne.

## Uwagi dla zespołu

- GLOSSARY.md, hasło „Tekst AI”: dopisek „(wynik powyżej progu)” przeczy hasłu „TPR” (przy takiej definicji czułość wynosi z definicji 100%) i temu, jak preprint używa „tekstów ocenianych przez detektor jako generowane przez AI” (udział po poprawce). Plakat po R2-4 mówi „Nie każdy tekst AI przekracza próg”. Warto usunąć ten dopisek ze słownika.
- GLOSSARY.md, hasło „Serwis masowy”: opisuje prawdziwy udział, a klasyfikacja w preprincie (tabela reguły) używa dolnego końca przedziału 90%, czyli jednostronnej ufności 95%. Plakat po R2-1 podaje regułę; warto dopisać ją do słownika, żeby słownik, preprint i plakat mówiły to samo.
- Zdanie etyczne wróciło do brzmienia z PLAN.md. Preprint dodaje „ani oceną praktyk redakcji”; przy ramce 28 pt zmieści się tylko kosztem innego wiersza w kolumnie kart (np. objaśnienia przeróbki w karcie goniec.pl). Do decyzji zespołu.
- Wskazanie 4 serwisów S1 na wykresie („pogrubione nad linią przerywaną” w karcie „0 z 11”) odrzucono z braku miejsca. Kosztuje tyle co objaśnienie przeróbki w karcie goniec.pl (1 wiersz 24 pt); jeśli zespół woli je, można zamienić.
- check.py: kontrola „type” sprawdza skalę w design.json, ale nie to, czy sekcje tekstu używają T("body"); kontrola „source” łapie połknięty średnik tylko po #N.klucz, a nie po #box[…] (próbna kompilacja tej rundy go połknęła). Warto rozszerzyć obie, a kontrolę granic figury z R2-2 zostawić na stałe.
- Do rozmowy przy plakacie: money.pl i dziennik.pl mają szacunek warunkowy ok. 26% i 23%, ale nie są masowe, bo dolny koniec przedziału (ok. 11% i 13%) leży poniżej 20%. Czytelnik może sam policzyć wzór z kroku 4, więc warto mieć to wyjaśnienie gotowe.
- Odstępy między pasami są nierówne (7–9 mm u góry, 14–16 mm między pasami 3 i 4). Zostawiono je, bo pas 3 nie ma zapasu; po ustaleniu treści w ostatniej rundzie można je wyrównać, jeśli metoda i detektory zwolnią miejsce.

Pełne uwagi recenzentów: `reviews.json`; poprawki z instrukcjami i odrzucone uwagi: `decision.json`.
