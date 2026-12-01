// Plakat A1, pionowo (594 × 841 mm).
//
// Kompilacja (z katalogu repozytorium):
//   typst compile --font-path docs/poster/assets/fonts --ignore-system-fonts --root docs/poster docs/poster/poster.typ docs/poster/poster.pdf
// Font (TeX Gyre Heros, licencja GUST/LPPL) leży w assets/fonts, więc wynik nie zależy od systemu.
// Pełne sprawdzenie (kompilacja, kontrole twarde, podglądy PNG):
//   uv run python docs/poster/check.py
// Zapełnienie pól (bez przerywania kompilacji przy przepełnieniu):
//   typst query --font-path docs/poster/assets/fonts --root docs/poster docs/poster/poster.typ "<slot>" --field value --input measure=1
//
// Zasady, których pilnuje check.py:
// - liczby w tekście pochodzą z numbers.json (N.klucz), generowanego przez src/poster_figures.py;
// - rozmiary pisma tylko ze skali T(...) w design.json, bez literałów w punktach;
// - kolory tylko z design.json;
// - wykresy wstawiane bez skalowania: ich rozmiar ustala design.json/figures_mm.

#let D = json("design.json")
#let N = json("numbers.json")
#let T(name) = D.type_pt.at(name) * 1pt
#let C(name) = rgb(D.colors.at(name))
#let band(name) = D.bands_mm.at(name) * 1mm
#let gap = D.gap_mm * 1mm
#let ink = C("ink")
#let muted = C("muted")
#let accent = C("accent")
#let faint = C("faint")
#let measuring = sys.inputs.at("measure", default: none) != none

#set document(
  title: "Ile polskich serwisów newsowych publikuje masowo teksty AI?",
  author: ("Mikołaj Machalski", "Mikołaj Czachorowski", "Wojciech Makowski", "Jan Szyndlarewicz"),
)
#set page(
  width: D.page_mm.at(0) * 1mm,
  height: D.page_mm.at(1) * 1mm,
  margin: D.margin_mm * 1mm,
  fill: white,
)
#set text(font: D.font, size: T("body"), fill: ink, lang: "pl", region: "pl", hyphenate: false)
#set par(leading: 0.42em, spacing: 0.8em, justify: false)
#set list(marker: move(dy: 0.06em, square(size: 0.42em, fill: muted)), indent: 0mm, body-indent: 5mm, spacing: 0.8em)

// Pole o stałej wysokości. Przepełnienie przerywa kompilację, więc treść nigdy nie nachodzi
// po cichu na sąsiednie pole. W trybie pomiaru zapisuje tylko zapełnienie (metadata <slot>).
#let slot(name, height, body) = layout(size => {
  let need = measure(block(width: size.width, body)).height
  [#metadata((name: name, need_mm: calc.round(need.mm(), digits: 1), have_mm: calc.round(height.mm(), digits: 1))) <slot>]
  if need > height and not measuring {
    panic("przepełnienie pola „" + name + "”: treść potrzebuje " + str(calc.round(need.mm(), digits: 1))
      + " mm, pole ma " + str(calc.round(height.mm(), digits: 1)) + " mm")
  }
  block(width: 100%, height: height, body)
})

#let section(body) = block(below: 6mm, text(size: T("heading"), weight: "bold", body))

// Przedział [a; b]. Uwaga: w znacznikach Typst „#N.klucz;” połyka średnik, stąd funkcja.
#let ci(low, high) = "[" + low + "; " + high + "]"

// ---------------------------------------------------------------------------
// Nagłówek
// ---------------------------------------------------------------------------
#let header = slot("nagłówek", band("header"), {
  // inset: ascenders of the title rise above the cap-height line box; keep them out of the margin
  block(below: 7.5mm, inset: (top: 2.2mm), {
    set par(leading: 0.16em)
    text(size: T("title"), weight: "bold", tracking: -0.01em)[Ile polskich serwisów newsowych publikuje masowo teksty AI?]
  })
  grid(
    columns: (1fr, auto, auto),
    column-gutter: 8mm,
    align: horizon,
    {
      set par(leading: 0.3em)
      text(size: T("lead"), fill: muted)[
        Mikołaj Machalski · Mikołaj Czachorowski · Wojciech Makowski · Jan Szyndlarewicz
      ]
      linebreak()
      text(size: T("small"), fill: muted)[Analiza Mediów Cyfrowych · 2026]
    },
    image("assets/ksi_logo.png", height: 16mm),
    image("assets/pwr_logo.svg", height: 16mm),
  )
})

