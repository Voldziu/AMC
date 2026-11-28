# Pomiar tekstów AI w polskich serwisach newsowych

Słownik pojęć projektu: jak mierzymy udział tekstów generowanych przez AI w pojedynczych serwisach bez etykiet autorstwa. Obowiązuje w preprincie, na plakacie i w notatce dla odbiorcy.

## Teksty i serwisy

**Tekst AI**:
Tekst, który detektor ocenia jako generowany przez AI; może to być też tekst ludzki mocno zredagowany przez AI. To ocena detektora, nie stwierdzenie autorstwa, i nie każdy tekst AI przekracza próg (zob. TPR).
_Avoid_: tekst napisany przez AI, serwis „używa AI”

**Tekst oznaczony**:
Tekst, którego wynik detektora przekracza próg, ustawiony tak, by przekraczało go 5% tekstów z okresu bazowego. Oznaczane są też teksty ludzkie (zob. FPR), więc pojedyncze oznaczenie niczego nie dowodzi.
_Avoid_: tekst AI (o tekście powyżej progu), tekst wykryty

**Serwis masowy**:
Serwis z nadwyżką większą niż margines dryfu, którego udział tekstów AI w latach 2023–2025 wynosi co najmniej 20% z jednostronną ufnością 95%. Gdy warunek spełnia dolna granica udziału, to mocne dowody; gdy tylko szacunek przy czułości z przeróbek, masowość prawdopodobna.
_Avoid_: serwis generujący, farma treści

**Serwis porównywalny**:
Serwis z co najmniej 50 tekstami zarówno w latach 2020–2022, jak i 2023–2025. Tylko dla takich serwisów szacujemy udział tekstów AI.

**Warstwa (S1, S2, S3)**:
Grupa serwisów w ramie próby: S1 to największe serwisy z rankingu Tranco, S2 dalsze serwisy z rankingu, S3 serwisy spoza rankingu dodane ręcznie.

## Pomiar

**Okres bazowy**:
Lata 2020–2022, przed premierą ChatGPT. Zakładamy, że teksty z tego okresu napisali ludzie.

**Poziom bazowy**:
Odsetek oznaczonych tekstów serwisu w okresie bazowym, czyli odsetek fałszywych alarmów detektora na jego tekstach ludzkich.
_Avoid_: baseline

**Nadwyżka**:
Różnica między odsetkiem oznaczonych tekstów serwisu w latach 2023–2025 a jego poziomem bazowym, w punktach procentowych.

**Margines dryfu**:
95. percentyl zmian odsetka oznaczonych tekstów między jednym rokiem okresu bazowego a pozostałymi, czyli zmian bez udziału AI. Nadwyżka nie większa od marginesu nie jest sygnałem.

**FPR (odsetek fałszywych alarmów)**:
Odsetek tekstów ludzkich, które przekraczają próg.

**TPR (czułość)**:
Odsetek tekstów AI, które przekraczają próg.

**Przeróbka**:
Artykuł ze zbioru gold napisany od nowa przez GPT-4.1-mini z zachowaniem faktów i cytatów oryginału. Na przeróbkach mierzymy czułość.
_Avoid_: tekst syntetyczny, parafraza

## Szacunki udziału

**Udział tekstów AI**:
Odsetek tekstów AI wśród artykułów serwisu, przeliczony z odsetka oznaczonych tekstów poprawką Rogana–Gladena. Podajemy go jako dolną granicę udziału albo jako szacunek przy czułości z przeróbek.
_Avoid_: odsetek tekstów AI (myli się z odsetkiem oznaczonych)

**Poprawka Rogana–Gladena**:
Przeliczenie odsetka oznaczonych tekstów na udział tekstów AI z uwzględnieniem fałszywych alarmów i czułości detektora.
_Avoid_: estymator ACC (na plakacie)

**Dolna granica udziału (π_min)**:
Udział tekstów AI przy założeniu, że detektor wykrywa wszystkie teksty AI (TPR = 100%). Nie może być zawyżona przez nieznaną czułość.

**Szacunek przy czułości z przeróbek (π_gold)**:
Udział tekstów AI przy czułości zmierzonej na przeróbkach. Szacunek warunkowy, nie górna granica.
