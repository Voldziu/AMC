# Pomiar tekstów AI w polskich serwisach newsowych

Słownik pojęć projektu: jak mierzymy udział tekstów generowanych przez AI w pojedynczych serwisach bez etykiet autorstwa. Obowiązuje w preprincie, na plakacie i w notatce dla odbiorcy.

## Teksty i serwisy

**Tekst AI**:
Tekst, który detektor ocenia jako generowany przez AI (wynik powyżej progu). To ocena detektora, nie stwierdzenie autorstwa.
_Avoid_: tekst napisany przez AI, serwis „używa AI”

**Serwis masowy**:
Serwis, w którym teksty AI stanowią co najmniej 20% artykułów z lat 2023–2025.
_Avoid_: serwis generujący, farma treści

**Serwis porównywalny**:
Serwis z co najmniej 50 tekstami zarówno w latach 2020–2022, jak i 2023–2025. Tylko dla takich serwisów szacujemy udział tekstów AI.

**Warstwa (S1, S2, S3)**:
Grupa serwisów w ramie próby: S1 to największe serwisy z rankingu Tranco, S2 dalsze serwisy z rankingu, S3 serwisy spoza rankingu dodane ręcznie.

## Pomiar

**Okres bazowy**:
Lata 2020–2022, przed premierą ChatGPT. Zakładamy, że teksty z tego okresu napisali ludzie.

**Poziom bazowy**:
Odsetek tekstów AI w serwisie w okresie bazowym, czyli odsetek fałszywych alarmów detektora na jego tekstach ludzkich.
_Avoid_: baseline

**Nadwyżka**:
Różnica między odsetkiem tekstów AI w serwisie w latach 2023–2025 a jego poziomem bazowym, w punktach procentowych.

**Margines dryfu**:
Największa zmiana odsetka tekstów AI (95. percentyl), jaka zdarza się między latami okresu bazowego bez udziału AI. Nadwyżka poniżej marginesu nie jest sygnałem.

**FPR (odsetek fałszywych alarmów)**:
Odsetek tekstów ludzkich, które detektor ocenia jako AI.

**TPR (czułość)**:
Odsetek tekstów AI, które detektor rozpoznaje jako AI.

**Przeróbka**:
Artykuł ze zbioru gold napisany od nowa przez GPT-4.1-mini z zachowaniem faktów i cytatów oryginału. Na przeróbkach mierzymy czułość.
_Avoid_: tekst syntetyczny, parafraza

## Szacunki udziału

**Poprawka Rogana–Gladena**:
Przeliczenie odsetka oznaczonych tekstów na udział tekstów AI z uwzględnieniem fałszywych alarmów i czułości detektora.
_Avoid_: estymator ACC (na plakacie)

**Dolna granica udziału (π_min)**:
Udział tekstów AI przy założeniu, że detektor wykrywa wszystkie teksty AI. Nie może być zawyżona przez nieznaną czułość.

**Szacunek przy czułości z przeróbek (π_gold)**:
Udział tekstów AI przy czułości zmierzonej na przeróbkach. Szacunek warunkowy, nie górna granica.