// ---------------------------------------------------------------------------
// Teza i wynik główny
// ---------------------------------------------------------------------------
#let stat(value, name, note) = block(
  width: 100%,
  inset: (left: 8mm, top: 1mm, bottom: 1mm),
  stroke: (left: 2.2mm + accent),
  stack(
    dir: ttb,
    spacing: 3.5mm,
    text(size: T("stat"), weight: "bold", fill: accent, value),
    text(size: T("lead"), weight: "bold", name),
    text(size: T("small"), fill: muted, note),
  ),
)

// Kolumna kart ma wysokość wykresu głównego. Kolejność czytania: definicje, od których zależy teza,
// dwa serwisy masowe (każda karta wskazuje panel wykresu, z którego pochodzi liczba), na końcu mapa
// odporności dla serwisów, o których mówi plakat. Obie duże liczby to lewe końce wąsów (dolne granice,
// jednostronne 95%), porównywalne z progiem „masowo”.
// Jako pole (slot), żeby przepełnienie kolumny przerywało kompilację, a nie nachodziło na pas niżej.
#let card(value, name, note) = block(
  width: 100%,
  inset: (left: 8mm, top: 1mm, bottom: 1mm),
  stroke: (left: 2.2mm + accent),
  stack(
    dir: ttb,
    spacing: 3mm,
    {
      text(size: T("stat"), weight: "bold", fill: accent, value)
      h(5mm)
      text(size: T("lead"), weight: "bold", name)
    },
    text(size: T("small"), fill: muted, note),
  ),
)

#let cards = slot("karty", D.figures_mm.forest.at(1) * 1mm, stack(
  dir: ttb,
  block(width: 100%, fill: faint, inset: 5mm, {
    set par(spacing: 0.6em)
    set text(size: T("small"))
    [*„Masowo”*: co najmniej #N.mass_share% tekstów serwisu z~lat #box[2023–2025] to teksty AI,
      czyli lewy koniec wąsa za linią przerywaną.]
  }),
  1fr,
  card(
    [≥ #N.zmn_pi_min_low%],
    [zmianynaziemi.pl],
    [teksty AI w~latach #box[2023–2024] (2025: brak danych), przy dowolnej czułości detektora
      (lewy panel, szacunek punktowy #N.zmn_pi_min%).],
  ),
  5mm,
  card(
    [≥ #N.gon_pi_gold_low%],
    [goniec.pl],
    [teksty AI w~latach #box[2023–2025] przy czułości z~przeróbek (prawy panel, szacunek
      ok.~#N.gon_pi_gold%)\; przy dowolnej czułości ≥~#N.gon_pi_min_low%.],
  ),
  1fr,
  block(width: 100%, {
    set par(spacing: 0.4em)
    text(size: T("lead"), weight: "bold")[Czy wynik zależy od naszych decyzji?]
    parbreak()
    text(size: T("lead"), weight: "bold")[#text(fill: accent)[#N.n_s1_mass~z~#N.n_s1] największych
      serwisów (S1)]
    parbreak()
    text(size: T("small"), fill: muted)[jest masowych w~analizie głównej (obwiedziona kolumna)\;
      #N.n_s1_mass_any_variant z~nich tylko w~pojedynczych wariantach.]
  }),
  3mm,
  image("figures/robust.pdf"),
  2mm,
  text(size: T("tiny"), fill: muted)[dł.: osobny próg w~8 klasach długości\; δ: margines dryfu
    z~90. lub 99.~percentyla.],
))

#let hero = slot("teza i wynik", band("hero"), {
  block(below: 5mm, {
    set par(leading: 0.2em)
    text(size: T("thesis"), weight: "bold")[
      Masowe publikowanie tekstów AI widać w~#text(fill: accent)[#N.n_stable~z~#N.n_comparable]~serwisów,
      ale nie w~największych.
    ]
  })
  grid(
    columns: (D.figures_mm.forest.at(0) * 1mm, 1fr),
    column-gutter: 12mm,
    image("figures/forest.pdf"),
    cards,
  )
})

// ---------------------------------------------------------------------------
// Metoda i wybór detektora
// ---------------------------------------------------------------------------
#let step(n, body) = grid(
  columns: (15mm, 1fr),
  column-gutter: 5mm,
  circle(radius: 7.5mm, fill: ink, stroke: none, align(center + horizon, text(
    size: T("lead"),
    weight: "bold",
    fill: white,
    str(n),
  ))),
  body,
)

#let method = slot("metoda", band("middle"), {
  section[Jak mierzymy bez etykiet]
  block(below: 5mm)[
    Mamy #N.n_articles artykułów z~#N.n_sites serwisów (Common Crawl, #box[2020–2025]) i~nie wiemy,
    kto je napisał. Dlatego wnioskujemy o~serwisach, a~nie o~pojedynczych tekstach.
    *„Tekst AI”* to tekst, który detektor (Pangram) ocenia jako generowany przez AI, także mocno
    zredagowany tekst ludzki.
  ]
  stack(
    dir: ttb,
    spacing: 4mm,
    step(1)[*Próg detektora*. Przekracza go #N.fpr% tekstów sprzed ChatGPT (#box[2020–2022]), które
      uznajemy za ludzkie. To FPR, czyli odsetek fałszywych alarmów.],
    step(2)[*Poziom bazowy #emph[b]*: odsetek oznaczonych tekstów serwisu w~latach #box[2020–2022].],
    step(3)[*Nadwyżka #emph[r]~−~#emph[b]* (#emph[r]: odsetek oznaczonych w~latach #box[2023–2025])
      jest sygnałem powyżej marginesu dryfu #N.delta~pp (#N.drift_pctl.~percentyl zmian między
      latami bez AI).],
    step(4)[*Udział tekstów AI* #emph[π]~=~(#emph[r]~−~#emph[b])/(TPR~−~#emph[b]) to poprawka
      #box[Rogana–Gladen]. Czułość TPR, czyli odsetek tekstów AI ponad progiem, przyjmujemy jako
      #N.tpr_bound% (dolna granica) albo #N.tpr% (zmierzona na #N.n_gold przeróbkach).],
  )
})

