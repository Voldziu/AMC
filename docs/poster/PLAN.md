# Plakat: ustalenia

Wynik trzech rund pytań (28.11.2026). Źródła treści: `docs/paper/overleaf/preprint.tex`, `GLOSSARY.md`. Kryteria oceny: `docs/Zasady zaliczenia.pdf`, sekcja 4.4.

## Treść

- **Język:** polski. **Odbiorcy:** studenci i pracownicy Katedry Sztucznej Inteligencji PWr.
- **Teza (nagłówek):** „Masowe publikowanie tekstów AI widać w 2 z 37 serwisów, ale nie w największych.”
  Karty obok wykresu doprecyzowują: zmianynaziemi.pl ma co najmniej 29,8% (lata 2023–24, przy dowolnej czułości), goniec.pl ok. 50% tylko jako szacunek warunkowy (przy dowolnej czułości co najmniej 7,5%).
- **Tytuł:** pytanie z preprintu.
- **Pojęcia:** „tekst AI” zdefiniowany raz, w widocznym miejscu, jako *tekst, który detektor ocenia jako generowany przez AI*. Nigdzie nie piszemy „serwis X używa AI”.
  Od 01.12.2026 wykres główny pokazuje wprost udział tekstów AI (po poprawce z kroku 4), więc liczby z kart są lewymi końcami wąsów w odpowiednim panelu; wykres roczny nadal pokazuje odsetek oznaczonych.
- **Jednozdaniowe wyjaśnienia:** FPR, TPR, poprawka Rogana–Gladen (na podstawie `GLOSSARY.md`).
- **Serwisy:** podawane z nazwy, z jednym zdaniem etycznym: „szacunek statystyczny, nie dowód autorstwa żadnego tekstu”.
- **Ograniczenia (3):**
  1. czułość znana tylko dla przeróbek jednego modelu, a w danych inna,
  2. korelacja w czasie, nie dowód (zmiana szablonu lub działu też dałaby skok),
  3. próba celowa, bez uogólnień na polskie media.
- **Wynik dla całej próby:** blok liczbowy z dolną granicą 4,0% [2,4; 6,1] dla całej próby i 1,8% [0,3; 3,4] dla S1.
- **Kandydaci:** pap.pl, elblag.net i nczas.com tylko jako wyróżnione (puste) kropki na wykresie głównym. neon24.pl pomijamy.
- **Odporność:** mapa 9 wariantów (jak fig08 z preprintu) dla 9 serwisów: 5 masowych w analizie głównej i 4 z S1 masowe w którymś wariancie; zastępuje kartę „0 z 11”.
- **Definicja „tekstu AI”:** we wstępie metody (od 01.12.2026; wcześniej w ramce przy wykresie).

## Forma

- **A1 pionowo**, 594 × 841 mm, biała karta, bez spadu, margines bezpieczny 20 mm.
- **Krój:** TeX Gyre Heros (darmowy odpowiednik Helvetiki, licencja GUST/LPPL, pliki w `assets/fonts`), w plakacie i na wykresach. Do 30.11.2026 była to Helvetica Neue, której nie ma poza macOS. Min. rozmiary: tytuł ≥ 90 pt, nagłówki ≥ 48 pt, tekst ≥ 28 pt, podpisy i osie ≥ 22 pt.
- **Paleta:** szarości i jeden akcent, czerwień PWr `#AF1C05` (serwisy masowe, ich udział i kluczowe liczby). Polski zapis liczb (przecinek dziesiętny).
- **Układ „billboard”, od góry:**
  1. Nagłówek (~8%): tytuł, 4 autorów, AMC, loga PWr i KSI.
  2. Teza i wykres główny (~40%).
  3. Dwie kolumny (~37%): lewa „Jak mierzymy bez etykiet” (schemat w 4 krokach), prawa „Wybór detektora zmienia wynik” (brzmienie „…zmienia odpowiedź” nie mieści się w kolumnie).
  4. Pas dolny (~15%): wynik dla całej próby celowej, ograniczenia, QR do repo, informacja o użyciu AI.
- **Wykresy (4):**
  - główny (`forest.pdf`, od 01.12.2026 zamiast dumbbella z odsetkiem oznaczonych): forest plot jak fig06 z preprintu, udział tekstów AI 2023–25 dla 37 serwisów, lewy panel π_min (TPR 100%), prawy π_gold (TPR 26%), wąsy 90% CI, linia „masowo” 20%, kolory jak role na plakacie (2 stabilne, 3 kandydatów),
  - odporność (`robust.pdf`, w kolumnie kart): mapa jak fig08 z preprintu, obwiedziona kolumna = analiza główna,
  - AUC Śmigiel vs gold dla 5 detektorów (też dumbbell),
  - odsetek oznaczonych tekstów rok po roku (stały skład 16 serwisów).

## Technika

- **Typst** (skład) i **matplotlib**, wektorowy PDF w rozmiarze docelowym. Wynik: `docs/poster/poster.pdf`.
- `src/poster_figures.py` korzysta z obliczeń `src/paper_figures.py` i zapisuje wykresy oraz `docs/poster/numbers.json`. Typst czyta liczby z JSON-a i żadnej nie wpisuje się ręcznie.
- Loga: `docs/poster/assets/pwr_logo.svg` (z pwr.edu.pl), `docs/poster/assets/ksi_logo.png` (z ai.pwr.edu.pl).

## Workflow weryfikujący

1. **Fundament (sesja główna):** wykresy, `numbers.json`, `docs/poster/check.py` (kontrole twarde), szkielet `poster.typ` v0.
2. **Pętla (workflow, 3 iteracje w jednym uruchomieniu, plus runda końcowa samej recenzji):**
   - kontrole twarde: wymiary A1, osadzone fonty, minimalne rozmiary czcionek, tekst w marginesie, każda liczba z `numbers.json` obecna w preprincie i brak liczb w `.typ` spoza JSON-a,
   - 4 recenzentów równolegle, po jednym kryterium: hierarchia (test 10 sekund), wizualizacja, zwięzłość i język, wierność (adwersarz),
   - recenzenci widzą tylko PNG (z 2 m, z 1 m, z bliska, wycinki sekcji), swoje kryterium, preprint i `GLOSSARY.md`; recenzent wierności dodatkowo `numbers.json`,
   - sędzia scala uwagi (`severity`, `criterion`, `evidence`, `fix`), a builder poprawia.
3. **Stop:** kontrole twarde przechodzą i nie ma uwag `critical` ani `major`, albo minęły 3 iteracje. Uwagi `minor` trafiają do raportu dla zespołu.
4. **Ślad:** raporty w `docs/poster/review/iter-N/`, commit po każdej iteracji na `poster/start`, bez pusha.
5. **Wynik:** 3 iteracje i runda końcowa; oceny 6/5/6/5 → 8/7/8/8, bez uwag `critical` i `major`. Drobne poprawki z rundy końcowej (R4-1 – R4-9) naniesiono w sesji głównej.

## Poza zakresem (później)

- Notatka dla odbiorcy spoza zespołu.
- 8-minutowe omówienie: do dopytania prowadzącego, czy to ustne omówienie plakatu, czy osobne slajdy.
- Teksty pisze agent, a zespół przeredaguje je na końcu.
