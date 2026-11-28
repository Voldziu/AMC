// Plakat A1, pionowo (594 × 841 mm).
//
// Kompilacja (z katalogu repozytorium):
//   typst compile --root docs/poster docs/poster/poster.typ docs/poster/poster.pdf
// Pełne sprawdzenie (kompilacja, kontrole twarde, podglądy PNG):
//   uv run python docs/poster/check.py
// Zapełnienie pól (bez przerywania kompilacji przy przepełnieniu):
//   typst query --root docs/poster docs/poster/poster.typ "<slot>" --field value --input measure=1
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
#set list(marker: move(dy: 0.06em, square(size: 0.42em, fill: accent)), indent: 0mm, body-indent: 5mm, spacing: 0.8em)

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
  block(below: 7mm, inset: (top: 2.2mm), {
    set par(leading: 0.16em)
    text(size: T("title"), weight: "bold", tracking: -0.01em)[Ile polskich serwisów newsowych publikuje masowo teksty AI?]
  })
  grid(
    columns: (1fr, auto, auto),
    column-gutter: 8mm,
    align: horizon,
    text(size: T("lead"), fill: muted)[
      Mikołaj Machalski · Mikołaj Czachorowski · Wojciech Makowski · Jan Szyndlarewicz
    ],
    image("assets/ksi_logo.png", height: 13mm),
    image("assets/pwr_logo.svg", height: 13mm),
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

// Kolumna kart ma wysokość wykresu głównego: karty 1–2 i zdanie o wariantach u góry, ramka definicji
// kończy się na dole wykresu, karta „0 z 11” stoi pośrodku wolnego miejsca. Jako pole (slot), żeby
// przepełnienie kolumny przerywało kompilację, a nie nachodziło po cichu na pas niżej.
#let cards = slot("karty", D.figures_mm.hero.at(1) * 1mm, stack(
  dir: ttb,
  stat(
    [≥ #N.zmn_pi_min_low%],
    [zmianynaziemi.pl],
    [artykułów z~lat #box[2023–2024] (z~2025~r. brak danych) to teksty AI. To dolna granica przy dowolnej
      czułości detektora, o~ile bez AI poziom bazowy serwisu by się nie zmienił.],
  ),
  9mm,
  stat(
    [≈ #N.gon_pi_gold%],
    [goniec.pl],
    [artykułów z~lat #box[2023–2025] to teksty AI przy czułości zmierzonej na przeróbkach (szacunek
      warunkowy); przy tej czułości co najmniej #N.gon_pi_gold_low%.],
  ),
  4mm,
  block(inset: (left: 8mm), text(size: T("small"), fill: muted)[
    Oba serwisy są masowe we wszystkich #N.n_variants wariantach analizy (próg detektora, długość tekstu,
    margines dryfu, definicja „masowo”).
  ]),
  1fr,
  stat(
    [#N.n_s1_mass~z~#N.n_s1],
    [największych serwisów (S1)],
    [jest masowych w~analizie głównej; #N.n_s1_mass_any_variant z~nich są masowe tylko w~pojedynczych
      wariantach.],
  ),
  1fr,
  block(width: 100%, fill: faint, inset: 6mm, {
    set text(size: T("small"))
    [*„Tekst AI”*: tekst, który detektor Pangram ocenia jako generowany przez AI; może to być też tekst
      ludzki mocno zredagowany przez AI. To ocena statystyczna, nie dowód autorstwa ani ocena redakcji.]
    parbreak()
    [*„Masowo”*: udział tekstów AI po poprawce (krok~4) co najmniej #N.mass_share% w~latach
      #box[2023–2025].]
  }),
))

#let hero = slot("teza i wynik", band("hero"), {
  block(below: 6mm, {
    set par(leading: 0.2em)
    text(size: T("thesis"), weight: "bold")[
      Masowe publikowanie tekstów AI widać w~#text(fill: accent)[#N.n_stable~z~#N.n_comparable]~serwisów,
      ale nie w~największych.
    ]
  })
  grid(
    columns: (D.figures_mm.hero.at(0) * 1mm, 1fr),
    column-gutter: 12mm,
    image("figures/hero.pdf"),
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
  block(below: 4mm)[
    #N.n_articles artykułów z~#N.n_sites serwisów (Common Crawl, #box[2020–2025]), bez informacji, kto je
    napisał. Mierzymy więc nadwyżkę w~całym serwisie, nie pojedyncze teksty.
  ]
  stack(
    dir: ttb,
    spacing: 5mm,
    step(1)[*Próg.* Przekracza go #N.fpr% tekstów sprzed ChatGPT (#box[2020–2022]), które uznajemy za
      ludzkie. To FPR: odsetek tekstów ludzkich błędnie oznaczonych jako AI.],
    step(2)[*Poziom bazowy $b$.* Odsetek oznaczonych tekstów serwisu w~latach #box[2020–2022], czyli jego
      fałszywe alarmy.],
    step(3)[*Nadwyżka $r - b$*, gdzie $r$ to odsetek oznaczonych w~latach #box[2023–2025]. Liczy się ponad
      margines dryfu #N.delta~pp: #N.drift_pctl.~percentyl zmian między latami bez AI.],
    step(4)[*Udział tekstów AI* $pi = (r - b) \/ ("TPR" - b)$. Czułość TPR to odsetek tekstów AI, które
      detektor rozpoznaje. Poprawka Rogana–Gladena przelicza nadwyżkę na udział, korygując o~fałszywe
      alarmy i~czułość. Dolna granica: TPR~=~#N.tpr_bound%. Szacunek warunkowy: TPR~=~#N.tpr%
      z~#N.n_gold przeróbek przez #box[GPT-4.1-mini].],
  )
})

#let detectors = slot("detektory", band("middle"), {
  section[Wybór detektora zmienia wynik]
  block(below: 6mm)[
    Binoculars i~Fast-DetectGPT na polskim modelu Bielik są na zbiorze PolEval Śmigiel równie dobre jak
    Pangram (AUC~#box[#N.auc_bielik_smigiel_min–#N.auc_bielik_smigiel_max]), ale nie odróżniają
    przeróbek GPT od oryginałów (AUC~#box[#N.auc_bielik_gold_min–#N.auc_bielik_gold_max]).
  ]
  image("figures/auc.pdf")
  v(6mm)
  text(weight: "bold")[Detektor trzeba sprawdzić na tekstach z~badanej dziedziny: wybrany tylko na
    podstawie Śmigiela pokazałby, że wzrostu prawie nie ma.]
})

// ---------------------------------------------------------------------------
// Cała próba, ograniczenia, materiały
// ---------------------------------------------------------------------------
#let pooled = slot("cała próba", band("bottom"), {
  section[W całej próbie]
  grid(
    columns: (1fr, D.figures_mm.yearly.at(0) * 1mm),
    column-gutter: 8mm,
    {
      set par(leading: 0.3em)
      text(size: T("small"), fill: muted)[Dolna granica udziału tekstów AI w~latach #box[2023–2025]
        (#N.ci_level%~CI):]
      v(3mm)
      text(size: T("heading"), weight: "bold")[#N.all_pi_min%]
      linebreak()
      text(size: T("small"))[cała próba #ci(N.all_pi_min_low, N.all_pi_min_high)]
      v(3mm)
      text(size: T("heading"), weight: "bold")[#N.s1_pi_min%]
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
    [Czułość znamy tylko dla przeróbek jednego modelu (#box[GPT-4.1-mini]).],
    [Korelacja w~czasie, nie dowód: ten sam wzrost dałaby też zmiana szablonu lub działu strony.],
    [Próba celowa: wyników nie uogólniamy na polskie media.],
  )
  v(5mm)
  text(size: T("tiny"), fill: muted)[Plakat przygotowano z~pomocą asystenta AI (Claude); treść zredagował zespół.]
})

#let links = slot("materiały", band("bottom"), {
  set align(center)
  image("assets/qr_repo.svg", width: 40mm)
  v(2mm)
  text(size: T("tiny"), fill: muted)[kod, dane, preprint]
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
    columns: (D.figures_mm.yearly.at(0) * 1mm + 105mm, 1fr, 48mm),
    column-gutter: 12mm,
    pooled, limits, links,
  ),
)