#let detectors = slot("detektory", band("middle"), {
  section[Wybór detektora zmienia wynik]
  block(below: 6mm)[
    Binoculars i~Fast-DetectGPT na polskim modelu Bielik są na~zbiorze PolEval Śmigiel równie dobre
    jak Pangram (AUC~#box[#N.auc_bielik_smigiel_min–#N.auc_bielik_smigiel_max] wobec~#N.auc_pangram_smigiel),
    ale nie odróżniają przeróbek GPT od oryginałów
    (AUC~#box[#N.auc_bielik_gold_min–#N.auc_bielik_gold_max]\; Pangram~#N.auc_pangram_gold).
  ]
  image("figures/auc.pdf")
  text(weight: "bold")[Detektor wybrany tylko według Śmigiela pokazałby, że wzrostu prawie nie ma.
    Trzeba go sprawdzać w~badanej dziedzinie.]
})

// ---------------------------------------------------------------------------
// Cała próba, ograniczenia, materiały
// ---------------------------------------------------------------------------
#let pooled = slot("cała próba", band("bottom"), {
  section[W całej próbie celowej]
  grid(
    columns: (1fr, D.figures_mm.yearly.at(0) * 1mm),
    column-gutter: 8mm,
    {
      text(size: T("small"), fill: muted)[Udział tekstów AI #box[2023–2025], dolna granica
        (krok~4, #N.ci_level%~CI):]
      v(0mm)
      text(size: T("heading"), weight: "bold", fill: accent)[#N.all_pi_min%]
      linebreak()
      text(size: T("small"))[cała próba #ci(N.all_pi_min_low, N.all_pi_min_high)]
      v(0mm)
      text(size: T("heading"), weight: "bold", fill: accent)[#N.s1_pi_min%]
      linebreak()
      text(size: T("small"))[największe (S1) #ci(N.s1_pi_min_low, N.s1_pi_min_high)]
    },
    image("figures/yearly.pdf"),
  )
})

#let limits = slot("ograniczenia", band("bottom"), {
  section[Ograniczenia]
  set text(size: T("small"))
  list(
    [Czułość znamy tylko dla przeróbek jednego modelu, a~w~danych jest inna.],
    [Korelacja, nie przyczynowość: wzrost zbiega się z~pojawieniem się ChatGPT. Nie mamy ręcznej
      oceny tekstów ani deklaracji redakcji.],
    [Próba celowa, bez uogólnień na~polskie~media.],
  )
})

#let links = slot("materiały", band("bottom"), {
  set align(center)
  image("assets/qr_repo.svg", width: 40mm)
  v(2mm)
  text(size: T("tiny"), fill: muted)[kod, dane, preprint]
  v(4mm)
  text(size: T("tiny"), fill: muted)[Plakat stworzony z~pomocą AI]
})

// ---------------------------------------------------------------------------
// Składanie
// ---------------------------------------------------------------------------
#grid(
  columns: 1fr,
  rows: (band("header"), band("hero"), band("middle"), band("bottom")),
  row-gutter: gap,
  header,
  hero,
  grid(columns: (1fr, 1fr), column-gutter: 16mm, method, detectors),
  grid(
    columns: (D.figures_mm.yearly.at(0) * 1mm + 105mm, 1fr, 75mm),
    column-gutter: (12mm, 9mm),
    pooled, limits, links,
  ),
)
