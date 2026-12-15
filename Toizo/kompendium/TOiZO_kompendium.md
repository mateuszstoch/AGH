# TOiZO — kompendium wiedzy (teoria obliczeń, AGH, rok 2026/27)

Ten plik jest bazą wiedzy do sprawdzania rozwiązań zadań z TOiZO. Zawiera:

- **Część A — notatki z wykładów 1–6** w notacji prowadzącego (spisane z nagrań i zdjęć tablicy).
- **Część B — wszystkie zadania z ćwiczeń 1–7** (lista ćwiczeń + zestaw z 2 grudnia + zadania, które pojawiły się tylko na tablicy), z rozwiązaniami, komentarzami i poprawkami błędów z tablicy.

## Zasady korzystania (ważne przy sprawdzaniu)

- **Wykład jest najważniejszym źródłem.** Definicje, oznaczenia i konwencje bierz z części A (zwłaszcza „Ściąga: notacja i konwencje z wykładu”). Nie porównuj ich z innymi podręcznikami ani „typowymi” definicjami i nie poprawiaj na inne. Oceniaj rozwiązania według zapisu z wykładu.
- Zakres kolokwium 1: materiał do końca hierarchii arytmetycznej (wykład 6) włącznie. Złożoność Kołmogorowa nie jest na żadnym kolokwium.
- Zadania oznaczone **_(z tablicy)_** mają rozwiązanie sprawdzone ze zdjęć tablicy; błędy tablicy są opisane w ramkach **[Poprawka względem tablicy]** / **[Poprawka względem notatek]**.
- Zadania oznaczone **_(opracowane)_** (głównie ćwiczenia 5–7, złożoność) nie miały zdjęć tablicy — rozwiązanie jest poprawne, ale nie zweryfikowane z tym, co pokazał prowadzący; złożoność nie była jeszcze na wykładzie.
- Ramki **[Z wykładu]** przy zadaniach wskazują, co z wykładu dotyczy danego zadania.
- Rozwiązanie studenta **inne niż w kompendium nie jest automatycznie błędne** — liczy się poprawność i zgodność z konwencjami z wykładu.
- Wzory są w LaTeX (`$...$`, `$$...$$`). Tabele przejść MT: wiersz = stan, kolumna = symbol, komórka = „nowy symbol, nowy stan, ruch”.

---

# Część A — notatki z wykładów

Teoria obliczeń i złożoności · wykłady 1–6

## TOiZO: notatki z wykładów

Definicje, twierdzenia i szkice dowodów w notacji prowadzącego, spisane z nagrań i zdjęć tablicy. Przy każdej części jest ramka „W zadaniach”, która mówi, gdzie dany fakt się przydaje, i link do opracowania zadań.

### Zasady zaliczenia z wykładu 1 i 4

**[Punkty]**

- **2 kolokwia × 6 pkt.** Każde: 2 zadania (0 / 1 / 2 pkt) + 4 pytania testowe jednokrotnego wyboru po 0,5 pkt.
- **Zaliczenie od 6 pkt** łącznie (5,5 to nie 6, progu nie obniżają).
- **Plusy na ćwiczeniach:** max 4, max 1 na zajęcia, plus = 0,5 pkt. Liczą się do zaliczenia.

**[Co z tego wynika]**

- Kolokwium 1: teoria obliczeń, materiał do końca hierarchii arytmetycznej (wykład 6) włącznie, 1,5 godziny, w terminie wykładu, dopiero gdy wszystkie grupy przerobią odpowiednie ćwiczenia. Hierarchia arytmetyczna często bywa na kolokwiach. Kolokwium 2: złożoność.
- Prowadzący: typowo z testu wychodzi ok. 1,5 pkt, więc **trzeba rozwiązywać zadania**.
- 2 pkt za zadanie = poprawne lub prawie. 1 pkt jest uznaniowy (część rozwiązania albo sensowne rozumowanie).

Literatura: podstawowy Sipser, „Wprowadzenie do teorii obliczeń”. Dalej: Papadimitriou „Złożoność obliczeniowa” (trudniejszy), Garey–Johnson „Computers and Intractability” (NP-zupełność), Kościelski „Teoria obliczeń” (bardzo formalny), Arora–Barak (nowoczesny).

### Wykład 1 problemy decyzyjne, języki, definicja MT

Przedmiot jest o **problemach**, nie o algorytmach: jak je klasyfikować i gdzie są granice obliczalności. Argument licznościowy: programów jest przeliczalnie wiele (tyle co $\mathbb N$), problemów nieprzeliczalnie wiele (tyle co podzbiorów $\mathbb N$), więc problemy nierozwiązywalne muszą istnieć. Turing wskazał konkretny i naturalny: problem stopu.

  _(W1 · 27:30–44:00)_

#### Problemy decyzyjne

**[Definicja]**

$$\Pi=(D_\Pi,\ Y_\Pi),\qquad Y_\Pi\subseteq D_\Pi$$

$D_\Pi$ to zbiór egzemplarzy (wejść), $Y_\Pi$ to egzemplarze z odpowiedzią „tak”. Zapisujemy: **Problem** $\Pi$. **Dane:** $x\in D_\Pi$. **Pytanie:** czy $x\in Y_\Pi$? Przykład: Tree = (grafy nieskierowane, spójne grafy acykliczne).

Obok decyzyjnych są problemy **funkcyjne**: poszukiwawcze (znajdź $x$ z $P(x)$) i optymalizacyjne (min/max $f$). Przedmiot zajmuje się wyłącznie decyzyjnymi, a przykład Factoring pokazuje, że zwykle niewiele tracimy.

**[Przykład: Factoring ⇔ Factoring-Dec]**

**Factoring.** Dane $n$; znajdź rozkład na czynniki pierwsze. **Factoring-Dec.** Dane $n,k$; czy $n$ ma nietrywialny czynnik $\le k$?

**▸ Dlaczego są równoważne**

- **Factoring ⇒ Dec:** rozłóż $n$, sprawdź, czy któryś czynnik $\le k$.
- **Dec ⇒ Factoring:** wyszukiwaniem binarnym po $k$ znajdź najmniejszy nietrywialny czynnik (jest pierwszy, bo inaczej byłby mniejszy), podziel $n$ przez niego, powtórz.
- **Dlaczego binarnie, a nie po kolei $k=2,3,\dots$?** Rozmiar wejścia to $\Theta(\log n)$ bitów. Przegląd liniowy to $\sim n$ zapytań, czyli *wykładniczo* wiele względem rozmiaru wejścia. Binarnie: $O(\log n)$ zapytań na czynnik, razem wielomianowo.

**[Kiedy wersja decyzyjna nie wystarcza]**

Gdy odpowiedź jest zawsze „tak”, a trudne jest znalezienie świadka (zasada szufladkowa przy zbiorze danym niejawnie, równowaga Nasha) albo gdy chcemy *liczyć* rozwiązania (liczba skojarzeń w grafie dwudzielnym: decyzja łatwa, zliczanie trudne).

**[W zadaniach]**

Ten sam schemat „decyzja ⇒ szukanie” jest w ćw. 7 zad. 2 (SubsetSum) i ćw. 7 zad. 1 (samoredukowalność SAT). „Zawsze tak, szukanie trudne” to dokładnie EqualSubsets.

  _(W1 · 45:00–76:00)_

#### Języki formalne i kodowanie obiektów

**[Definicje]**

**Alfabet $\Sigma$**
Skończony, **niepusty** zbiór symboli. Alfabet unarny $\{1\}$ to przypadek specjalny (nie da się w nim pisać pozycyjnie), zwykle zakładamy $|\Sigma|\ge2$.

**Słowo, język**
Słowo: skończony ciąg symboli, może być puste ($\varepsilon$). Język: dowolny zbiór słów, może być nieskończony. $\Sigma^*$ to wszystkie słowa nad $\Sigma$. Przykłady: $\{0^n1^n\mid n\in\mathbb N\}$; $\{1^p\mid p\text{ pierwsza}\}$ (test pierwszości w zapisie unarnym: `11` należy, `01` nie).

**Operacje**
$L_1\cup L_2$, $L_1\cap L_2$, konkatenacja $L_1L_2=\{xy\mid x\in L_1,\ y\in L_2\}$, $L^2=LL$, gwiazdka Kleene’ego
$$L^*=\{\varepsilon\}\cup L\cup L^2\cup L^3\cup\dots$$
 czyli sklejenia dowolnej liczby słów z $L$.

**Kodowanie $\langle x\rangle$**
Napis jednoznacznie i efektywnie kodujący obiekt $x$: liczba binarnie (nie unarnie), para $\langle x\rangle\#\langle y\rangle$, graf jako macierz sąsiedztwa lub lista krawędzi (obie równie dobre).

**Języki = problemy decyzyjne.** Każdy język $L$ daje problem „czy $x\in L$?”. W drugą stronę: każdy **sensowny** problem decyzyjny definiuje język. To nie twierdzenie, tylko założenie (prowadzący: „pewnie nawet nie do końca prawdziwe”): mamy funkcję kodującą, a „sensowny” znaczy właśnie, że taka funkcja istnieje. Wtedy problem $\Pi$ daje język
$$L_\Pi=\{\langle x\rangle\mid x\in Y_\Pi\}.$$
 Dlatego dalej mówimy tylko o językach.

Bez $\#$ w alfabecie każdy bit liczby zapisujemy jako parę (bit, znacznik), gdzie znacznik **0 = „to jeszcze nie ostatni bit”**, a **1 = „ostatni bit”**. Przykład z tablicy: $\langle3\rangle=10\,11$, $\langle2\rangle=10\,01$, $\langle3,2\rangle=10111001$. Takie szczegóły wrócą przy złożoności Kołmogorowa (ok. wykład 7). $0\in\mathbb N$ — zwykle tak, ale prowadzący „nigdy nie będzie się czepiał”.

  _(W1 · 76:00–90:00)_

#### Maszyna Turinga i konfiguracja

Intuicja Turinga: matematyk ma **kartkę** (jednowymiarowa taśma w kratkę), **ołówek i gumkę** (głowica czytająco-pisząca), wie, **na jakim etapie** jest (stan), i zna **procedurę** (funkcja $\delta$: widząc $s$ w stanie $q$, napisz $s'$, przejdź do $q'$, przesuń się o jedno pole).

**[Definicja (notacja prowadzącego)]**

$$M=(\Sigma,\ \Gamma,\ Q,\ \delta,\ q_s,\ q_Y,\ q_N,\ \square)$$

- $\Sigma$ alfabet wejściowy, $\square\notin\Sigma$; $\Gamma$ alfabet roboczy, $\square\in\Gamma$, $\Sigma\subseteq\Gamma$;
- $Q$ **skończony** zbiór stanów; $q_s$ startowy, $q_Y$ akceptujący, $q_N$ odrzucający, wszystkie w $Q$;
-
$$\delta:\ (\Gamma\times Q)\ \longrightarrow\ (\Gamma\times Q\times\{\leftarrow,\rightarrow\})$$
 — argumenty w kolejności **(symbol, stan)**.

**[Konfiguracja]**

Dowolny napis $\alpha q\beta$, gdzie $\alpha,\beta\in\Gamma^*$, $|\beta|\ge1$, $q\in Q$; za $\beta$ jest nieskończenie wiele $\square$. *Słownie:* $\alpha$ to taśma przed głowicą, $q$ to stan, głowica patrzy na **pierwszy symbol $\beta$**. To „zdjęcie” obliczenia w jednej chwili.

**[Pułapka: skończone Q]**

Stan to jak linijka programu. Nie wolno trzymać w stanie nieograniczonego licznika ani pozycji na taśmie. W stanie można trzymać tylko informację z góry ograniczoną stałą (np. zapamiętany symbol, przeniesienie, licznik do $k+1$).

**[W zadaniach]**

Na wykładzie taśma jest **nieskończona w jedną stronę**, na ćwiczeniach wygodniej w obie. Równoważność „powiemy na wykładzie, pokażemy na ćwiczeniach”: ćw. 2 zad. 2. Skończone $Q$ to powód, dla którego licznik nawiasów w ćw. 1 zad. 2 musi być na taśmie.

### Wykład 2 obliczenie, akceptacja, klasy R / RE / coRE, maszyny wielotaśmowe

  _(W2 · 2:04–16:30)_

#### Krok obliczenia $\vdash_M$ i obliczenie $\vdash_M^*$

**[Relacja następstwa konfiguracji]**

Dla $a,b\in\Gamma$, $\alpha,\beta\in\Gamma^*$, $q\in Q$:

$$\begin{aligned} &\delta(b,q)=(c,q',\leftarrow): && \alpha\,a\,q\,b\,\beta\ \vdash_M\ \alpha\,q'\,a\,c\,\beta\\[3pt] &\delta(b,q)=(c,q',\rightarrow): && \alpha\,q\,b\,\beta\ \vdash_M\ \alpha\,c\,q'\,\beta\,\square\\[3pt] &\delta(b,q)=(c,q',\leftarrow),\ \text{lewy brzeg}: && \varepsilon\,q\,b\,\beta\ \vdash_M\ \varepsilon\,q'\,c\,\beta\,\square \end{aligned}$$

*Słownie:* jeden krok MT. Trzeci przypadek: na skrajnie lewej komórce ruch w lewo **zapisuje symbol i zmienia stan, ale głowica stoi** („ciche ignorowanie błędu”). Dopisane $\square$ (poprawka zgłoszona przez studenta) jest istotne przy ruchu w prawo, gdy $\beta=\varepsilon$: pilnuje warunku $|\beta|\ge1$. Na lewym brzegu prowadzący też je dopisał, choć tam $|c\beta|\ge1$ i tak zachodzi. Prowadzący uznał to za technikalia.

**[Obliczenie w wielu krokach]**

$\alpha q\beta\vdash_M^* xq'y$, jeśli istnieje ciąg konfiguracji $\alpha_0q_0\beta_0,\dots,\alpha_tq_t\beta_t$ od pierwszej do drugiej, w którym każda następna wynika z poprzedniej jednym krokiem ($t=0$ dozwolone).

Uwagi: $\varepsilon\ne\square$ (słowo puste ma długość 0, blank to symbol). Zamiast konwencji „głowica stoi na brzegu” można by przechodzić do $q_N$; model byłby równoważny. Maszyna i tak umie wykryć lewy brzeg albo go sobie oznaczyć.

  _(W2 · 16:30–28:50)_

#### Akceptowanie i rozstrzyganie

**[Słowo]**

$M$ **akceptuje** (odrzuca) $x\in\Sigma^*$, jeśli
$$q_s\,x\ \vdash_M^*\ \alpha\,q_Y\,\beta\quad(\text{odp. } \alpha\,q_N\,\beta),\qquad \alpha\in\Gamma^*,\ \beta\in\Gamma^+.$$
 Gdy ani jedno, ani drugie: **działa w nieskończoność**.

Terminologia: dojście do $q_N$ to „odrzuca wprost”, działanie w nieskończoność to „odrzuca przez działanie w nieskończoność”. Samo „odrzuca” zwykle obejmuje oba przypadki.

**[Język]**

- $M$ **akceptuje** $L$, jeśli $M$ akceptuje $x$ $\iff x\in L$. Słowa spoza $L$ mogą być odrzucone wprost *albo* zawiesić maszynę. Oznaczenie: $L(M)$.
- $M$ **rozstrzyga** $L$, jeśli akceptuje $L$ i **zatrzymuje się na każdym** $x\in\Sigma^*$.

**[W zadaniach]**

Akceptacja = „kiedykolwiek osiąga $q_Y$”: nie trzeba czyścić taśmy ani ustawiać głowicy. Gdy zadanie mówi „rozstrzyga”, słowa spoza języka trzeba odrzucić **wprost** (żadnych pętli).

  _(W2 · 27:50–43:44)_

#### Klasy R, RE, coRE i teza Churcha–Turinga

**[Klasy]**

$$\begin{aligned} \mathrm{RE}&=\{L\subseteq\Sigma^*\mid (\exists\,\text{MT } M)\,[\,L(M)=L\,]\}\\ \mathrm{R}&=\{L\subseteq\Sigma^*\mid (\exists\,\text{MT } M)\,[\,M\text{ rozstrzyga } L\,]\}\\ \mathrm{coRE}&=\{\overline{L}\mid L\in\mathrm{RE}\} \end{aligned}$$

$\mathrm{coRE}$ to **zbiór dopełnień** języków z RE, a nie dopełnienie klasy RE. Ogólnie „co-X” = dopełnienia języków z X (pytanie tak/nie zamienione na nie/tak).

Rysunek z tablicy: dwa zachodzące owale RE i coRE, w części wspólnej R. Prowadzący zaznaczył, że to na razie „na wiarę” i nieprecyzyjnie; doprecyzowanie ($\mathrm{R}=\mathrm{RE}\cap\mathrm{coRE}$) przyszło na wykładzie 3 i ćwiczeniach.

**[Teza Churcha–Turinga]**

Pojęcie maszyny Turinga jest równoważne **intuicyjnemu pojęciu algorytmu**. Nie da się jej udowodnić (intuicja nie jest obiektem matematycznym). Przyjmujemy ją, bo wszystkie proponowane modele obliczeń okazały się równoważne MT.

  _(W2 · 43:44–88:00)_

#### Rozszerzenia MT: maszyna k-taśmowa jest równoważna jednotaśmowej

**[Maszyna k-taśmowa]**

Jeden stan, $k$ taśm, $k$ niezależnych głowic, które mogą też stać ($\cdot$):

$$\delta:\ (\Gamma^k\times Q)\ \longrightarrow\ (\Gamma^k\times Q\times\{\leftarrow,\rightarrow,\cdot\}^k)$$

Konwencja startu: wejście na **pierwszej** taśmie, pozostałe puste, wszystkie głowice na początku. Jednotaśmowa MT nie ma ruchu „stój”, bo jest zbędny.

**[Twierdzenie]**

$L$ jest akceptowany przez maszynę $k$-taśmową $\iff$ $L$ jest akceptowany przez jednotaśmową MT. (Maszyny wielotaśmowe bywają szybsze, ale klasa języków jest ta sama.)

**▸ Dowód: schemat symulacji w trzech krokach**

(⇐) oczywiste: nie używamy pozostałych taśm. (⇒) symulacja. Prowadzący podkreśla, że **ten sam schemat stosujemy przy każdej symulacji**:

**i**

**Reprezentacja konfiguracji.** Taśma $M'$: `# taśma 1 # taśma 2 # … # taśma k #`. Prim $s'$ zaznacza pozycję głowicy danej taśmy (numer taśmy wynika z liczby minionych $\#$). Stan $M$ trzymamy w stanie $M'$. $\Gamma'=\Gamma\cup\{\#,\boxdot\}\cup\{s'\mid s\in\Gamma\}$.

**ii**

**Jeden krok.** Przejdź od pierwszego do ostatniego $\#$, zapamiętując w stanie podglądane symbole (krotka z $\Gamma^k$ i licznik $\le k+1$, obie rzeczy ograniczone stałą). Znając $\delta$, wróć, na każdej taśmie zapisz nowy symbol i przesuń prim. Gdy przy ruchu w prawo zabraknie miejsca (trafiamy na $\#$), **rozsuń** resztę taśmy o 1 pole i wstaw puste pole. Prowadzący: tu wystarczy zwykły $\square$, ale w wielu symulacjach wygodny jest „sztuczny blank” $\boxdot$, który odróżnia puste pole w środku od końca taśmy (używamy go w konwersji wejścia).

**iii**

**Konwersja wejścia.** Z `x₁…xₙ` zrób `# x₁' … xₙ # ⊡' # ⊡' #` i wróć na pierwszy $\#$.

Jeden stan akceptujący i jeden odrzucający także w maszynie symulującej: gdy symulowana dojdzie do $q_Y$, wchodzimy w nasze $q_Y$.

**[Na kolokwium]**

Prowadzący: przy symulacjach **nie trzeba** formalnie wypisywać $\Gamma'$ ani tabel przejść. Wystarczy, żeby z opisu było jasne, że **alfabet jest skończony** (np. $\Gamma\cup\{\#\}\cup\{s'\}$), a w stanie trzymamy tylko informację ograniczoną stałą (licznik $\#$, krotkę z $\Gamma^k$; **nie** pozycję na taśmie). Opis ma pokazać: (i) reprezentację konfiguracji, (ii) wykonanie kroku, (iii) przerobienie wejścia.

**[W zadaniach]**

Tego schematu wymaga ćw. 2 zad. 2 (taśma w obie strony), zad. 3 (2D) i skok na początek. Na W3 prowadzący sam korzysta z tego, że maszyny wielotaśmowe da się symulować, więc w zadaniach też można zbudować maszynę wielotaśmową i powołać się na to twierdzenie.

Dygresja z końca wykładu: twierdzenie o liniowym przyspieszeniu. Kodując bloki komórek jednym symbolem większego alfabetu, można przyspieszyć obliczenie o stały czynnik (o ile czas jest ponadliniowy). Pętla na ograniczonym fragmencie taśmy jest wykrywalna, bo konfiguracji jest tam skończenie wiele.

### Wykład 3 enumeratory, domknięcia, maszyna uniwersalna, H ∉ R, diagonalizacja

  _(W3 · 2:09–25:30)_

#### Enumerator (maszyna z drukarką)

**[Definicja prowadzącego]**

Enumerator $E$ to zwykła maszyna 2-taśmowa (taśma robocza + **taśma drukarki**), uruchamiana na **pustym wejściu**, przy czym:

- nie ma stanu akceptującego ani odrzucającego, ma za to **stan wyliczenia $q_E$**;
- na taśmie drukarki wolno tylko zapisywać symbole z $\Sigma$ (bez blanka) lub nie przesuwać głowicy;
- gdy $E$ wchodzi w $q_E$, słowo z drukarki zostaje **wyliczone**, a drukarka jest czyszczona (głowica wraca na początek).

$L(E)$ = zbiór słów wyliczonych. Powtórzenia są dozwolone. Dla języka skończonego enumerator może powtarzać słowa albo działać dalej, nigdy nie wchodząc w $q_E$.

**[Twierdzenie]**

$L\in\mathrm{RE}\iff$ istnieje enumerator $E$ z $L(E)=L$.

**▸ Dowód**

**(⇐)** `M(x): dla y wyliczanego przez E(): jeśli x = y: akceptuj`. Jeśli $x\in L(E)$, kiedyś je zobaczymy; jeśli nie, czekamy w nieskończoność, co w RE wolno.

**(⇒)** Naiwnie `for x ∈ Σ*: if M(x) akceptuje: enumerate x` jest **błędne**: `if` może się zawiesić na jednym słowie i nigdy nie pójdziemy dalej. Poprawnie, **dovetailing** (rosnące kwadraty: długość słowa × liczba kroków):

```
E():
    dla k = 1, 2, 3, …:
        dla x ∈ Σ≤k:
            jeśli M(x) akceptuje w ≤ k krokach:  enumerate x
```

Jeśli $M$ akceptuje $y$ w $t$ krokach, to dla $k\ge\max(|y|,t)$ słowo zostanie wyliczone. Wyliczamy tylko słowa, dla których mamy „w ręku dowód” akceptacji.

**[Twierdzenie (dowód na ćwiczeniach)]**

$L\in\mathrm{R}\iff$ istnieje enumerator wyliczający $L$ w kolejności **niemalejących** długości (po słowie długości 7 nie wolno już wyliczyć słowa długości 6; powtórzenia wolno).

**[W zadaniach]**

To jest dokładnie ćw. 3 zad. 1, a dovetailing wraca w redukcjach i enumeratorze z wycofywaniem (tam „wycofanie” to rozszerzenie tej definicji). Język skończony trzeba w dowodach traktować osobno, bo enumerator może po ostatnim słowie „zamilknąć”.

  _(W3 · 25:30–29:30)_

#### Domknięcia klas i $\mathrm{R}=\mathrm{RE}\cap\mathrm{coRE}$

**[Domknięcia]**

$A,B\in\mathrm{RE}\Rightarrow A\cup B,\ A\cap B,\ AB,\ A^*\in\mathrm{RE}$. To samo dla $\mathrm{R}$ i $\mathrm{coRE}$. **Tylko $\mathrm{R}$** jest zamknięta na dopełnienie: zamieniamy $q_Y$ z $q_N$, co działa, bo maszyna rozstrzygająca zawsze się zatrzymuje.

**[Twierdzenie]**

$\mathrm{R}=\mathrm{RE}\cap\mathrm{coRE}$. Kluczowe: jeśli $L,\overline L\in\mathrm{RE}$, to uruchamiamy obie maszyny naprzemiennie krok po kroku; na każdym słowie dokładnie jedna kiedyś zaakceptuje, więc zawsze się zatrzymamy z poprawną odpowiedzią.

**[W zadaniach]**

Dla $\cup$ w RE maszyny trzeba przeplatać (pierwsza może się zawiesić), dla $\cap$ wystarczy po kolei: ćw. 1 zad. 6–7. Dowód $\mathrm{R}=\mathrm{RE}\cap\mathrm{coRE}$: dodatkowe.

  _(W3 · 31:00–58:00)_

#### Kodowanie maszyn, maszyna uniwersalna, liczenie języków

**[Kod maszyny ($\Sigma=\{0,1,\#\}$)]**

- $\langle\Gamma\rangle=\mathrm{bin}(|\Gamma|)$, $\langle Q\rangle=\mathrm{bin}(|Q|)$, stany to $0,\dots,|Q|-1$ z konwencją $q_s=0,\ q_Y=1,\ q_N=2$;
- przejście $\langle\delta(q,a)\rangle=\#\langle q\rangle\#\langle a\rangle\#\langle q'\rangle\#\langle b\rangle\#\langle m\rangle$, ruch $\leftarrow=0,\ \rightarrow=1$;
- symbole numerujemy $0,\dots,|\Gamma|-1$: najpierw symbole z $\Sigma$ (tu 0, 1, 2), $\square$ ma numer najwyższy; $\langle\delta\rangle=\#\langle\delta(0,a)\rangle\#\dots\#\langle\delta(|Q|-1,z)\rangle$ (sklejone kody wszystkich przejść);
- $\langle M\rangle=\langle\Gamma\rangle\#\langle Q\rangle\#\langle\delta\rangle\#\#$. Liczy się tylko, *ile* jest symboli i stanów i który symbol jest blankiem, a nie jak się nazywają.
- Przy kodowaniu prowadzący zapisuje $\delta(q,a)=(q',b,m)$, czyli najpierw stan, potem symbol, w odwrotnej kolejności niż w definicji z W1. Treść jest ta sama.

**[Uniwersalna maszyna Turinga]**

Maszyna, która dla wejścia $\langle M,x\rangle$ symuluje obliczenie $M(x)$. Model komputera z programem w pamięci (interpreter), w odróżnieniu od maszyny z „wkompilowanym” kodem $M$.

**[Obserwacje]**

1. Maszyn Turinga jest tyle co liczb naturalnych (kod to skończony napis; napisy niebędące poprawnym kodem traktujemy jako kod ustalonej trywialnej maszyny).
2. Języków jest tyle co podzbiorów $\mathbb N$ (słowo ↔ liczba: dopisz 1 z przodu, czytaj binarnie, np. $aaba\mapsto10010_2=18$).
3. Zatem (Cantor) **prawie wszystkie języki są nierozstrzygalne**. Nieoczywiste było dopiero to, że istnieją *naturalne* nierozstrzygalne języki.

  _(W3 · 58:00–81:00)_

#### Problem stopu $H$ i dowód $H\notin\mathrm{R}$

**[Definicja]**

$$H=\{\langle M,x\rangle\mid M(x)\ \text{akceptuje}\}$$

$H\in\mathrm{RE}$: maszyna uniwersalna symuluje $M$ na $x$.

**[Uwaga]**

$H$ to „problem stopu” w sensie **akceptacji**: należą do niego pary, w których $M$ zatrzymuje się **i akceptuje** $x$. W redukcjach „z $H$” trzeba trzymać się dokładnie tej definicji.

**[Twierdzenie o rekursji (intuicyjnie)]**

Istnieje MT, która na pustym wejściu wypisuje $\langle M\rangle$ (quine: „Wypisz poniższe dwa razy, drugi raz w cudzysłowie”). Ogólniej: każdą maszynę można zmodyfikować, by znała swój kod. Wolno więc w kodzie $M$ używać $\langle M\rangle$.

**[Twierdzenie]**

$H\notin\mathrm{R}$.

**▸ Dwa dowody z wykładu**

**Dowód 1 (z tw. o rekursji).** Załóżmy $H\in\mathrm{R}$. `M(x): jeśli ⟨M, x⟩ ∈ H: odrzuć, inaczej: akceptuj`. Jeśli $M(x)$ akceptuje, to $\langle M,x\rangle\notin H$, czyli nie akceptuje. I odwrotnie. Sprzeczność. Intuicja: rozstrzygacz $H$ „przewiduje przyszłość”, a znając przepowiednię, robimy na odwrót.

**Dowód 2 (bez tw. o rekursji, pełnoprawny).** Załóżmy $H\in\mathrm{R}$. `M(x): jeśli ⟨x, x⟩ ∈ H: odrzuć, inaczej: akceptuj` (`if` to wywołanie maszyny rozstrzygającej $H$, zawsze się kończy). Czy $M$ akceptuje $\langle M\rangle$? Jeśli tak, to $\langle M,M\rangle\in H$, więc z kodu $M$ odrzuca. Jeśli nie, to $\langle M,M\rangle\notin H$, więc $M$ akceptuje. Sprzeczność.

  _(W3 · 83:00–98:00)_

#### Diagonalizacja: język z $\mathrm{coRE}\setminus\mathrm{RE}$

**Trzeci dowód $H\notin\mathrm{R}$, tak jak doszedł do tego Turing.** Dowody 1–2 zakładają, że wiemy, iż patrzeć trzeba na $H$; diagonalizacja Cantora sama do $H$ prowadzi: $L\to\overline L\to H$. Prowadzący zapowiedział powtórkę na W4.

Nieskończona tabela: wiersze to maszyny $M_1,M_2,\dots$ ($M_i$ ma kod będący $i$-tym słowem), kolumny to słowa $\varepsilon,0,1,00,\dots$, w polu A/R (czy $M_i$ akceptuje słowo). Bierzemy przekątną i ją odwracamy:

$$L=\{\langle M\rangle\mid M\ \text{nie akceptuje}\ \langle M\rangle\}$$

- Każda $M_i$ myli się na swojej komórce przekątnej, więc **żadna maszyna nie akceptuje $L$**: $L\notin\mathrm{RE}$.
- $\overline L=\{\langle M\rangle\mid M\text{ akceptuje }\langle M\rangle\}\in\mathrm{RE}$, więc $L\in\mathrm{coRE}\setminus\mathrm{RE}$. Uogólniając $\overline L$, dochodzimy do $H$.
- Wniosek: $\mathrm{RE}\ne\mathrm{coRE}$ (gdyby były równe, to $\mathrm{RE}=\mathrm{RE}\cap\mathrm{coRE}=\mathrm{R}$, a $H\in\mathrm{RE}\setminus\mathrm{R}$).

**[Uwaga prowadzącego]**

Prowadzący: to nie jest łatwy dowód i warto go sobie przez pewien czas przemyśleć. W tabeli czarne litery to zachowanie $M_i$, czerwone (odwrócona przekątna) to przynależność do $L$.

### Wykład 4 redukcje ≤ₘ, twierdzenie Rice’a

Motywacja: trzy praktyczne języki nierozstrzygalne. $L_1=\{\langle M,q\rangle\mid\exists x:\ M(x)\text{ osiąga }q\}$ (usuwanie martwego kodu), $L_2=\{\langle M\rangle\mid L(M)=\Sigma^*\}$ (czy program zawsze kończy), $L_3=\{\langle M_1,M_2\rangle\mid L(M_1)=L(M_2)\}$ (automatyczna weryfikacja). Pierwsza intuicja redukcji: $L_2\le_m L_3$, bo za $M_2$ wystarczy wziąć maszynę akceptującą $\Sigma^*$. Celem wykładu jest metoda dowodzenia takich faktów.

  _(W4 · 15:00–37:40)_

#### Funkcja obliczalna i redukcja $\le_m$

**[Funkcja obliczalna]**

$f:\Sigma^*\to\Sigma^*$ jest obliczalna, jeśli istnieje MT, która dla **każdego** $x$ kończy w konfiguracji $q_Y\,f(x)$ (stan akceptujący, na taśmie $f(x)$, głowica na początku). Na razie tylko funkcje **totalne**.

**[Redukcja (many-one)]**

$$A\le_m B\iff\exists f\ \text{obliczalna}:\ (\forall x\in\Sigma^*)\,[\,x\in A\iff f(x)\in B\,]$$

„Absolutnie najważniejsza definicja dzisiaj i jedna z ważniejszych w całym przedmiocie.” Interpretacja: $A$ **nie jest trudniejszy** niż $B$. „many-one”: $f$ nie musi być różnowartościowa ani „na”.

**[Pułapki z pytań studentów]**

- Wymagane jest $\iff$, nie tylko $\Rightarrow$ (inaczej wszystko można by przetłumaczyć na jeden element $B$).
- Z $A\le_m B$ nie wynika $B\le_m A$; funkcji $f$ nie da się „odwrócić” (wiele słów może iść w jedno, a w $B$ mogą być słowa, w które nic nie trafia).
- $f$ ma być określona na **wszystkich** napisach i zawsze się zatrzymywać (uwaga: $f$ tylko buduje kod maszyny, nie uruchamia jej).

**[Przykład z wykładu]**

$A=\{\langle M\rangle\mid M(\varepsilon)\text{ akceptuje}\}\le_m B=\{\langle M\rangle\mid L(M)=\Sigma^*\}$ przez $f(\langle M\rangle)=\langle N\rangle$, gdzie `N(x): zmaż taśmę; działaj jak M; akceptuj, jeśli M akceptuje` (równoważnie: $N$ uruchamia $M$ na $\varepsilon$). $N$ ignoruje wejście, więc $L(N)\in\{\Sigma^*,\emptyset\}$: $\Sigma^*$ gdy $M(\varepsilon)$ akceptuje, $\emptyset$ w przeciwnym razie.

**[W zadaniach]**

To ten sam trik „wszystko albo nic” co w ćw. 3 zad. 4 ($L_0\le_m L_1$). Uwaga: numeracja $L_1,L_2,L_3$ z wykładu **nie** pokrywa się z $L_0,\dots,L_3$ z listy zadań.

  _(W4 · 37:40–48:20)_

#### Własności redukcji i jak dowodzić nierozstrzygalności

**[Twierdzenia]**

1. **Przechodniość:** $A\le_m B\wedge B\le_m C\Rightarrow A\le_m C$, przez złożenie $f_{AC}=f_{BC}\circ f_{AB}$.
2. $A\le_m B\wedge B\in\mathrm{R}\Rightarrow A\in\mathrm{R}$: `M_A(x): y := f(x); akceptuj wtw M_B(y) akceptuje`.
3. $A\le_m B\wedge B\in\mathrm{RE}\Rightarrow A\in\mathrm{RE}$: ten sam dowód.
4. **Kontrapozycja (najważniejsza):** $A\le_m B\wedge A\notin\mathrm{R}\Rightarrow B\notin\mathrm{R}$.

**[Przepis prowadzącego]**

Żeby pokazać $B\notin\mathrm{R}$: weź znany $A\notin\mathrm{R}$ (zwykle $H$) i pokaż $A\le_m B$. **Kierunek ma znaczenie: znany trudny problem redukujemy DO badanego.** Intuicja (studenta, prowadzący się zgodził): problem szczegółowy redukujemy do ogólniejszego. Rozstrzygalność zwykle łatwiej pokazać wprost, a nierozstrzygalność prawie zawsze pokazuje się redukcją.

**[„Łatwiejszy” formalnie]**

$A$ jest ściśle łatwiejszy od $B$, jeśli $A\le_m B$ i nieprawda, że $B\le_m A$ (na tablicy najpierw „trudniejszy”, poprawione). Istnieją pary nieporównywalne.

  _(W4 · 8:00–14:00, 52:30–74:50)_

#### Twierdzenie Rice’a

**[Własność języków]**

Własność to po prostu **zbiór języków** $\mathcal L$; $L$ ma własność $\iff L\in\mathcal L$. Przykłady: $\mathcal L_{fin}=\{L\mid L\text{ skończony}\}$, $\{\Sigma^*\}$, $\mathrm{RE}$.

**[Twierdzenie (Rice)]**

Niech $\mathcal L\subseteq\mathrm{RE}$ będzie **nietrywialna**: $\mathcal L\ne\emptyset$ i $\mathcal L\ne\mathrm{RE}$. Wtedy

$$B_{\mathcal L}=\{\langle M\rangle\mid L(M)\in\mathcal L\}\notin\mathrm{R}.$$

*Słownie:* każdej nietrywialnej własności **języka akceptowanego** przez maszynę nie da się rozstrzygnąć.

**▸ Dowód**

**Przypadek 1: $\emptyset\notin\mathcal L$.** Weź $L'\in\mathcal L$ i maszynę $M_{L'}$ z $L(M_{L'})=L'$. Redukcja $H\le_m B_{\mathcal L}$: $f(\langle M,x\rangle)=\langle N\rangle$,

```
N(y):
    jeśli M(x) akceptuje:              // „bramka”
        jeśli ML'(y) akceptuje:  akceptuj
    odrzuć
```

$\langle M,x\rangle\in H\Rightarrow L(N)=L'\in\mathcal L$. $\langle M,x\rangle\notin H\Rightarrow L(N)=\emptyset\notin\mathcal L$. $f$ tylko składa kod $N$, więc jest obliczalna. Zatem $B_{\mathcal L}\notin\mathrm{R}$.

**Przypadek 2: $\emptyset\in\mathcal L$.** Weź $\mathcal L'=\mathrm{RE}\setminus\mathcal L$: nietrywialna i $\emptyset\notin\mathcal L'$, więc z przypadku 1 $B_{\mathcal L'}=\overline{B_{\mathcal L}}\notin\mathrm{R}$. $\mathrm{R}$ jest zamknięta na dopełnienie, więc $B_{\mathcal L}\notin\mathrm{R}$. ∎

**[Czego Rice NIE daje]**

- Daje **tylko** $B_{\mathcal L}\notin\mathrm{R}$. Nie mówi, czy język jest w RE, coRE ani na którym poziomie $\Sigma_n/\Pi_n$. Do klasyfikacji w hierarchii (ćw. 4 zad. 1) trzeba zapisu kwantyfikatorowego i osobnych redukcji.
- Dotyczy własności **języka** $L(M)$, nie maszyny. „Czy $M$ osiąga stan $q$”, „czy $M$ ma 10 stanów”, „czy $M$ działa w $\le100$ krokach” to własności maszyny: Rice’a nie stosuje się (ostatnie dwa są wręcz rozstrzygalne).
- Pary maszyn ($L(M_1)\subseteq L(M_2)$) też nie mają postaci z twierdzenia: trzeba redukcji wprost.

**[W zadaniach]**

Szybki argument „$\notin\mathrm{R}$” dla: $L(M)$ nieskończony, $L(M)$ rozstrzygalny ($\mathcal L=\mathrm{R}\ne\mathrm{RE}$, bo $H\in\mathrm{RE}\setminus\mathrm{R}$), dopełnienie $L(M)$ skończone, $|L(M)|\ge12$. Konstrukcja „bramki $M(x)$” to ten sam szablon co w redukcjach z ćw. 3.

  _(W4 · 74:50–87:00)_

#### coRE jeszcze raz i zapowiedź hierarchii arytmetycznej

$\mathrm{coRE}=\{\overline L\mid L\in\mathrm{RE}\}$ to **zbiór dopełnień**, nie dopełnienie klasy. Na diagramie w RE leżą języki RE-zupełne, w coRE coRE-zupełne (najtrudniejsze w klasie, każdy język klasy się do nich redukuje). Szczegóły na wykładzie 5.

Ten sam przykład zapisany kwantyfikatorami:

$$\begin{aligned} A&=\{\langle M\rangle\mid (\exists k)\,[\,M(\varepsilon)\text{ akc. w } k \text{ krokach}\,]\}\\ B&=\{\langle M\rangle\mid (\forall x)(\exists k)\,[\,M(x)\text{ akc. w } k \text{ krokach}\,]\} \end{aligned}$$

$A\le_m B$, ale $B\not\le_m A$ (bez dowodu). Intuicja: $B$ ma bardziej złożony ciąg kwantyfikatorów, i to jest **hierarchia arytmetyczna** (na wykładzie tylko wzmianka). $A$ jest RE-zupełny, tak jak $H$.

**[W zadaniach]**

Liczenie kwantyfikatorów to cała metoda z ćw. 4 zad. 1: $A$ ma postać $\exists$ ($\Sigma_1=\mathrm{RE}$), $B$ ma postać $\forall\exists$ ($\Pi_2$).

### Wykład 5 Rice w praktyce, języki zupełne, kafelki, RE przez kwantyfikator

  _(W5 · 4:12–19:13)_

#### Kiedy wolno użyć twierdzenia Rice’a

Twierdzenie dotyczy tylko języków postaci $B_{\mathcal L}=\{\langle M\rangle\mid L(M)\in\mathcal L\}$. Przykłady z tablicy:

| Język | Status | Rice? |
|---|---|---|
| $L_0=\{\langle M\rangle\mid M\text{ akceptuje }\varepsilon\}$ | $\notin\mathrm{R}$ | tak, $\mathcal L_0=\{L\subseteq\Sigma^*\mid\varepsilon\in L\}$ |
| $L_1=\{\langle M\rangle\mid L(M)\text{ jest nieskończony}\}$ | $\notin\mathrm{R}$ | tak, języki nieskończone |
| $L_2=\{\langle M\rangle\mid L(M)=\Sigma^*\}$ | $\notin\mathrm{R}$ | tak, $\mathcal L_2=\{\Sigma^*\}$ |
| $L_3=\{\langle M_1,M_2\rangle\mid L(M_1)\subseteq L(M_2)\}$ | $\notin\mathrm{R}$ | **nie**: na wejściu dwie maszyny, nie pasuje do $B_{\mathcal L}$ |
| $L_4=\{\langle M\rangle\mid L(M)\in\mathrm{R}\}$ | $\notin\mathrm{R}$ | tak, $\mathcal L_4=\mathrm{R}$ |
| $L_5=\{\langle M\rangle\mid M\text{ rozstrzyga o swoim języku}\}$ | $\notin\mathrm{R}$ | **nie**: własność maszyny, nie języka |

**[Jak pokazać, że Rice’a nie da się użyć]**

Podaj **dwie maszyny o tym samym języku**, z których jedna należy do języka, a druga nie. Dla $L_5$: `M′(x): reject` i `M″(x): for i = 1 to ∞: pass`. Obie mają $L=\emptyset$, ale $M'$ rozstrzyga o swoim języku, a $M''$ nie. Gdyby $L_5=B_{\mathcal L}$, obie musiałyby być w nim albo obie poza nim.

Formalnie własność $\mathcal L$ ma być podzbiorem RE, więc np. $\mathcal L_0$ trzeba przeciąć z RE. Notację $\{L\subseteq\Sigma^*\mid\dots\}$ (po lewej obiekty, po prawej warunek) prowadzący uznaje za znaną.

  _(W5 · 19:13–36:10)_

#### Języki RE-trudne i RE-zupełne

**[Definicje]**

- $B$ jest **RE-trudny**, jeśli dla każdego $A\in\mathrm{RE}$ zachodzi $A\le_m B$.
- $B$ jest **RE-zupełny**, jeśli jest RE-trudny i $B\in\mathrm{RE}$. To „najtrudniejsze” języki w RE.
- Tak samo dla każdej klasy: coRE-zupełny ($L\in\mathrm{coRE}$ i każdy język z coRE redukuje się do $L$). Na diagramach: **RE-com**, **coRE-com**.

**[Twierdzenie]**

$H=\{\langle M,x\rangle\mid M\text{ akceptuje }x\}$ jest RE-zupełny.

**▸ Dowód**

(a) $H\in\mathrm{RE}$: maszyna uniwersalna. (b) Dla $A\in\mathrm{RE}$ z maszyną $M_A$ bierzemy $f(x)=\langle M_A,x\rangle$. Wtedy $x\in A\iff M_A(x)\text{ akceptuje}\iff\langle M_A,x\rangle\in H$.

**[Schemat dowodu zupełności]**

Mamy znany RE-zupełny $X$ (na razie $H$), chcemy pokazać, że $Y$ jest RE-zupełny: **(1)** $Y\in\mathrm{RE}$, **(2)** $X\le_m Y$. Poprawność: dla każdego $Z\in\mathrm{RE}$ jest $Z\le_m X\le_m Y$, więc z przechodniości $Z\le_m Y$. Wszystkie języki RE-zupełne redukują się do siebie nawzajem.

**[Lemat]**

$$A\le_m B\iff\overline A\le_m\overline B$$
 Ta sama funkcja $f$: elementy $A$ idą do $B$, elementy spoza $A$ idą poza $B$. Wniosek: **dopełnienie języka RE-zupełnego jest coRE-zupełne**.

R-zupełne: $\text{R-com}=\{L\in\mathrm{R}\mid\text{każdy język z }\mathrm{R}\text{ redukuje się do }L\}=\mathrm{R}\setminus\{\emptyset,\Sigma^*\}$. Redukcja z języka rozstrzygalnego może sama rozstrzygnąć odpowiedź i zwrócić ustaloną instancję „tak” albo „nie”; potrzeba tylko, żeby obie istniały. Pojęcie mało przydatne.

  _(W5 · 36:10–74:20)_

#### Problem układania kafelek jest coRE-trudny

**[Kafelki]**

Kafelka to kwadrat $1\times1$ podzielony przekątnymi na 4 części, każda z kolorem. Pytanie: czy danymi kafelkami da się pokryć całe $\mathbb Z^2$, jeśli (a) każdej można używać dowolnie wiele razy, (b) stykające się brzegi mają ten sam kolor, (c) kafelków nie wolno obracać, (d) wyróżniona kafelka leży na $(0,0)$?

$$\text{Kafelki}=\{\langle K_1,\dots,K_n\rangle\mid\text{tymi kafelkami można pokryć }\mathbb Z^2\text{ zgodnie z zasadami}\}$$

**[Język pomocniczy K]**

$$K=\{\langle M,x\rangle\mid M\text{ nie kończy działania na wejściu }x\}$$

$K\in\mathrm{coRE}$, bo $\overline K$ („$M$ kończy działanie na $x$”) jest w RE. $K$ jest coRE-zupełny, bo $\overline K$ jest RE-zupełny (redukcja $H\le_m\overline K$ jest łatwa).

**[Twierdzenie]**

Kafelki jest coRE-trudny: $K\le_m\text{Kafelki}$.

**▸ Konstrukcja kafelek**

$f(\langle M,x\rangle)=\langle K_1,\dots,K_n\rangle$, gdzie $M=(\Sigma,\Gamma,Q,\delta,q_s,q_Y,q_N,\square)$, $x=x_1\dots x_m$ (dla wygody taśma w obie strony). Kafelki opisujemy jako [góra / lewa / prawa / dół]:

- **Wiersz startowy** (konfiguracja początkowa): wyróżniona kafelka $[(x_1,q_s)\,/\,N\,/\,P_1\,/\,x_1]$ (dla $x=\varepsilon$: $[(\square,q_s)\,/\,N\,/\,P\,/\,\square]$); dla $i=2..m$: $[x_i\,/\,P_{i-1}\,/\,P_i\,/\,x_i]$; dalej $[\square\,/\,P_m\,/\,P\,/\,\square]$, $[\square\,/\,P\,/\,P\,/\,\square]$ w prawo i $[\square\,/\,N\,/\,N\,/\,\square]$ w lewo. Ten wiersz da się ułożyć tylko w jeden sposób.
- **Kafelka kopiująca:** góra $s$, dół $s$ dla każdego $s\in\Gamma$ (przepisuje taśmę z dala od głowicy).
- **Ruch w prawo** $\delta(s,q)=(s',q',\rightarrow)$: pod głowicą dół $(s,q)$, góra $s'$, prawa $q'\!\rightarrow$; na prawo od niej lewa $q'\!\rightarrow$, dół $s''$, góra $(s'',q')$ dla każdego $s''\in\Gamma$.
- **Ruch w lewo** $\delta(s,q)=(s',q',\leftarrow)$: na lewo dół $s''$, góra $(s'',q')$, prawa $q'\!\leftarrow$; pod głowicą lewa $q'\!\leftarrow$, dół $(s,q)$, góra $s'$.

Każdy kolejny wiersz w górę to konfiguracja po jednym kroku $M$. Strzałki na bocznych brzegach nie pozwalają „rozmnożyć” głowicy. Poniżej osi wszystko wypełniają kafelki kopiujące.

Jeśli $M$ nie kończy działania na $x$, wiersze można dokładać w nieskończoność: $\mathbb Z^2$ jest pokryte. Jeśli kończy, to w $q_Y$ lub $q_N$ nie ma kafelek ruchu i kolejnego wiersza nie da się ułożyć. Zatem $\langle M,x\rangle\in K\iff f(\langle M,x\rangle)\in\text{Kafelki}$. „Przez dobre dobieranie kafelek zmusiłem rzeczywistość do wykonania obliczenia maszyny Turinga.”

Że Kafelki $\in\mathrm{coRE}$ (czyli razem coRE-zupełność) — na wykładzie 6.

  _(W5 · 74:20–88:40)_

#### Przynależność do RE przez kwantyfikator ∃

**[Twierdzenie]**

Język $A$ należy do RE wtedy i tylko wtedy, gdy istnieje $B\in\mathrm{R}$ taki, że

$$A=\{x\in\Sigma^*\mid(\exists y\in\Sigma^*)[\langle x,y\rangle\in B]\}.$$

Dla coRE tak samo, tylko $\forall$ zamiast $\exists$. (Dowód na wykładzie 6.)

Przykład z tablicy: niepustość języka maszyny. Najpierw maszyna wprost (przeplatanie):

```
N(⟨M⟩):
    for k = 1 to ∞:
        for x ∈ Σ≤k:
            if M(x) akc. w k krokach:  accept
```

Ten sam fakt zapisany kwantyfikatorami (dwa $\exists$ to dokładnie te dwie pętle, ale nie trzeba dbać o ich kolejność). Dla rozłączności musielibyśmy podobnie symulować obie maszyny, co jest „nieprzyjemne”, stąd twierdzenie:

$$\begin{aligned} L_1&=\{\langle M\rangle\mid L(M)\ne\emptyset\}\\ &=\{\langle M\rangle\mid(\exists x\in\Sigma^*)[M(x)\text{ akceptuje}]\}\\ &=\{\langle M\rangle\mid(\exists x\in\Sigma^*)(\exists k\in\mathbb N)[M(x)\text{ akc. w }k\text{ krokach}]\}\\ &=\{\langle M\rangle\mid(\exists z\in\Sigma^*)[z=\langle x,y\rangle\wedge M(x)\text{ akc. w }|y|\text{ krokach}]\}\in\mathrm{RE} \end{aligned}$$

- „$M(x)$ akceptuje” nie jest rozstrzygalne, ale „$M(x)$ akc. w $k$ krokach” jest: wystarczy wykonać $k$ kroków.
- Zamiana $\exists k\in\mathbb N$ na $\exists y\in\Sigma^*$ (przez $|y|$) i sklejenie dwóch $\exists$ w jeden przez $z=\langle x,y\rangle$ to formalność. **Na ćwiczeniach (i ogólnie „w praktyce”) wystarczy dojść do postaci „same $\exists$ + warunek rozstrzygalny” (trzecia linijka).**
- Sens: RE to problemy „czy **istnieje** obiekt o własności”, coRE to „czy coś zachodzi **dla wszystkich**”.

Rozłączność $L_2=\{\langle M_1,M_2\rangle\mid\text{nie istnieje }x\text{ akceptowany przez }M_1\text{ i }M_2\}$ jest w coRE (rozpisane na wykładzie 6). Rice’a do niej użyć nie można (dwie maszyny), ale jest nierozstrzygalna, np. przez $\overline{L_1}\le_m L_2$.

**[Konwencja]**

Każdy napis koduje jakąś MT; napis o złej składni koduje ustaloną „głupią” maszynę. Dzięki temu dopełnienie języka maszyn można liczyć bez martwienia się o napisy niebędące kodami.

**[W zadaniach]**

To podstawa całej klasyfikacji w ćw. 4 zad. 1: przynależność do RE/coRE pokazujemy zapisem kwantyfikatorowym, bez budowania maszyny.

Organizacyjnie: na kolokwium ma być 1,5 godziny (termin i sala do potwierdzenia).

### Wykład 6 charakteryzacja RE/coRE, kafelki ∈ coRE, hierarchia arytmetyczna

**[Zakres kolokwium 1]**

Materiał do końca hierarchii arytmetycznej (ten wykład, do diagramu klas) **włącznie**. Prowadzący: hierarchia arytmetyczna **często pojawia się na kolokwiach**. Złożoność Kołmogorowa (koniec wykładu 6) nie będzie na żadnym kolokwium. Granica jest zaznaczona czerwonym paskiem przed sekcją o Kołmogorowie.

  _(W6 · 0:00–16:50)_

#### Dowód charakteryzacji RE i coRE

**[Twierdzenie]**

$$\begin{aligned} A\in\mathrm{RE}&\iff\exists B\in\mathrm{R}:\ A=\{x\in\Sigma^*\mid(\exists y\in\Sigma^*)[\langle x,y\rangle\in B]\}\\ A\in\mathrm{coRE}&\iff\exists C\in\mathrm{R}:\ A=\{x\in\Sigma^*\mid(\forall y\in\Sigma^*)[\langle x,y\rangle\in C]\} \end{aligned}$$

**▸ Dowód**

**(⇐ dla RE)**

```
M_A(x):
    for y ∈ Σ*:                 // po długościach, każde y kiedyś obejrzane
        if ⟨x, y⟩ ∈ B:  accept     // rozstrzygalne, bo B ∈ R
```

**(⇒ dla RE)** Mamy $M_A$ akceptującą $A$:

$$\begin{aligned} A&=\{x\in\Sigma^*\mid(\exists k\in\mathbb N)[M_A(x)\text{ akceptuje w }k\text{ krokach}]\}\\ &=\{x\in\Sigma^*\mid(\exists y\in\Sigma^*)[M_A(x)\text{ akceptuje w }|y|\text{ krokach}]\} \end{aligned}$$

i bierzemy $B=\{\langle x,y\rangle\mid M_A(x)\text{ akceptuje w }|y|\text{ krokach}\}\in\mathrm{R}$ (symulujemy $|y|$ kroków).

**coRE:** $A\in\mathrm{coRE}\iff\overline A\in\mathrm{RE}\iff\overline A=\{x\mid(\exists y)[\langle x,y\rangle\in B]\}$, więc

$$A=\{x\mid\,\sim(\exists y)[\langle x,y\rangle\in B]\}=\{x\mid(\forall y)[\langle x,y\rangle\in\overline B]\},$$

a $C=\overline B\in\mathrm{R}$, bo R jest zamknięte na dopełnienie.

W praktyce kwantyfikujemy po liczbach naturalnych, bez przechodzenia na słowa. Negację prowadzący zapisuje $\sim$.

  _(W6 · 16:50–25:00)_

#### Przykład: rozłączność jest w coRE (metoda)

$$\begin{aligned} L&=\{\langle M_1,M_2\rangle\mid\ \sim(\exists x\in\Sigma^*)[M_1(x)\text{ akc.}\wedge M_2(x)\text{ akc.}]\}\\ &=\{\langle M_1,M_2\rangle\mid(\forall x\in\Sigma^*)[M_1(x)\text{ nie akc.}\vee M_2(x)\text{ nie akc.}]\}\\ &=\{\langle M_1,M_2\rangle\mid(\forall x)\big[(\forall t_1\in\mathbb N)[M_1(x)\text{ nie akc. w }t_1\text{ kr.}]\\ &\qquad\qquad\qquad\quad\vee\ (\forall t_2\in\mathbb N)[M_2(x)\text{ nie akc. w }t_2\text{ kr.}]\big]\}\\ &=\{\langle M_1,M_2\rangle\mid(\forall x)(\forall t_1)(\forall t_2)[M_1(x)\text{ nie akc. w }t_1\text{ kr.}\\ &\qquad\qquad\qquad\quad\vee\ M_2(x)\text{ nie akc. w }t_2\text{ kr.}]\} \end{aligned}$$

Same $\forall$, warunek rozstrzygalny: **coRE**. („w $t$ krokach” = w co najwyżej $t$ krokach.)

**[Metoda klasyfikacji (prowadzący)]**

1. Zapisz warunek „wprost”.
2. Przepchnij negacje do środka. Implikacje od razu zamieniaj na alternatywy ($|x|\ge t\Rightarrow\dots$ pisz jako $|x|\lt t\vee\dots$), bo implikacja „chowa” negację.
3. Dokładaj kwantyfikatory tam, gdzie naturalnie wynikają: „akceptuje” ⇒ $(\exists k)[\text{akc. w }k\text{ krokach}]$, „nie akceptuje” ⇒ $(\forall t)[\text{nie akc. w }t\text{ krokach}]$.
4. Dopiero teraz wyciągnij kwantyfikatory przed nawias (zmienne są niezależne). Wolno to robić przy $\vee$ i przy $\wedge$, dla dowolnych kwantyfikatorów. Jeśli pojawią się różne rodzaje (np. $\forall$ i $\exists$), też je wyciągamy, ale powstaje naprzemienny ciąg, np. $\forall\exists$, i język trafia do wyższej klasy ($\Pi_2$), nie do coRE.
5. Wynik musi mieć postać: **najpierw cały ciąg kwantyfikatorów, potem warunek rozstrzygalny**. Kwantyfikator w środku warunku (jak w przedostatniej linijce wyżej) to typowy błąd.
6. Sąsiednie kwantyfikatory tego samego rodzaju zawsze można skleić (kodowanie krotki), nie trzeba tego rozpisywać.

  _(W6 · 25:00–46:30)_

#### Kafelki ∈ coRE (czyli Kafelki są coRE-zupełne)

$$\text{Kafelki}=\{\langle K_1,\dots,K_n\rangle\mid(\forall m\in\mathbb N)[\,W(m)\,]\},$$

gdzie $W(m)$: „kafelkami $K_1,\dots,K_n$ można wypełnić kwadrat $(2m+1)\times(2m+1)$ zgodnie z zasadami, z wyróżnioną kafelką w środku”.

Warunek w nawiasie jest rozstrzygalny (sprawdzamy wszystkie skończone układy), więc po udowodnieniu tej równości Kafelki $\in\mathrm{coRE}$. Kwadraty są nieparzyste, żeby miały środek, na którym stoi wyróżniona kafelka.

**[Ostrzeżenie z tablicy]**

$\forall n:\ \frac1n\gt0$ nie daje $\lim_{n\to\infty}\frac1n\gt0$. „Da się dla każdego skończonego $m$” **nie** oznacza automatycznie „da się w nieskończoności”: równość wymaga dowodu.

**▸ Dowód „⊇”: z każdego kwadratu do całego ℤ²**

**1**

Mamy pokrycia kwadratów $3\times3, 5\times5, 7\times7,\dots$. Środkowy $3\times3$ ma skończenie wiele możliwych układów, a kwadratów jest nieskończenie wiele, więc któryś układ powtarza się w środku **nieskończenie wiele razy**. Zostawiamy tylko kwadraty z tym środkiem; brakujące rozmiary wycinamy ze środka większych kwadratów o właściwym środku.

**2**

To samo dla środkowego $5\times5$ (wspólne $3\times3$ się zachowuje), potem $7\times7$ i tak dalej, w nieskończoność.

**3**

Definiujemy $f(x,y)$ dla $x,y\in\mathbb Z$: kafelka, która po $|x|+|y|$ krokach tej procedury stoi na pozycji $(x,y)$ wspólnego środka (pozycja już się ustabilizowała). $f$ jest dobrze określona, zgodna z zasadami, a jej istnienie to dokładnie pokrycie $\mathbb Z^2$. ∎

„⊆” jest oczywiste: z pokrycia $\mathbb Z^2$ wycinamy kwadraty.

  _(W6 · 46:30–67:00)_

#### Hierarchia arytmetyczna

**[Definicja]**

$$\Sigma_0=\Pi_0=\mathrm{R},\qquad\Sigma_1=\mathrm{RE},\qquad\Pi_1=\mathrm{coRE}$$

Język $A$ należy do $\Sigma_i$ ($i\ge1$), jeśli istnieje $B\in\mathrm{R}$ taki, że

$$\begin{aligned}A=\{x\in\Sigma^*\mid\ &(\exists y_1\in\Sigma^*)(\forall y_2\in\Sigma^*)(\exists y_3\in\Sigma^*)\dots(Q_i\,y_i\in\Sigma^*)\\ &[\langle x,y_1,\dots,y_i\rangle\in B]\},\end{aligned}$$

$$Q_i=\begin{cases}\exists & i\text{ nieparzyste}\\ \forall & i\text{ parzyste}\end{cases}\qquad\qquad \Pi_i=\mathrm{co}\Sigma_i=\{\overline L\mid L\in\Sigma_i\}$$

*Słownie:* $\Sigma_i$ to $i$ naprzemiennych kwantyfikatorów zaczynając od $\exists$, potem warunek rozstrzygalny; $\Pi_i$ to samo, ale zaczynając od $\forall$.

**[Przykład z wykładu: dopełnienie skończone]**

$$\begin{aligned} L&=\{\langle M\rangle\mid\overline{L(M)}\text{ jest skończony}\}\\ &=\{\langle M\rangle\mid(\exists t\in\mathbb N)[\Sigma^{\ge t}\subseteq L(M)]\}\\ &=\{\langle M\rangle\mid(\exists t\in\mathbb N)(\forall x\in\Sigma^*)[|x|\lt t\ \vee\ x\in L(M)]\}\\ &=\{\langle M\rangle\mid(\exists t\in\mathbb N)(\forall x\in\Sigma^*)\big[|x|\lt t\ \vee\ (\exists k\in\mathbb N)[M(x)\text{ akc. w }k\text{ krokach}]\big]\}\\ &=\{\langle M\rangle\mid(\exists t\in\mathbb N)(\forall x\in\Sigma^*)(\exists k\in\mathbb N)[|x|\lt t\ \vee\ M(x)\text{ akc. w }k\text{ krokach}]\} \end{aligned}$$

Zaczyna się od $\exists$, trzy kwantyfikatory, warunek rozstrzygalny: $L\in\Sigma_3$. Ten język jest też $\Sigma_3$-zupełny (bez dowodu). „Problemy, z którymi się spotykamy, są na ogół zupełne w tych klasach.”

**[Obraz klas]**

$\mathrm{R}\subseteq\mathrm{RE}\cup\mathrm{coRE}\subseteq\Sigma_2\cap\Pi_2$, $\Sigma_2\cup\Pi_2\subseteq\Sigma_3\cap\Pi_3$ i tak dalej. RE i coRE mieszczą się w $\Sigma_2$ i $\Pi_2$, bo do pojedynczego kwantyfikatora można dołożyć pusty. W każdej klasie są języki zupełne: RE-com, coRE-com, $\Sigma_2$-com, $\Pi_2$-com, $\Sigma_3$-com, … Problem **$\Sigma_3$-zupełny** (np. „dopełnienie skończone”) jest „dużo trudniejszy” niż cokolwiek w RE, nawet niż języki RE-zupełne. Na przecięciu $\Sigma_2\cap\Pi_2$ też jest odpowiednik rozstrzygalności, ale na wykładzie go nie definiowaliśmy.

**[W zadaniach]**

Dokładnie ta metoda jest w ćw. 4 zad. 1 ($L_1$–$L_9$), przy językach rzadkich, dwóch enumeratorach i enumeratorze z wycofywaniem ($\Sigma_2$).

Zapowiedź złożoności: odpowiednikiem R jest P, RE — NP („problemy z wielomianową weryfikacją rozwiązań”), coRE — coNP; są też wielomianowe odpowiedniki $\Sigma_2,\Sigma_3,\dots$ i PSPACE.

---

**▲ KONIEC TEORII OBLICZEŃ · KONIEC MATERIAŁU NA KOLOKWIUM 1 ▲**

W6, ok. 69:00. Prowadzący: na tym zamykamy teorię obliczeń; materiał na kolokwium 1 obowiązuje do diagramu klas hierarchii włącznie, a nic dalej już do niego nie należy.

---

  _(W6 · 69:00–92:00 · poza kolokwiami)_

#### Złożoność Kołmogorowa (w skrócie)

Trzy ciągi 13 rzutów monetą mają to samo prawdopodobieństwo $1/2^{13}$, ale dwa „wymyślone” mają prostą strukturę i dają się skompresować. Złożoność Kołmogorowa formalizuje kompresowalność.

- $\Sigma=\{0,1\}$; $\mathcal U(\langle M\rangle,y)$ = napis obliczony przez $M$ na $y$; $g(0^{|\langle M\rangle|}\,1\,\langle M\rangle\,y)=\mathcal U(\langle M\rangle,y)$.
- $C(x)=\min\{|y|\mid g(y)=x\}$.
- Własności ($c$ — stała niezależna od $x$): $C(x)\le|x|+c$; $C(xx)\le C(x)+c$; $C(xy)\le C(x)+C(y)+c$ **nie musi** zachodzić; zachodzi $C(xy)\le2C(x)+C(y)+c$ (podwójne bity) i $C(xy)\le C(x)+C(y)+2\log C(x)+c$ (najpierw długość).

Na następnym wykładzie: dowód, że liczby pierwsze są „gęste”, przy użyciu złożoności Kołmogorowa.

### Ściąga: notacja i konwencje prowadzącego tak zapisujemy na kolokwium

| Rzecz | U prowadzącego | Na co uważać |
|---|---|---|
| Definicja MT | ósemka $(\Sigma,\Gamma,Q,\delta,q_s,q_Y,q_N,\square)$, $\delta:\Gamma\times Q\to\Gamma\times Q\times\{\leftarrow,\rightarrow\}$ | argumenty $\delta$ w kolejności (symbol, stan); brak ruchu „stój” w 1-taśmowej |
| Taśma | wykład: w jedną stronę (wyjątek: konstrukcja kafelek w W5, „dla wygody” w obie); ćwiczenia: w obie | ruch w lewo z komórki 0: zapis i zmiana stanu, głowica stoi |
| Akceptacja | $q_sx\vdash^*\alpha q_Y\beta$ | „odrzuca” obejmuje też zapętlenie; „rozstrzyga” = zawsze się zatrzymuje |
| coRE | $\{\overline L\mid L\in\mathrm{RE}\}$ | zbiór dopełnień, nie dopełnienie klasy |
| Enumerator | 2 taśmy, puste wejście, stan $q_E$, drukarka tylko symbole z $\Sigma$, czyszczona po $q_E$ | brak $q_Y,q_N$; powtórzenia dozwolone |
| $H$ | $\{\langle M,x\rangle\mid M(x)\text{ akceptuje}\}$, nazywany „problemem stopu” | to akceptacja ($A_{TM}$), nie samo zatrzymanie |
| Funkcja obliczalna | kończy w $q_Y\,f(x)$ dla każdego $x$ | tylko funkcje totalne |
| Redukcja | $A\le_m B$: $f$ obliczalna, $x\in A\iff f(x)\in B$ dla każdego $x$ | kierunek: znany trudny DO badanego |
| Rice | $\mathcal L\subseteq\mathrm{RE}$, $\mathcal L\ne\emptyset$, $\mathcal L\ne\mathrm{RE}$ $\Rightarrow B_{\mathcal L}\notin\mathrm{R}$ | tylko $\notin\mathrm{R}$; tylko własności języka |
| Akceptacja w krokach | „$M(x)$ akc. w $k$ krokach” (= w co najwyżej $k$), $k\in\mathbb N$ | pisane słownie (na tablicy skrót „akc.”); „w $k$ krokach” = w co najwyżej $k$ |
| Kwantyfikatory | $(\exists y\in\Sigma^*)[\dots]$, negacja $\sim$ | najpierw cały ciąg kwantyfikatorów, potem warunek rozstrzygalny |
| Hierarchia | $\Sigma_0=\Pi_0=\mathrm{R}$; $\Sigma_i$: $(\exists y_1)(\forall y_2)\dots(Q_iy_i)[\langle x,y_1,\dots,y_i\rangle\in B]$, $B\in\mathrm{R}$; $\Pi_i=\mathrm{co}\Sigma_i$ | najpierw cały ciąg kwantyfikatorów, potem warunek rozstrzygalny; zadania pytają o „najmniejszą klasę”, więc do zapisu dokłada się redukcję z języka zupełnego niższej klasy (wymóg z poleceń zadań) |
| Zupełność | X-trudny: każdy język z X się redukuje; X-zupełny: X-trudny i w X; RE-com, coRE-com, $\Sigma_i$-com | schemat: $Y\in$ klasa i $X\le_m Y$ dla znanego zupełnego $X$ |
| $K$ | $\{\langle M,x\rangle\mid M\text{ nie kończy działania na }x\}$, coRE-zupełny | dopełnienie „kończy działanie” |
| Pseudokod | `for x ∈ Σ*` = po długościach; `M(x) akc. w k krokach` = w ≤ k | w symulacjach wolno opisywać słownie, bez tabel |

  Opracowanie na podstawie nagrań wykładów 1–6 (transkrypcje i zdjęcia tablicy). Automatyczne notatki z aplikacji nagrywającej zawierały błędy i nie zostały użyte jako źródło.


---

# Część B — zadania z rozwiązaniami

Teoria obliczeń i złożoności · ćwiczenia 1–7

## TOiZO: zadania z rozwiązaniami i komentarzem

Wszystkie zadania z listy, każde z treścią, potrzebnymi definicjami (wzór + słowa), rozwiązaniem krok po kroku i wskazówką, jak podejść do podobnego zadania. Rozwiązania z tablicy zostały sprawdzone, a miejsca, gdzie tablica miała błąd, są oznaczone na czerwono.

**Zaliczenie:** 2 kolokwia po 6 pkt (2 zadania za 0/1/2 + 4 pytania testowe po 0,5), zalicza się od 6 pkt łącznie, plusy z ćwiczeń max 4 × 0,5. Kolokwium 1 (1,5 h) obejmuje teorię obliczeń do końca hierarchii arytmetycznej (wykład 6) włącznie; hierarchia arytmetyczna często bywa na kolokwiach. Według prowadzącego z testu wychodzi zwykle ok. 1,5 pkt, więc zadania są kluczowe.

### Słowniczek pojęć wszystko, co pojawia się w zadaniach

Każde pojęcie ma zapis formalny i zdanie „po ludzku”. Na kolokwium zwykle trzeba umieć jedno przełożyć na drugie.

  _(Podstawy)_

#### Maszyna Turinga i trzy klasy języków

**[Definicje]**

**Maszyna Turinga (MT)**

$$M=(\Sigma,\ \Gamma,\ Q,\ \delta,\ q_s,\ q_Y,\ q_N,\ \square)$$

- $\Sigma$: alfabet wejściowy, $\square\notin\Sigma$,
- $\Gamma$: alfabet roboczy (taśmowy), $\square\in\Gamma$, $\Sigma\subseteq\Gamma$ ($\square$ to pusta komórka),
- $Q$: **skończony** zbiór stanów; $q_s$ startowy, $q_Y$ akceptujący, $q_N$ odrzucający,
- $\delta$: funkcja przejścia, argumenty w kolejności (symbol, stan):
$$\delta:\ (\Gamma\times Q)\ \longrightarrow\ (\Gamma\times Q\times\{\leftarrow,\rightarrow\})$$

Tak zapisuje to prowadzący na wykładzie 1 (ósemka z $\square$). Na wykładzie taśma jest nieskończona w jedną stronę; ruch w lewo z pierwszej komórki zapisuje symbol i zmienia stan, ale głowica stoi. Na ćwiczeniach wolno zakładać taśmę w obie strony. Więcej: notatki, wykład 1.

 *Słownie:* głowica czyta symbol, a funkcja przejścia mówi „co zapisać, do jakiego stanu przejść i w którą stronę się ruszyć”. Wpis $\delta(a,q)=(b,p,\rightarrow)$ czytamy: „w stanie $q$ widzę $a$, piszę $b$, idę do $p$, ruszam w prawo”. W tabelach poniżej wiersz to stan, kolumna to symbol, a w komórce stoi „symbol, nowy stan, ruch”.

**Konfiguracja**
Napis $\alpha q\beta$, $\alpha,\beta\in\Gamma^*$, $|\beta|\ge1$: taśma przed głowicą, stan, a głowica patrzy na pierwszy symbol $\beta$. Akceptacja słowa $x$: $q_s\,x\vdash_M^*\alpha\,q_Y\,\beta$ (kiedykolwiek dochodzimy do $q_Y$).

**Trzy możliwe wyniki**
Na słowie $x$ maszyna albo **akceptuje** (dojdzie do $q_Y$), albo **odrzuca** (dojdzie do $q_N$), albo **zapętla się** (nigdy się nie zatrzyma). $L(M)=\{x : M \text{ akceptuje } x\}$.

**$\mathrm{RE}$ (języki rekurencyjnie przeliczalne, częściowo rozstrzygalne)**

$$\mathrm{RE}=\{L\subseteq\Sigma^* \mid \exists M:\ L(M)=L\}$$
 *Słownie:* istnieje maszyna, która mówi „tak” na każdym słowie z $L$; na słowach spoza $L$ może odrzucić albo się zapętlić.

**$\mathrm{coRE}$**

$$\mathrm{coRE}=\{L \mid \overline{L}\in\mathrm{RE}\},\qquad \overline{L}=\Sigma^*\setminus L$$
 *Słownie:* umiemy potwierdzić, że słowo **nie** należy do $L$. Prowadzący zapisuje to jako $\mathrm{coRE}=\{\overline L\mid L\in\mathrm{RE}\}$: to **zbiór dopełnień** języków z RE, a nie dopełnienie klasy RE.

**$\mathrm{R}$ (języki rozstrzygalne, rekurencyjne)**

$$\mathrm{R}=\{L \mid \exists M:\ L(M)=L \ \wedge\ M \text{ zatrzymuje się na każdym } x\}$$
 *Słownie:* maszyna zawsze kończy i mówi „tak” lub „nie”.

**Twierdzenie Posta: $\mathrm{R}=\mathrm{RE}\cap\mathrm{coRE}$**
Jeśli mamy $M_1$ akceptującą $L$ i $M_2$ akceptującą $\overline{L}$, to uruchamiamy je naprzemiennie krok po kroku. Każde słowo należy do $L$ albo do $\overline{L}$, więc któraś maszyna kiedyś zaakceptuje i wiemy, co odpowiedzieć. (Na tablicy było to jako osobne zadanie, patrz dodatkowe.)

**Problem stopu $H$**
$H=\{\langle M,x\rangle \mid M \text{ akceptuje } x\}$. Wiemy z wykładu: $H\in\mathrm{RE}\setminus\mathrm{R}$, a $\overline{H}\notin\mathrm{RE}$. To nasz „wzorcowy” język nierozstrzygalny do kontrprzykładów. **Uwaga:** prowadzący nazywa $H$ „problemem stopu”, w sensie **akceptacji**: $M$ ma się zatrzymać **i zaakceptować** $x$. W redukcjach „z $H$” trzymaj się tej definicji. Dowody $H\notin\mathrm{R}$: notatki, wykład 3.

**Oznaczenia słów**
$\Sigma^n$ to słowa długości dokładnie $n$, $\Sigma^{\le n}$ słowa długości co najwyżej $n$ (skończenie wiele!), $\Sigma^*$ wszystkie słowa. **Porządek kanoniczny** (shortlex): najpierw po długości, potem leksykograficznie: $\varepsilon,0,1,00,01,\dots$. Pozwala ponumerować wszystkie słowa $s_1,s_2,s_3,\dots$

**„$M(x)$ akc. w $t$ krokach”**
Tak prowadzący zapisuje „$M$ akceptuje $x$ w co najwyżej $t$ krokach” ($t\in\mathbb N$); analogicznie „$M(x)$ nie akc. w $t$ krokach”. To jest **rozstrzygalne** (symulujemy $t$ kroków i patrzymy), co jest kluczowe w hierarchii arytmetycznej i w przeplataniu symulacji.

  _(Podstawy)_

#### Enumeratory, redukcje, hierarchia arytmetyczna

**[Definicje]**

**Enumerator**
Definicja prowadzącego: maszyna 2-taśmowa (taśma robocza + **drukarka**), uruchamiana na pustym wejściu, bez $q_Y$ i $q_N$, za to ze **stanem wyliczenia $q_E$**. Na drukarce wolno pisać tylko symbole z $\Sigma$; gdy maszyna wchodzi w $q_E$, słowo z drukarki jest „wyliczone”, a drukarka czyszczona. $L(E)$ to zbiór wyliczonych słów (powtórzenia i dowolna kolejność są dozwolone). **Tw.:** $L\in\mathrm{RE} \iff$ istnieje enumerator $E$ z $L(E)=L$ (dowód przez dovetailing: notatki, wykład 3).

**Redukcja $A\le_m B$ (many-one)**

$$A\le_m B \iff \exists f \text{ obliczalna i całkowita}:\ \forall x\ \big(x\in A \iff f(x)\in B\big).$$
 *Słownie:* umiemy każde pytanie „czy $x\in A$?” przetłumaczyć programem na pytanie „czy $f(x)\in B$?” z tą samą odpowiedzią. Wnioski: jeśli $B\in\mathrm{R}$, to $A\in\mathrm{R}$; jeśli $B\in\mathrm{RE}$, to $A\in\mathrm{RE}$; a kontrapozycja: jeśli $A\notin\mathrm{R}$, to $B\notin\mathrm{R}$. **Ważne:** funkcja $f$ tylko *buduje opis* nowej maszyny, nigdy jej nie uruchamia, więc zawsze się zatrzymuje. U prowadzącego „$f$ obliczalna” znaczy: MT dla **każdego** $x$ kończy w konfiguracji $q_Y\,f(x)$. Przepis z wykładu 4: żeby pokazać $B\notin\mathrm{R}$, redukujemy **znany trudny** język (zwykle $H$) **do** $B$, nigdy odwrotnie.

**Twierdzenie Rice’a (wykład 4)**
Jeśli $\mathcal L\subseteq\mathrm{RE}$ jest nietrywialną własnością ($\mathcal L\ne\emptyset$, $\mathcal L\ne\mathrm{RE}$), to $B_{\mathcal L}=\{\langle M\rangle\mid L(M)\in\mathcal L\}\notin\mathrm{R}$. *Słownie:* żadnej nietrywialnej własności **języka** maszyny nie da się rozstrzygnąć. Daje **tylko** $\notin\mathrm{R}$: nie mówi, czy język jest w RE, coRE ani na którym poziomie hierarchii. Nie dotyczy własności samej maszyny (liczba stanów, osiąganie stanu $q$). Dowód: notatki, wykład 4.

**Hierarchia arytmetyczna**
$\Sigma_0=\Pi_0=\mathrm{R}$, $\Sigma_1=\mathrm{RE}$, $\Pi_1=\mathrm{coRE}$. Język $A$ należy do $\Sigma_i$ ($i\ge1$), jeśli istnieje $B\in\mathrm{R}$ taki, że
$$A=\{x\in\Sigma^*\mid(\exists y_1\in\Sigma^*)(\forall y_2\in\Sigma^*)\dots(Q_i\,y_i\in\Sigma^*)\,[\langle x,y_1,\dots,y_i\rangle\in B]\},$$
 gdzie $Q_i=\exists$ dla $i$ nieparzystego i $Q_i=\forall$ dla parzystego. $\Pi_i=\mathrm{co}\Sigma_i=\{\overline L\mid L\in\Sigma_i\}$.
 *Słownie:* $\Sigma_i$ to $i$ naprzemiennych kwantyfikatorów zaczynając od $\exists$, a potem warunek rozstrzygalny; $\Pi_i$ to samo, ale zaczynając od $\forall$. Liczymy, ile razy zmienia się rodzaj kwantyfikatora. Zmienne wolno brać z $\mathbb N$ zamiast z $\Sigma^*$. Definicja i przykłady: notatki, wykład 6.

**Reguły liczenia kwantyfikatorów**

- Sąsiednie kwantyfikatory tego samego rodzaju łączymy w jeden (para $\langle a,b\rangle$ to jedno słowo): $\forall x\,\forall t \equiv \forall\langle x,t\rangle$.
- Kwantyfikatory **ograniczone** ($\forall x\in\Sigma^{n}$, $\exists S\subseteq\Sigma^n$, $\forall i\le 12$) nie liczą się. Jeśli stoją przy warunku, wciągamy je do rozstrzygalnego środka. Jeśli stoją przed nieograniczonym kwantyfikatorem przeciwnego rodzaju, najpierw ograniczamy ten kwantyfikator wspólną granicą: $(\forall x\in\Sigma^n)(\exists t)\varphi\iff(\exists T)(\forall x\in\Sigma^n)(\exists t\le T)\varphi$.
- „$M$ akceptuje $x$” zapisujemy jako $(\exists k\in\mathbb N)[M(x)\text{ akc. w }k\text{ krokach}]$ (jeden $\exists$), a „$M$ nie akceptuje $x$” jako $(\forall t\in\mathbb N)[M(x)\text{ nie akc. w }t\text{ krokach}]$ (jeden $\forall$).
- Implikację od razu zamieniamy na alternatywę ($|x|\ge t\Rightarrow\dots$ piszemy $|x|\lt t\vee\dots$), bo implikacja „chowa” negację. Negację ($\sim$) przepychamy do środka; zamienia $\exists\leftrightarrow\forall$.
- Wynik musi mieć postać: **najpierw cały ciąg kwantyfikatorów, potem warunek rozstrzygalny**. Kwantyfikator w środku warunku to typowy błąd.
- „Najwęższa klasa” to górne oszacowanie **plus** argument, że niżej się nie da. Naturalne języki są na ogół zupełne w swojej klasie (patrz tabela w ćw. 4).

**$\mathrm{P}$, $\mathrm{NP}$, redukcja wielomianowa**
$\mathrm{P}$: języki rozstrzygane deterministycznie w czasie $O(n^k)$. $\mathrm{NP}$: $L\in\mathrm{NP} \iff$ istnieje weryfikator $V$ działający w czasie wielomianowym i wielomian $p$ takie, że $x\in L\iff\exists c\ (|c|\le p(|x|)\wedge V(x,c)=1)$; $c$ to „świadek/certyfikat”. $A\le^{\mathrm{P}}_m B$: jak $\le_m$, ale $f$ liczona w czasie wielomianowym.

**CNF, kCNF, SAT**
Literał to zmienna $x$ lub jej negacja $\neg x$. Klauzula to alternatywa literałów. CNF to koniunkcja klauzul. kCNF: każda klauzula ma (co najwyżej / dokładnie, zależnie od konwencji) $k$ literałów. SAT-kCNF: czy formuła w kCNF jest spełnialna.

### Ćwiczenia 1 projektowanie maszyn Turinga, domknięcia RE

Projektując MT, najpierw zapisz **algorytm słownie** (co zaznaczam, gdzie wracam), dopiero potem tabelę przejść. Na koniec zrób „ślad” na krótkim słowie.

  _(Ćw. 1 · Zad. 1)_ _(z tablicy)_

#### MT dla poprawnych nawiasowań

Skonstruuj MT dla $L=\{x\in\{(,)\}^* \mid x \text{ jest poprawnie nawiasowane}\}$, $\Sigma=\{(,)\}$, $\Gamma=\{(,),\#,\square\}$.

**[Co to znaczy „poprawnie nawiasowane”]**

$$\begin{aligned}x\in L \iff\ &\#_((x)=\#_)(x)\\ \wedge\ &\#_((u)\ge\#_)(u)\ \ \text{dla każdego prefiksu } u \text{ słowa } x\end{aligned}$$
 *Słownie:* nawiasów obu rodzajów jest tyle samo i czytając od lewej nigdy nie mamy więcej zamkniętych niż otwartych. Przykłady: `(()())`, `()()`, puste słowo są OK; `)(`, `(()`, `())(` nie są.

**▸ Rozwiązanie**

**Pomysł:** w każdej rundzie paruję *pierwszy* nieużyty `(` z *pierwszym* nieużytym `)` na prawo od niego. Otwierający zamazuję na $\square$, zamykający zamieniam na $\#$. Para $i$-ty `(` z $i$-tym `)` istnieje dla każdego $i$ dokładnie wtedy, gdy spełniony jest warunek prefiksowy.

**qs**

Idę w prawo, pomijając $\#$. Widzę `(`: zamazuję go na $\square$ i przechodzę do $q_1$. Widzę `)`: ten zamykający nie ma pary po lewej, więc **odrzucam**. Widzę $\square$ (koniec słowa): wszystko sparowane, **akceptuję**.

**q1**

Szukam pierwszego `)` w prawo (pomijam `(` i $\#$). Znajduję: zamieniam na $\#$, przechodzę do $q_2$. Dochodzę do $\square$: otwierający nie ma pary, **odrzucam**.

**q2**

Wracam w lewo do najbliższego $\square$ (to miejsce ostatnio zamazanego `(`), robię krok w prawo i zaczynam kolejną rundę w $q_s$.

| δ | □ | ( | ) | # |
|---|---|---|---|---|
| qs | qY | □, q1, → | qN | #, qs, → |
| q1 | qN | (, q1, → | #, q2, ← | #, q1, → |
| q2 | □, qs, → | (, q2, ← | nie wystąpi | #, q2, ← |

Dlaczego $q_2$ nie spotka `)`? Między ostatnim $\square$ a właśnie oznaczonym $\#$ maszyna w $q_1$ przeszła tylko po `(` i $\#$.

##### Ślad dla `(())`

  `[( ]( ) ) □`  **qs** start, runda 1

 `□ [( ]# ) □`  **qs** runda 2 (pierwsza para skreślona)

 `□ □ # # [□ ]`  **qs** widzi □ → **qY** akceptuje

Złożoność czasowa $O(n^2)$: $n/2$ rund, każda przejście po taśmie tam i z powrotem.

**[Poprawka względem notatek]**

W notatkach warunek poprawności zapisano jako „$\forall i:\ \mathrm{count}(s[{:}i],\,(\,)\le\mathrm{count}(s[{:}i],\,)\,)$”. Nierówność jest **odwrotnie**: w każdym prefiksie otwierających ma być **co najmniej** tyle, co zamykających ($\ge$). Z $\le$ poprawne byłoby np. `)(`, a `(())` nie. Tabela przejść w notatkach jest dobra (ta sama co wyżej, z $X$ zamiast $\#$).

**[Jak podejść do podobnego zadania]**

- Języki typu „liczba $a$ = liczba $b$” robimy przez **skreślanie par**: znajdź jeden symbol, znajdź partnera, oznacz oba, wróć.
- Do powrotu potrzebny jest **znacznik**; tu jest nim zamazany $\square$ (trik: pierwszy symbol zamieniamy na $\square$, żeby rozpoznać lewy brzeg).
- Zawsze sprawdź słowo puste i najkrótsze błędne słowa (`)`, `(`, `)(`).

  _(Ćw. 1 · Zad. 2)_ _(z tablicy)_

#### Nawiasy na maszynie z taśmą tylko do odczytu

Dwutaśmowa MT: z pierwszej taśmy (słowo $x$) można tylko czytać, druga jest początkowo pusta i dowolna. Jak zrealizować zadanie 1?

**▸ Rozwiązanie**

Nie możemy już skreślać nawiasów na wejściu, więc zapamiętujemy na taśmie 2 **licznik otwartych nawiasów** $c$ = (liczba `(`) − (liczba `)`) w przeczytanym prefiksie. Głowica 1 idzie tylko w prawo, raz.

```
c := 0                     // taśma 2
dla kolejnego symbolu a na taśmie 1:
    jeśli a = '(' :  c := c + 1
    jeśli a = ')' :  jeśli c = 0: odrzuć      // prefiks ma za dużo ')'
                   c := c − 1
akceptuj wtw c = 0           // na końcu wszystko domknięte
```

Dwa warianty pamięci na taśmie 2 (oba były na tablicy):

- **Licznik unarny / stos**: przy `(` dopisz symbol, przy `)` zmaż jeden. Pamięć $O(n)$, czas $O(n)$.
- **Licznik binarny**: inkrementacja i dekrementacja jak w zadaniu 4. Pamięć $O(\log n)$, czas $O(n\log n)$.

Poprawność: to jest dokładnie definicja z zadania 1 (warunek prefiksowy sprawdzamy w momencie czytania każdego `)`, równość liczności na końcu).

**[Wniosek]**

Model „wejście tylko do odczytu + taśma robocza” służy do mierzenia **pamięci**: liczy się tylko taśma robocza. To zadanie pokazuje, że nawiasy da się sprawdzić w pamięci logarytmicznej.

**[Z wykładu]**

Prowadzący (W1) podkreśla, że $Q$ musi być skończony: stan to „linijka programu”, więc nieograniczonego licznika nie wolno trzymać w stanie. Dlatego licznik musi leżeć na taśmie roboczej. W1

  _(Ćw. 1 · Zad. 3)_ _(opracowane)_

#### MT dla $0^{2^n}$

Skonstruuj MT dla $L=\{0^{2^n}\mid n\in\mathbb N\}$, $\Sigma=\{0\}$, $\Gamma=\{0,\#,\square\}$. Czyli słowa złożone z 1, 2, 4, 8, … zer.

**▸ Rozwiązanie**

**Pomysł:** liczba $k$ jest potęgą dwójki wtedy i tylko wtedy, gdy dzieląc ją wielokrotnie przez 2 dojdziemy do 1, nigdy nie trafiając na nieparzystą liczbę większą od 1. Jedno przejście po taśmie **skreśla co drugie zero** (dzieli liczbę zer przez 2) i przy okazji sprawdza parzystość.

Pierwsze zero zamieniamy na $\square$, żeby rozpoznać lewy koniec (jak w zad. 1). To zero wciąż „liczy się” jako jedno z zer, nie skreślamy go w sensie podziału.

| δ | 0 | # | □ | znaczenie stanu |
|---|---|---|---|---|
| q1 | □, q2, → | qN | qN | start, zaznacz lewy koniec |
| q2 | #, q3, → | #, q2, → | qY | zostało dokładnie 1 zero? |
| q3 | 0, q4, → | #, q3, → | □, q5, ← | parzysta liczba zer w tym przejściu |
| q4 | #, q3, → | #, q4, → | qN | nieparzysta, skreślaj co drugie |
| q5 | 0, q5, ← | #, q5, ← | □, q2, → | powrót do lewego końca |

**Jak czytać:** w $q_2$ pierwsze napotkane zero (poza zamazanym) skreślamy, a potem $q_3/q_4$ naprzemiennie „przepuszczają” i skreślają zera. Jeśli przejście kończy się w $q_4$ (nieparzysta liczba zer, większa niż 1), odrzucamy. Jeśli w $q_2$ od razu widać koniec, zostało jedno zero: akceptujemy.

##### Ślady

- `0`: $q_1$ zamazuje, $q_2$ widzi $\square$ → akceptuje ($1=2^0$).
- `000`: $\square\,\#\,0$ i w $q_4$ koniec → odrzuca.
- `0000`: przejście 1 daje $\square\#0\#$, przejście 2 daje $\square\#\#\#$, przejście 3: $q_2$ dochodzi do $\square$ → akceptuje.

Czas $O(n\log n)$: $\log n$ przejść po $O(n)$ kroków.

**Różnica względem tablicy:** na tablicy było $L_a=\{0^{2^n}\mid n\ge1\}$, czyli bez słowa `0`. Wystarczy jeden nowy stan $q_2'$ używany tylko w pierwszym przejściu: $\delta(q_1,0)=(\square,q_2',\rightarrow)$, a $q_2'$ na $\square$ **odrzuca** (słowo miało jedno zero), na $0$ i $\#$ działa jak $q_2$. Kolejne przejścia wracają przez $q_5$ do zwykłego $q_2$.

**[Wskazówka]**

Gdy język mówi o długości w postaci funkcji ($2^n$, $n^2$, $n!$), szukaj operacji, którą MT robi łatwo na unarnym zapisie: dzielenie przez 2 to „skreśl co drugi”, porównanie to „skreślaj parami”.

  _(Ćw. 1 · Zad. 4)_ _(opracowane)_

#### Inkrementator i dekrementator binarny

Zrealizuj inkrementator i dekrementator binarny MT. W notatkach były dwa warianty: taśma nieskończona w lewo oraz taśma z lewym końcem, gdzie liczbę zapisuje się od najmniej znaczącego bitu (LSB) i w razie potrzeby wydłuża w prawo.

**▸ Rozwiązanie**

**Arytmetyka:** $+1$ zamienia końcowe jedynki na zera, a pierwsze zero (licząc od LSB) na jedynkę: $1011\,\mathbf{0111}+1=1011\,\mathbf{1000}$. $-1$ robi odwrotnie: końcowe zera na jedynki, pierwszą jedynkę na zero.

##### Wariant A: zapis MSB…LSB, głowica na ostatniej cyfrze (LSB), taśma nieskończona w lewo

| inc | 0 | 1 | □ |
|---|---|---|---|
| qi | 1, qY, ← | 0, qi, ← | 1, qY, ← |

| dec | 0 | 1 | □ |
|---|---|---|---|
| qd | 1, qd, ← | 0, qY, ← | qN (było 0) |

W inc trafienie na $\square$ oznacza, że wszystkie cyfry były jedynkami (np. $111+1=1000$): dopisujemy nową jedynkę z lewej. Taśma nieskończona w lewo pozwala na to bez przesuwania.

##### Wariant B: lewy koniec taśmy, zapis od LSB (LSB w komórce 0), głowica na początku

| inc | 0 | 1 | □ |
|---|---|---|---|
| qi | 1, qY, → | 0, qi, → | 1, qY, → |

| dec | 0 | 1 | □ |
|---|---|---|---|
| qd | 1, qd, → | 0, qY, → | qN (było 0) |

Ta sama logika, tylko kierunek $\rightarrow$. Liczba „rośnie” w prawo, więc przepełnienie ($\square$ w inc) po prostu dopisuje bit na końcu. Dlatego przy lewym końcu taśmy wygodnie trzymać liczbę od LSB: nie trzeba niczego przesuwać.

Uwaga praktyczna: dekrementacja może zostawić wiodące zero (np. $1000-1=0111$); zwykle się to akceptuje, a jeśli nie, dodaje się jeden stan, który zmazuje najbardziej znaczące zero.

**[Po co to jest]**

Licznik binarny to cegiełka do innych konstrukcji, np. zad. 2 (licznik nawiasów w pamięci $O(\log n)$). Koszt pojedynczej inkrementacji to $O(\text{liczba bitów})$, ale zamortyzowany koszt ciągu inkrementacji to $O(1)$.

  _(Ćw. 1 · Zad. 5)_ _(opracowane)_

#### MT dla $\{xx \mid x\in\{0,1\}^*\}$

$\Sigma=\{0,1\}$, $\Gamma=\{0,1,A,B,a,b,\#,\square\}$. Słowo ma być „kwadratem”: druga połowa jest kopią pierwszej (np. `0101`, `1111`, puste słowo; nie: `0110`, `010`).

**▸ Rozwiązanie**

**Dwie fazy.** Faza 1 znajduje środek słowa, zaznaczając na przemian pierwszy nieoznaczony symbol z lewej wielką literą ($0\to A,\ 1\to B$) i ostatni z prawej małą literą ($0\to a,\ 1\to b$). Wielkie litery = pierwsza połowa, małe = druga. Faza 2 porównuje $i$-ty symbol pierwszej połowy z $i$-tym symbolem drugiej.

| δ | 0 | 1 | A / B | a | b | # | □ |
|---|---|---|---|---|---|---|---|
| Faza 1: szukanie środka |  |  |  |  |  |  |  |
| q0 | A, qR, → | B, qR, → | – | a, qM, ← | b, qM, ← | – | qY (ε) |
| qR | 0, qR, → | 1, qR, → | – | a, qL, ← | b, qL, ← | – | □, qL, ← |
| qL | a, qB, ← | b, qB, ← | qN (nieparzysta) | – | – | – | – |
| qB | 0, qB, ← | 1, qB, ← | bez zmian, q0, → | – | – | – | – |
| Faza 2: porównywanie |  |  |  |  |  |  |  |
| qM | – | – | bez zmian, qM, ← | – | – | – | □, qC, → |
| qC | – | – | A: □, qa, → B: □, qb, → | – | – | qY | – |
| qa | – | – | bez zmian, qa, → | #, qret, ← | qN | #, qa, → | – |
| qb | – | – | bez zmian, qb, → | qN | #, qret, ← | #, qb, → | – |
| qret | – | – | bez zmian, qret, ← | – | – | #, qret, ← | □, qC, → |

**1**

**$q_0\to q_R\to q_L\to q_B$:** oznaczam skrajny lewy wielką literą, biegnę na prawo do końca (lub do pierwszej małej litery), cofam się o jeden i oznaczam go małą literą, wracam do ostatniej wielkiej litery. Jeśli w $q_L$ zamiast cyfry widzę wielką literę, to po lewej i prawej „zabrakło” symbolu: długość nieparzysta, odrzucam.

**2**

Gdy $q_0$ zobaczy małą literę, wszystko jest oznaczone i jesteśmy dokładnie na środku. $q_M$ wraca na początek słowa.

**3**

**$q_C$:** bierze najbardziej lewą wielką literę, zamazuje ją na $\square$ i „pamięta w stanie”, czy to było $A$ ($q_a$) czy $B$ ($q_b$). Idzie w prawo za wielkie litery i już porównane $\#$, do pierwszej małej litery. Zgodność: zamienia na $\#$ i wraca ($q_{ret}$) do najbliższego $\square$. Niezgodność: odrzuca.

**4**

Gdy $q_C$ widzi $\#$, wszystkie wielkie litery zostały zużyte. Połowy mają równą długość, więc wszystkie małe też są porównane: akceptuję.

**[Założenie: taśma w obie strony]**

Ta tabela korzysta z $\square$ na lewo od słowa ($q_M$ i $q_{ret}$ go szukają), więc zakłada taśmę nieskończoną w obie strony, co na ćwiczeniach jest dozwolone. Na taśmie jednostronnej z wykładu $q_M$ zapętliłby się w komórce 0 (ruch w lewo z komórki 0 nie przesuwa głowicy). Wersja jednostronna: w $q_0$ pierwszy symbol oznacz kropkowaną wielką literą $\dot A/\dot B$; $q_M$ na $\dot A/\dot B$ przechodzi do $q_C$ bez ruchu w lewo ($q_C$ traktuje $\dot A$ jak $A$), a $q_{ret}$ zatrzymuje się na pierwszym $\square$ albo na $\dot A/\dot B$.

##### Ślad dla `0101`

  `□ A B [a ]b □`  koniec fazy 1: **q0** widzi małą literę → **qM**

 `□ □ B [# ]b □`  **qa**: A pasuje do a ✓

 `□ □ □ # [# ]□`  **qb**: B pasuje do b ✓, potem **qC** widzi # → akceptuje

**Różnica względem tablicy:** na tablicy było $L_c=\{xx\mid x\in\{a,b,c\}^*\}$. Konstrukcja jest ta sama, tylko każdy symbol ma swoją wielką i małą wersję ($a\to A/a'$, $b\to B/b'$, $c\to C/c'$) i są trzy gałęzie porównywania zamiast dwóch.

**[Wzorzec]**

„Pamięć” MT to stan: żeby przenieść symbol z jednego miejsca w drugie, rozgałęziamy stan ($q_a$ / $q_b$). Środek słowa znajdujemy, „zjadając” je z obu końców naraz. Ten sam schemat działa dla $ww^R$ (palindromy) i $a^nb^nc^n$.

  _(Ćw. 1 · z tablicy: Zad. 1 c.d. b))_ _(opracowane)_

#### MT sprawdzająca dodawanie binarne

Zadanie z listy na tablicy (nie ma go w PDF): skonstruuj MT dla

$$L_b=\{\ \mathrm{bin}(x)\,\#\,\mathrm{bin}(y)\,\#\,\mathrm{bin}(x+y)\ \mid\ x,y\ge0\ \}$$

czyli słów postaci „liczba # liczba # ich suma”, wszystko binarnie, np. `101#11#1000` (5 + 3 = 8).

**▸ Rozwiązanie**

**Pomysł:** dodajemy „pisemnie”, od najmniej znaczących bitów (od prawej), trzymając **przeniesienie w stanie**. W każdej rundzie bierzemy ostatni nieużyty bit z każdej z trzech liczb, sprawdzamy jeden wiersz dodawania i oznaczamy te bity jako użyte (np. $0\to\dot0$, $1\to\dot1$).

**0**

Sprawdź format: dokładnie dwa znaki $\#$, trzy niepuste bloki z $\{0,1\}$. Jeśli nie, odrzuć.

**1**

Idź do ostatniego nieoznaczonego bitu bloku $x$ (tuż przed pierwszym $\#$ lub przed już oznaczonymi). Zapamiętaj go w stanie jako $a$ i oznacz. Jeśli w bloku nie ma już nieoznaczonych bitów, przyjmij $a=0$.

**2**

Tak samo z blokiem $y$: bit $b$. Teraz stan „wie” $s=a+b+c$, gdzie $c$ to przeniesienie ($s\in\{0,1,2,3\}$).

**3**

Idź do ostatniego nieoznaczonego bitu bloku $z$. Jeśli go nie ma albo nie równa się $s \bmod 2$, **odrzuć**. Inaczej oznacz go i ustaw nowe przeniesienie $c:=\lfloor s/2\rfloor$.

**4**

Wróć na początek i powtórz. Gdy w $x$ i $y$ nie ma już bitów i $c=0$: akceptuj, jeśli w $z$ też nie zostało nic. Jeśli $c=1$, musi zostać dokładnie jeden bit $1$ w $z$.

**Ile stanów?** Stan to para (faza, informacja), gdzie informacja to przeniesienie $c\in\{0,1\}$ i częściowa suma $s\in\{0,\dots,3\}$. To skończenie wiele kombinacji, więc to poprawna MT. Czas $O(n^2)$: $O(n)$ rund, każda przechodzi po taśmie.

##### Przykład: 101 # 11 # 1000

| runda | a | b | c (stare) | s | bit z (oczekiwany) | c (nowe) |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 2 | 0 ✓ | 1 |
| 2 | 0 | 1 | 1 | 2 | 0 ✓ | 1 |
| 3 | 1 | 0 (brak) | 1 | 2 | 0 ✓ | 1 |
| 4 | 0 (brak) | 0 (brak) | 1 | 1 | 1 ✓ | 0 |

Po rundzie 4 wszystkie bloki są zużyte, przeniesienie 0: akceptuje.

Jeśli umowa dopuszcza wiodące zera, w kroku 4 zamiast „w $z$ nie zostało nic” sprawdzamy „w $z$ zostały same zera” (a przy $c=1$: najpierw bit 1, potem same zera); dla $x$ i $y$ nic nie trzeba zmieniać. Jeśli umowa nie dopuszcza wiodących zer, w kroku 0 odrzucamy bloki zaczynające się od 0 (poza samym „0”).

**[Wzorzec]**

Arytmetykę na MT robimy jak na kartce: cyfra po cyfrze, a to, co trzeba „pamiętać w głowie” (przeniesienie, zapamiętana cyfra), trzymamy w stanie. Wolno, bo tego jest skończenie wiele.

  _(Ćw. 1 · z tablicy: Zad. 1 c.d. d))_ _(opracowane)_

#### MT dla palindromów nad {a, b, c}

$L_d=\{x\mid x=x^R,\ x\in\{a,b,c\}^*\}$, gdzie $x^R$ to $x$ czytane od tyłu (np. `abcba`, `acca`, puste słowo).

**▸ Rozwiązanie**

**Pomysł:** porównujemy pierwszy z ostatnim, zjadając słowo z obu końców. Pierwszy symbol „zabieramy w stanie” (trzy gałęzie: $q_a,q_b,q_c$).

| δ | a | b | c | □ |
|---|---|---|---|---|
| q0 | □, qa, → | □, qb, → | □, qc, → | qY |
| qa | a, qa, → | b, qa, → | c, qa, → | □, qa', ← |
| qa' | □, qL, ← | qN | qN | qY |
| qL | a, qL, ← | b, qL, ← | c, qL, ← | □, q0, → |

Wiersze $q_b,q_b'$ i $q_c,q_c'$ są analogiczne do $q_a,q_a'$ (w $q_b'$ akceptowany jest tylko symbol $b$, w $q_c'$ tylko $c$).

- $q_0$: zamaż pierwszy symbol i zapamiętaj go w stanie. Pusta taśma: wszystko sparowane, akceptuj.
- $q_a$: idź na koniec, potem krok w lewo ($q_a'$).
- $q_a'$: ostatni symbol musi być $a$: zamaż i wracaj ($q_L$). Jeśli to $\square$, to zamazany symbol był środkowym (słowo nieparzystej długości): akceptuj.
- $q_L$: wróć do lewego $\square$ i zacznij kolejną rundę.

Czas $O(n^2)$. To ta sama technika co w zad. 5 ($xx$), tylko porównujemy „na krzyż”.

  _(Ćw. 1 · z tablicy / notatek: Zad. 2)_ _(z notatek)_

#### MT dla $\{a^nb^mc^{n\cdot m}\mid n,m\ge1\}$

Napisz MT akceptującą $L=\{a^nb^mc^{n\cdot m}\mid n,m\ge1\}$. Przykłady: `abc`, `aabbcccc` (2·2 = 4) są w $L$; `a`, `abcc`, `bc`, `abcbc` nie.

**▸ Rozwiązanie**

**Pomysł: mnożenie jako podwójna pętla.** Dla każdego $a$ przechodzimy po wszystkich $b$ i za każde $b$ skreślamy jedno $c$. Po jednej rundzie skreślonych jest $m$ symboli $c$, po $n$ rundach $n\cdot m$. Na końcu nie może zostać żadne nieskreślone $c$.

Oznaczenia: $A$ = zużyte $a$, $B$ = $b$ użyte w *bieżącej* rundzie (po rundzie wraca na $b$), $C$ = skreślone $c$. $\Gamma=\{a,b,c,A,B,C,\square\}$.

| δ | a | b | c | A | B | C | □ |
|---|---|---|---|---|---|---|---|
| qs | A, q1, → | qN | qN | – | – | – | qN |
| q1 | a, q1, → | B, q2, → | c, q4, ← | – | B, q1, → | C, q4, ← | qN |
| q2 | qN | b, q2, → | C, q3, ← | – | – | C, q2, → | qN |
| q3 | – | b, q3, ← | – | – | B, q1, → | C, q3, ← | – |
| q4 | a, q4, ← | b, q4, ← | – | A, q0, → | b, q4, ← | – | – |
| q0 | A, q1, → | b, q5, → | qN | – | – | – | – |
| q5 | qN | b, q5, → | qN | – | – | C, q6, → | qN |
| q6 | qN | qN | qN | – | – | C, q6, → | qY |

**qs**

Słowo musi zaczynać się od $a$ ($n\ge1$). Oznacz je $A$ i zacznij pierwszą rundę.

**q1**

Idź w prawo po $a$ i już użytych $B$ do następnego $b$; oznacz go $B$ i idź szukać $c$ ($q_2$). Jeśli zamiast $b$ trafisz na $c$/$C$, wszystkie $b$ w tej rundzie są użyte: koniec rundy ($q_4$).

**q2**

Idź w prawo po $b$ i skreślonych $C$ do pierwszego $c$; skreśl je ($C$) i wracaj ($q_3$). Brak $c$ ($\square$): za mało $c$, odrzuć. Litera $a$ po $b$: zły format, odrzuć.

**q3**

Wracaj w lewo do ostatniego $B$, krok w prawo, z powrotem do $q_1$.

**q4**

Koniec rundy: idź w lewo, przywracając $B\to b$ (żeby w następnej rundzie znów przejść po wszystkich $b$), aż do ostatniego $A$; krok w prawo do $q_0$.

**q0**

Kolejne $a$? Oznacz i nowa runda. Widzisz $b$? Wszystkie $a$ zużyte, przejdź do kontroli końcowej.

**q5, q6**

Kontrola końcowa: po $A$-kach mają być same $b$, potem same $C$, potem koniec. Nieskreślone $c$ (za dużo $c$), $b$ po $C$ albo brak $C$ ($m=0$) daje odrzucenie.

##### Ślad dla `aabbcccc` (początek i koniec)

  `A a [b ]b c c c c`  **q1** runda 1: znalazłem pierwsze b

 `A a B B [C ]C c c`  **q1** oba b użyte, 2 c skreślone → **q4** przywraca b

 `A [A ]b b C C c c`  runda 2 dla drugiego a

 `A A [b ]b C C C C`  **q0** widzi b → kontrola **q5, q6** → akceptuje

Czas $O(n\cdot m\cdot|x|)$, czyli $O(|x|^2)$ (bo $nm\le|x|$).

**[Uwaga do tabeli z notatek]**

W notatkach (i na tablicy) jest tabela z kropkowanymi symbolami $\dot A,\dot B,\dot C$ i stanami $q_b,q_c,q_r,q_B,q_A$. Pomysł jest ten sam, ale tabela jest częściowo nieczytelna i nie umiałem jej w całości zweryfikować (np. przy pierwszym skreślonym $c$ stan powrotu wydaje się trafiać na niezaznaczone $b$, dla którego wpisano $q_N$). Dlatego powyżej jest własna tabela, sprawdzona ręcznie na `abc`, `aabcc` i `aabbcccc`.

**[Wzorzec]**

Mnożenie = pętla w pętli. Zewnętrzny licznik zużywamy na stałe ($a\to A$), wewnętrzny oznaczamy tymczasowo i **przywracamy** po każdej rundzie ($B\to b$). Na końcu zawsze sprawdź, czy nic nie zostało ($c$ bez pary) i czy format był poprawny.

  _(Ćw. 1 · Zad. 6 i 7)_ _(z tablicy)_

#### Czy RE jest zamknięte na przecięcie i sumę?

Niech $L_1,L_2\in\mathrm{RE}$. Czy $L_1\cap L_2\in\mathrm{RE}$? Czy $L_1\cup L_2\in\mathrm{RE}$?

**▸ Rozwiązanie**

Odpowiedź: tak i tak.

Mamy $M_1$ akceptującą $L_1$ i $M_2$ akceptującą $L_2$. Obie mogą się zapętlać na słowach spoza swoich języków.

##### Przecięcie: uruchamiamy kolejno

```
M∩(x):
    uruchom M1(x);  jeśli odrzuciła: odrzuć
    uruchom M2(x);  jeśli zaakceptowała: akceptuj, inaczej odrzuć
```

Tabela wyników (jak na tablicy): akceptujemy tylko, gdy obie akceptują. Jeśli któraś się zapętli, to $x$ nie należy do jej języka, więc i tak $x\notin L_1\cap L_2$, a zapętlenie jest dozwolone. Zatem $L(M_\cap)=L_1\cap L_2$.

| M1 \ M2 | akc. | odrz. | pętla |
|---|---|---|---|
| akc. | akc. | odrz. | pętla |
| odrz. | odrz. | odrz. | odrz. |
| pętla | pętla | pętla | pętla |

Na tablicy była też implementacja na jednej taśmie: kopiujemy $x$ za separator $\#$, na pierwszej kopii symulujemy $M_1$, na drugiej $M_2$. Ważne, by stany obu maszyn były rozłączne (indeksy $q_{1,i}$, $q_{2,i}$). $M_1$ może zużyć więcej komórek niż $|x|$: gdy jej symulacja dojdzie do $\#$, przesuwamy $\#$ i całą drugą kopię o jedno pole w prawo (jak przy rozsuwaniu w symulacji k taśm). Prościej: maszyna 2-taśmowa (kopia $x$ na taśmie 2) i twierdzenie z W2.

##### Suma: uruchamiamy naprzemiennie (przeplatanie)

Uruchomienie kolejno **nie działa**: jeśli $x\in L_2\setminus L_1$ i $M_1$ się na $x$ zapętli, nigdy nie dojdziemy do $M_2$.

```
M∪(x):
    dla k = 1, 2, 3, …:
        jeśli M1(x) akc. w k krokach lub M2(x) akc. w k krokach: akceptuj
        jeśli obie już odrzuciły:            odrzuć
```

W notatkach jest wersja bez drugiego `jeśli` i tabela wyników, w której para (odrzuca, odrzuca) daje zapętlenie. To też jest poprawne (zapętlenie na słowie spoza języka jest dozwolone); dopisanie „obie odrzuciły → odrzuć” tylko usuwa jedno niepotrzebne zapętlenie.

Jeśli $x\in L_1\cup L_2$, to któraś maszyna akceptuje w pewnej liczbie kroków $t$, więc w iteracji $k=t$ zaakceptujemy. Jeśli $x\notin L_1\cup L_2$, żadna nie zaakceptuje, więc my też nie. Zatem $L(M_\cup)=L_1\cup L_2$.

**[Najważniejszy trik kursu]**

**Przeplatanie (dovetailing):** gdy trzeba „czekać na kilka rzeczy naraz”, z których każda może się nie skończyć, symuluj wszystkie po $k$ kroków dla $k=1,2,3,\dots$. Pojawi się w zadaniach o $\mathrm{R}=\mathrm{RE}\cap\mathrm{coRE}$, enumeratorach, redukcjach i separacji.

**[Z wykładu]**

Na W3 padło twierdzenie: $\mathrm{RE}$, $\mathrm{R}$ i $\mathrm{coRE}$ są zamknięte na $\cup$, $\cap$, konkatenację i gwiazdkę, a na dopełnienie **tylko** $\mathrm{R}$. Na W2 prowadzący podkreślił, że słowa spoza języka mogą być odrzucane „przez działanie w nieskończoność”; stąd przy sumie trzeba przeplatać symulacje. Samo przeplatanie (dovetailing) prowadzący pokazał na W3 przy enumeratorach i przy $\mathrm{R}=\mathrm{RE}\cap\mathrm{coRE}$. W3

### Ćwiczenia 2 rozstrzygalność, równoważność modeli

  _(Ćw. 2 · Zad. 1)_ _(z tablicy)_

#### Siódemki w rozwinięciu π

$$L=\{\,0^n \mid W(n)\,\}$$

gdzie $W(n)$: „w rozwinięciu liczby $\pi$ przy podstawie 17 występuje $n$ siódemek pod rząd”. Czy $L\in\mathrm{R}$?

**▸ Rozwiązanie**

Odpowiedź: tak, $L\in\mathrm{R}$, choć nie wiemy, która maszyna go rozstrzyga.

**1**

**Obserwacja:** jeśli gdzieś jest $n$ siódemek pod rząd, to jest też $m$ siódemek pod rząd dla każdego $m\le n$. Zatem $L$ jest „zamknięty w dół”: $0^n\in L\Rightarrow 0^m\in L$ dla $m\le n$.

**2**

**Przypadek 1:** dla każdego $n$ jest gdzieś ciąg $n$ siódemek. Wtedy $L=\{0\}^*$ i rozstrzyga go maszyna `M(x): akceptuj` (wejście ma tylko zera).

**3**

**Przypadek 2:** istnieje największe $n_{\max}$ takie, że $n_{\max}$ siódemek pod rząd występuje. Wtedy $L=\{0^n\mid n\le n_{\max}\}$ i rozstrzyga go `M(x): jeśli |x| ≤ nmax akceptuj, inaczej odrzuć`. Liczba $n_{\max}$ to **stała** wpisana w maszynę (zależy od π, 17 i 7, nie od wejścia).

**4**

Jeden z przypadków zachodzi, a w każdym istnieje maszyna rozstrzygająca. Więc $L\in\mathrm{R}$.

**Różnica względem tablicy:** na tablicy było „w 37-kowym rozwinięciu liczby $e$ występuje $n$ kolejnych cyfr 7” i język $\{a^n\mid\dots\}$. Rozwiązanie jest identyczne: podstawa, liczba i cyfra nie mają znaczenia, liczy się tylko „zamknięcie w dół” i dwa przypadki.

**[Pułapka]**

„$L\in\mathrm{R}$” znaczy „**istnieje** algorytm”, a nie „znamy algorytm”. Dowód niekonstruktywny przez przypadki jest w pełni poprawny. Naiwne podejście „generuj cyfry π i szukaj” daje tylko $L\in\mathrm{RE}$ (na słowach spoza $L$ szukałoby w nieskończoność).

  _(Ćw. 2 · Zad. 2)_ _(z tablicy)_

#### Taśma nieskończona w obie strony

Pokaż, że język jest akceptowany przez standardową MT (taśma z lewym końcem) wtedy i tylko wtedy, gdy jest akceptowany przez MT z taśmą nieskończoną w obie strony.

**[Jak dowodzi się równoważności modeli]**

Dwa kierunki: każda maszyna modelu A ma symulującą ją maszynę modelu B, i odwrotnie. „Symuluje” = akceptuje te same słowa (i zapętla się na tych samych). Wystarczy opisać, jak jeden krok symulowanej maszyny wykonuje się kilkoma krokami symulującej.

**▸ Rozwiązanie**

##### Kierunek I: standardowa $M$ symulowana przez $M'$ z taśmą w obie strony

$M'$ najpierw wpisuje znacznik $\#\notin\Gamma$ tuż na lewo od wejścia: `… □ # a1 … an □ …`. Potem działa dokładnie jak $M$. Jedyna różnica: w standardowej MT ruch w lewo z komórki 0 zostawia głowicę w miejscu. Więc gdy $M'$ wejdzie na $\#$, wraca w prawo bez zmiany stanu:

$$\forall q\in Q,\ \alpha\in\Gamma:\ \delta'(\alpha,q)=\delta(\alpha,q),\qquad \forall q\in Q:\ \delta'(\#,q)=(\#,q,\rightarrow).$$

##### Kierunek II: $M$ z taśmą w obie strony symulowana przez standardową $M'$

**Sposób z tablicy (przesuwanie):** $M'$ trzyma na taśmie `# a1 … an $`, gdzie $\#$ to lewy, a $\$ $ prawy brzeg używanego fragmentu. Działa jak $M$, z dwoma wyjątkami:

- trafiając na $\#$ (czyli $M$ chce wyjść na lewo poza dotychczasowy fragment), przesuwa całą zawartość o 1 w prawo i w zwolnione miejsce wpisuje $\square$; głowica staje na tym $\square$, stan symulowany się nie zmienia (pamiętamy go w stanie $M'$);
- trafiając na $\$ $, przesuwa $\$ $ o 1 w prawo i na jego miejsce wpisuje $\square$.

**Konwersja wejścia (iii):** na starcie $M'$ przesuwa wejście o jedno pole w prawo (pamiętając w stanie jeden przenoszony symbol), wpisuje $\#$ w komórce 0 i $\$ $ za ostatnim symbolem, wraca na komórkę 1 i przechodzi do stanu startowego $M$. Dla $x=\varepsilon$ powstaje `# □ $`.

**Sposób alternatywny (składanie taśmy):** komórka $i\ge0$ taśmy $M'$ ma dwie ścieżki: górna trzyma komórkę $i$ taśmy $M$, dolna komórkę $-i-1$. W stanie $M'$ pamiętamy dodatkowo bit „jestem na górze / na dole”. Na dolnej ścieżce kierunki ruchu są odwrócone, a w komórce 0 przełączamy ścieżkę. Alfabet $M'$ to $\Gamma\times\Gamma$ (plus znacznik komórki 0), co jest nadal skończone. Konwersja wejścia: przechodzimy po wejściu, zamieniając $a$ na parę $(a,\square)$, w komórce 0 stawiamy wersję ze znacznikiem i wracamy na początek.

W obu kierunkach maszyna symulująca akceptuje dokładnie wtedy, gdy symulowana. Języki są te same.

**[Na kolokwium]**

Opisz (1) jak kodujesz taśmę jednego modelu na taśmie drugiego, (2) jak tłumaczysz jeden ruch, (3) co robisz na „brzegach”. Tabelę przejść wystarczy podać dla przypadków specjalnych (jak $\delta'(q,\#)$ wyżej).

**[Z wykładu]**

Prowadzący oczekuje przy każdej symulacji tego samego schematu (W2, dowód k taśm = 1 taśma): **(i)** jak reprezentujesz konfigurację symulowanej maszyny, **(ii)** jak wykonujesz jeden jej krok, **(iii)** jak przerabiasz wejście na tę reprezentację, plus jawny argument, że w stanie trzymasz tylko ograniczoną informację. $\Gamma'$ wystarczy opisać słownie, tabel nie trzeba. Przydatny jest „sztuczny blank” $\boxdot$ do pustych pól wewnątrz zapisu. W2

  _(Ćw. 2 · Zad. 3)_ _(opracowane)_

#### Taśma dwuwymiarowa

Pokaż równoważność standardowej MT i MT z taśmą 2D (ruchy $\leftarrow,\rightarrow,\uparrow,\downarrow$).

**▸ Rozwiązanie**

##### Standardowa → 2D

Maszyna 2D używa tylko jednego wiersza i nigdy nie rusza się w górę ani w dół. Lewy koniec oznaczamy jak w zad. 2.

##### 2D → standardowa

W każdej chwili maszyna 2D odwiedziła skończenie wiele komórek, więc mieszczą się one w prostokącie $h\times w$. Standardowa $M'$ zapisuje ten prostokąt **wiersz po wierszu**, wiersze oddzielone $\#$:

$ r1,1 … r1,w # r2,1 … r2,w # … # rh,1 … rh,w $

Pozycję głowicy 2D zaznaczamy „kropką” nad symbolem (alfabet $\Gamma\cup\dot\Gamma$). Jeden krok 2D:

- **←/→**: przesuń kropkę o jedną komórkę w obrębie wiersza.
- **↓**: komórka niżej leży dokładnie $w+1$ pozycji dalej. Odmierzamy to, zaznaczając po kolei komórki bieżącego wiersza **na lewo** od kropki i tyle samo komórek następnego wiersza od jego początku (zygzakiem, jak przy porównywaniu w zad. 5); pierwsza niezaznaczona komórka następnego wiersza jest celem. Na koniec zdejmujemy znaczniki. **↑** analogicznie z poprzednim wierszem.
- **Wyjście poza prostokąt**: w dół/górę dopisujemy nowy wiersz $w$ pustych komórek; w lewo/prawo dopisujemy $\square$ na początku/końcu *każdego* wiersza (przesuwając resztę taśmy).

**Konwersja wejścia (iii):** $M'$ przesuwa wejście o jedno pole w prawo, wstawia $\$ $ przed nim i za nim i stawia kropkę nad pierwszym symbolem; to prostokąt $1\times n$ (dla $x=\varepsilon$: `$ □̇ $`).

Każdy krok 2D kosztuje wielomianowo wiele kroków $M'$, więc akceptowany język się nie zmienia (zmienia się tylko czas, co tu nie ma znaczenia).

Wersja prostsza do opisu: $M'$ wielotaśmowa trzyma listę trójek $(x,y,\text{symbol})$ odwiedzonych komórek i współrzędne głowicy binarnie; przed każdym krokiem szuka na liście trójki z bieżącymi współrzędnymi. Wielotaśmowa MT jest równoważna standardowej.

**[Z wykładu]**

Ten sam schemat (i)–(iii) co w dowodzie k taśm = 1 taśma. Wolno też najpierw zbudować maszynę wielotaśmową (np. osobna taśma na współrzędne) i powołać się na twierdzenie z W2, że jest równoważna jednotaśmowej. W2

  _(Ćw. 2 · z tablicy: Zad. 1 b))_ _(z tablicy)_

#### Maszyna ze skokiem na początek taśmy

Zadanie z tablicy (nie ma go w PDF): pokaż równoważność standardowej MT (SMT) i maszyny, która zamiast ruchu w lewo ma **skok na początek taśmy**. Ruchy: $\rightarrow$ (o jedną komórkę w prawo) oraz $\textsf{RESET}$ (głowica wraca do komórki 0).

**▸ Rozwiązanie**

##### I. SMT symuluje maszynę ze skokiem

Na początku SMT wpisuje znacznik $\#$ w komórce 0 (przesuwając wejście o jedno pole w prawo). Ruch $\rightarrow$ wykonuje tak samo. Skok $\textsf{RESET}$ wykonuje, idąc w lewo aż do $\#$, po czym robi jeden krok w prawo. W tym czasie stan symulowanej maszyny jest pamiętany w stanie SMT (np. $q_{j,\leftarrow}$ = „wracam, potem będę w $q_j$”):

$$\delta'(\alpha,\ q_{j,\leftarrow})=(\alpha,\ q_{j,\leftarrow},\ \leftarrow),\qquad \delta'(\#,\ q_{j,\leftarrow})=(\#,\ q_j,\ \rightarrow).$$

##### II. Maszyna ze skokiem symuluje SMT

Ruch w prawo jest taki sam. Trudny jest ruch **o jedną komórkę w lewo**, bo umiemy tylko skoczyć na sam początek. Robimy to dwoma znacznikami (na tablicy: $\Delta$ i kropka):

**1**

Oznacz bieżącą komórkę $i$ znacznikiem $\Delta$ (rozszerzamy alfabet: $\Gamma\cup\Gamma^\Delta\cup\dot\Gamma$).

**2**

Skocz na początek. Jeśli komórka 0 ma $\Delta$, zdejmij go i kontynuuj symulację w komórce 0 (ruch w lewo z komórki 0 zostawia głowicę w miejscu). W przeciwnym razie oznacz komórkę 0 kropką.

**3**

Z komórki z kropką zrób krok w prawo. Jeśli tam jest $\Delta$, to **kropka stoi dokładnie na komórce $i-1$**: zdejmij $\Delta$ (głowica właśnie na nim stoi), skocz na początek, idź w prawo do kropki, zdejmij ją i kontynuuj symulację w tej komórce.

**4**

Jeśli nie, postaw na bieżącej komórce drugą kropkę, skocz na początek, idź w prawo do pierwszej (starej) kropki i ją zdejmij, przejdź dalej do jedynej już kropki i wróć do kroku 3. Pozycja kropki jest wtedy „zapisana na taśmie”, więc po każdym skoku na początek łatwo ją odnaleźć, idąc w prawo.

Jeden ruch w lewo kosztuje $O(i^2)$ kroków, ale język się nie zmienia. W obu kierunkach maszyna symulująca akceptuje dokładnie wtedy, gdy symulowana.

**[Wzorzec]**

Gdy model „nie umie” jakiegoś ruchu, zapisz pozycję na taśmie znacznikiem i odtwórz ją dozwolonymi ruchami. Liczy się tylko to, że da się, nie jak szybko.

  _(Ćw. 2 · z tablicy: Zad. 1 d))_ _(brak rozwiązania)_

#### Maszyna „chlapiąca atramentem” z taśmą nieskończoną w obie strony

**[Do uzupełnienia]**

Ten podpunkt był na liście na tablicy, ale na zdjęciach nie ma ani jego rozwiązania, ani definicji modelu (co dokładnie robi „chlapnięcie”). Żeby nie zgadywać, zostawiam tylko ogólny schemat: dowód równoważności robi się tak samo jak w zad. 2 i zad. 1 b), czyli pokazujemy symulację w obie strony i opisujemy, jak przetłumaczyć jeden krok.

  _(Ćw. 2 · Zad. 4 i 5)_ _(z tablicy)_

#### Czy z $A\cup B\in\mathrm{R}$ lub $A\cap B\in\mathrm{R}$ wynika $A,B\in\mathrm{R}$?

Zad. 4: czy $A\cup B\in\mathrm{R}\Rightarrow A,B\in\mathrm{R}$? Zad. 5: czy $A\cap B\in\mathrm{R}\Rightarrow A,B\in\mathrm{R}$?

**▸ Rozwiązanie**

Odpowiedź: w obu przypadkach nie. Wystarczy jeden kontrprzykład.

**[Zad. 4: suma]**

$A=H$, $B=\Sigma^*$. Wtedy $A\cup B=\Sigma^*\in\mathrm{R}$ (maszyna „zawsze akceptuj”), ale $A=H\notin\mathrm{R}$.
Inny przykład z tablicy: $A=H$, $B=\overline H$, $A\cup B=\Sigma^*$.

**[Zad. 5: przecięcie]**

$A=H$, $B=\overline H$. Wtedy $A\cap B=\emptyset\in\mathrm{R}$ (maszyna „zawsze odrzuć”), ale ani $H$, ani $\overline H$ nie są w $\mathrm{R}$.
Prościej: $A=H$, $B=\emptyset$.

Na tablicy były jeszcze dwa podpunkty spoza listy: $AB\in\mathrm{R}\Rightarrow A,B\in\mathrm{R}$? Nie: $A=\emptyset$, $B=H$, $AB=\emptyset$. $A\setminus B\in\mathrm{R}\Rightarrow A,B\in\mathrm{R}$? Nie: $A=B=H$, $A\setminus B=\emptyset$.

**[Wzorzec kontrprzykładu]**

Gdy pytanie brzmi „czy z $f(A,B)\in\mathrm{R}$ wynika $A,B\in\mathrm{R}$”, weź $A=H$ i dobierz $B$ tak, by operacja „zgubiła” trudność: $\Sigma^*$ pochłania w sumie, $\emptyset$ w przecięciu i konkatenacji, $H$ samo siebie w różnicy.

  _(Ćw. 2 · Zad. 6)_ _(opracowane)_

#### Przeliczalna suma skończonych języków

Podaj ciąg skończonych, rozstrzygalnych języków $A_0,A_1,\dots$ takich, że $\bigcup_{i=0}^\infty A_i\notin\mathrm{R}$.

**▸ Rozwiązanie**

$$A_i=\{\langle M,x\rangle \;:\; |\langle M,x\rangle|\le i\ \wedge\ M(x)\text{ akc. w }i\text{ krokach}\}.$$

*Słownie:* $A_i$ to pary o kodzie długości co najwyżej $i$, w których $M$ akceptuje $x$ w co najwyżej $i$ krokach.

- **Skończony:** słów długości $\le i$ jest skończenie wiele.
- **Rozstrzygalny:** sprawdzamy długość, symulujemy $i$ kroków. Zawsze się kończy. (Zresztą każdy skończony język jest rozstrzygalny.)
- **Suma to $H$:** jeśli $M$ akceptuje $x$ w $t$ krokach, to $\langle M,x\rangle\in A_i$ dla $i=\max(t,|\langle M,x\rangle|)$. W drugą stronę każdy element $A_i$ jest w $H$.

Zatem $\bigcup_i A_i=H\notin\mathrm{R}$.

**[Wniosek]**

$\mathrm{R}$ jest zamknięta na **skończone** sumy, ale nie na przeliczalne. Każdy język (nawet nierozstrzygalny) jest sumą przeliczalnie wielu jednoelementowych języków.

### Ćwiczenia 3 enumeratory, redukcje, separacja

  _(Ćw. 3 · Zad. 1)_ _(z tablicy)_

#### $L\in\mathrm{R}$ wtw istnieje enumerator w porządku niemalejących długości

Udowodnij: $L\in\mathrm{R}\iff$ istnieje enumerator $E$ wyliczający $L$ w porządku niemalejących długości słów.

**▸ Rozwiązanie**

##### (⇒) Mamy maszynę $M$ rozstrzygającą $L$

```
E():
    dla k = 0, 1, 2, …:
        dla x ∈ Σk (leksykograficznie):
            jeśli M(x) akceptuje:  wypisz x
```

$M$ zawsze się zatrzymuje, więc $E$ nigdy nie utknie i każde słowo zostanie sprawdzone. Długości rosną z $k$, więc kolejność jest niemalejąca.

##### (⇐) Mamy enumerator $E$ w porządku niemalejącym

**Przypadek $L$ skończony:** każdy skończony język jest w $\mathrm{R}$ (maszyna ma listę słów wpisaną na stałe). Ten przypadek trzeba wydzielić, bo enumerator skończonego języka może po ostatnim słowie „milczeć” w nieskończoność, a wtedy poniższa maszyna by się zapętliła.

**Przypadek $L$ nieskończony:**

```
M(x):
    dla y wypisywanego kolejno przez E():
        jeśli y = x:       akceptuj
        jeśli |y| > |x|:   odrzuć     // dalej będą tylko dłuższe
```

- Jeśli $x\in L$, $E$ kiedyś wypisze $x$ i to zanim wypisze cokolwiek dłuższego: akceptujemy.
- Jeśli $x\notin L$: język jest nieskończony, a słów długości $\le|x|$ jest skończenie wiele, więc $E$ kiedyś wypisze słowo dłuższe od $x$ i wtedy odrzucamy.

$M$ zawsze się zatrzymuje, więc $L\in\mathrm{R}$.

**[Uzupełnienie tablicy]**

Na tablicy brakowało rozważenia języka skończonego; bez tego dowód (⇐) ma lukę (przy $x$ dłuższym od wszystkich słów $L$ maszyna mogłaby czekać w nieskończoność).

**[Intuicja]**

Porządek długości daje nam „moment, w którym wiemy, że już za późno”. Bez porządku (zwykły enumerator) mamy tylko $\mathrm{RE}$, bo nie wiemy, kiedy przestać czekać.

**[Z wykładu]**

To twierdzenie padło na W3 bez dowodu („część ćwiczeń”). Prowadzący wymaga kolejności **niemalejących** długości i dopuszcza powtórzenia. Uwaga na jego definicję enumeratora: dla języka skończonego enumerator może po ostatnim słowie działać dalej bez wchodzenia w $q_E$, więc przypadek skończony trzeba wydzielić (jak wyżej). W3

  _(Ćw. 3 · Zad. 2)_ _(z tablicy)_

#### Każdy $L\in\mathrm{RE}\setminus\mathrm{R}$ ma nieskończony podjęzyk rozstrzygalny

Udowodnij: $\forall L\in\mathrm{RE}\setminus\mathrm{R}\ \ \exists L'\in\mathrm{R}:\ |L'|=\infty\ \wedge\ L'\subseteq L$.

**▸ Rozwiązanie**

$L\in\mathrm{RE}$, więc istnieje enumerator $E$ wyliczający $L$. Budujemy $E'$, który wypisuje słowo tylko wtedy, gdy jest **dłuższe od wszystkich dotąd wypisanych**:

```
E'():
    l := −1
    dla x wypisywanego kolejno przez E():
        jeśli |x| > l:
            wypisz x
            l := |x|
```

**1**

**$L'\subseteq L$:** $E'$ wypisuje tylko słowa wypisane przez $E$.

**2**

**$|L'|=\infty$:** załóżmy, że $L'$ jest skończony i jego najdłuższe słowo ma długość $l$. Wtedy $E$ nigdy nie wypisał słowa dłuższego niż $l$, czyli $L\subseteq\Sigma^{\le l}$ jest skończony, więc $L\in\mathrm{R}$. Sprzeczność z $L\notin\mathrm{R}$.

**3**

**$L'\in\mathrm{R}$:** $E'$ wypisuje słowa w porządku rosnących długości, a $L'$ jest nieskończony, więc z zad. 1 $L'\in\mathrm{R}$.

**[Wzorzec]**

„Wybierz z enumeracji podciąg o rosnących długościach” to standardowy sposób na zrobienie z $\mathrm{RE}$ czegoś w $\mathrm{R}$. Założenie $L\notin\mathrm{R}$ użyliśmy tylko po to, by mieć $|L|=\infty$.

  _(Ćw. 3 · Zad. 3)_ _(z tablicy)_

#### Każdy nieskończony $L\in\mathrm{R}$ ma podjęzyk w $\mathrm{RE}\setminus\mathrm{R}$

Udowodnij: $\forall L\in\mathrm{R}\ \ |L|=\infty\Rightarrow\exists L'\in\mathrm{RE}\setminus\mathrm{R}:\ L'\subseteq L$.

**▸ Rozwiązanie**

**Oznaczenia:** $s_1,s_2,s_3,\dots$ to wszystkie słowa $\Sigma^*$ w porządku kanonicznym. $w_1,w_2,w_3,\dots$ to słowa $L$ w porządku kanonicznym (parami różne, nieskończenie wiele). Pomysł: „wkładamy” $H$ do $L$, używając słów $L$ jako nowych nazw dla wszystkich słów.

$$L'=\{w_i \;:\; s_i\in H\}.$$

**1**

**$L'\subseteq L$:** z definicji, bo zawiera tylko słowa $w_i$.

**2**

**Funkcja $f(s_i)=w_i$ jest obliczalna:** dla danego $x$ wyznaczamy jego numer $i$ (licząc słowa w porządku kanonicznym aż do $x$), potem przeglądamy słowa $\Sigma^*$ po kolei, testujemy maszyną rozstrzygającą $L$ i zatrzymujemy się na $i$-tym słowie należącym do $L$. To się kończy, bo $L\in\mathrm{R}$ (test zawsze się kończy) i $|L|=\infty$ ($i$-te słowo istnieje).

**3**

**$H\le_m L'$ przez $f$:** (⇒) $x=s_i\in H\Rightarrow f(x)=w_i\in L'$. (⇐) $f(x)=w_i\in L'\Rightarrow w_i=w_j$ dla pewnego $j$ z $s_j\in H$; słowa $w$ są parami różne, więc $i=j$ i $x=s_i\in H$. Zatem $L'\notin\mathrm{R}$ (inaczej $H$ byłby rozstrzygalny).

**4**

**$L'\in\mathrm{RE}$:** dla danego $y$: sprawdź (rozstrzygająco), czy $y\in L$; jeśli nie, odrzuć. Jeśli tak, wyznacz jego numer $i$ w $L$, oblicz $s_i$ i uruchom maszynę akceptującą $H$ na $s_i$. Akceptuje dokładnie słowa $L'$.

Zatem $L'\in\mathrm{RE}\setminus\mathrm{R}$ i $L'\subseteq L$. ∎

**Wersja z tablicy** (Tw. D) brzmiała: $\exists L'\subset L:\ |L'|=\infty\wedge L'\notin\mathrm{R}$. Ta sama konstrukcja to daje: $L'$ jest nieskończony, bo $H$ jest nieskończony, a $f$ jest różnowartościowa.

**[Poprawka względem tablicy]**

Na tablicy wykazano tylko $H\le_m L'$, czyli $L'\notin\mathrm{R}$. Teza wymaga $L'\in\mathrm{RE}\setminus\mathrm{R}$, więc trzeba jeszcze pokazać $L'\in\mathrm{RE}$ (krok 4). Tablica pomijała też, dlaczego $f$ jest obliczalna; tu potrzebne są oba założenia: $L\in\mathrm{R}$ i $|L|=\infty$.

**[Definicje do zadań 4–6]**
>   [L₀] $\{\langle M\rangle \mid L(M)\ne\emptyset\}$: maszyna akceptuje cokolwiek. [L₁] $\{\langle M\rangle \mid L(M)=\Sigma^*\}$: maszyna akceptuje wszystko. [L₂] $\{\langle M\rangle \mid |L(M)|=\infty\}$: maszyna akceptuje nieskończenie wiele słów. [L₃] $\{\langle M_1,M_2\rangle \mid L(M_1)\subseteq L(M_2)\}$: wszystko, co akceptuje $M_1$, akceptuje też $M_2$.

Na tablicy (zad. 4) było pięć redukcji: a) $L_0\le_m L_1$, b) $L_1\le_m L_3$, c) $L_1\le_m L_2$, d) $L_2\le_m L_1$, e) $L_3\le_m L_1$. Wersje a), c), e) to zadania 4–6 poniżej; b) jest opisana pod zad. 6, a d) pod zad. 5.

**Szablon dowodu $A\le_m B$:** (1) zdefiniuj $f(\langle M\rangle)=\langle N\rangle$ przez pseudokod $N(x)$; (2) zauważ, że $f$ tylko wypisuje kod, więc jest obliczalna; (3) pokaż $\langle M\rangle\in A\Rightarrow\langle N\rangle\in B$; (4) pokaż $\langle M\rangle\notin A\Rightarrow\langle N\rangle\notin B$.

  _(Ćw. 3 · Zad. 4)_ _(z tablicy)_

#### $L_0\le_m L_1$

**▸ Rozwiązanie**

$f(\langle M\rangle)=\langle N\rangle$, gdzie $N$ **ignoruje wejście** i szuka (przeplatając), czy $M$ akceptuje cokolwiek:

```
N(x):
    dla k = 1, 2, 3, …:
        dla y ∈ Σ≤k:
            jeśli M(y) akc. w k krokach:  akceptuj
```

**1°**

$\langle M\rangle\in L_0$: istnieje $y$ akceptowane przez $M$ w $t$ krokach. Dla $k\ge\max(|y|,t)$ $N$ to znajdzie, niezależnie od $x$. Więc $N$ akceptuje każde słowo: $L(N)=\Sigma^*$, $\langle N\rangle\in L_1$.

**2°**

$\langle M\rangle\notin L_0$: $M$ niczego nie akceptuje, więc $N$ nigdy nie dojdzie do „akceptuj” (zapętli się). $L(N)=\emptyset\ne\Sigma^*$, $\langle N\rangle\notin L_1$.

**[Trik „wszystko albo nic”]**

$N$ ignoruje $x$, więc $L(N)$ jest albo $\Sigma^*$, albo $\emptyset$. To najprostszy sposób redukcji, gdy cel $B$ rozróżnia „wszystko” od „nic”. Działa dla $L_0\le_m L_2$ też.

**[Z wykładu]**

Na W4 był prawie ten sam przykład: $\{\langle M\rangle\mid M(\varepsilon)\text{ akceptuje}\}\le_m\{\langle M\rangle\mid L(M)=\Sigma^*\}$ przez maszynę $N$, która zmazuje wejście i uruchamia $M$. Ten sam trik „$L(N)\in\{\emptyset,\Sigma^*\}$”. W4

  _(Ćw. 3 · Zad. 5)_ _(z tablicy)_

#### $L_1\le_m L_2$

**▸ Rozwiązanie**

$f(\langle M\rangle)=\langle N\rangle$, gdzie $N$ akceptuje $x$ tylko wtedy, gdy $M$ akceptuje **wszystkie** słowa nie dłuższe niż $x$:

```
N(x):
    dla y ∈ Σ≤|x| (po kolei):
        uruchom M(y);  jeśli odrzuciła: odrzuć   // jeśli się zapętli, N też
    akceptuj
```

**1°**

$L(M)=\Sigma^*$: $M$ akceptuje (i zatrzymuje się na) każdym $y$, więc $N$ akceptuje każde $x$. $L(N)=\Sigma^*$, nieskończony: $\langle N\rangle\in L_2$.

**2°**

$L(M)\ne\Sigma^*$: istnieje $y_0\notin L(M)$. Dla każdego $x$ z $|x|\ge|y_0|$ pętla dojdzie do $y_0$ i $N$ odrzuci albo się zapętli, więc nie zaakceptuje. Zatem $L(N)\subseteq\Sigma^{\lt|y_0|}$ jest skończony: $\langle N\rangle\notin L_2$.

**[Trik „prefiks”]**

Gdy z „wszystko” trzeba zrobić „nieskończenie dużo”, każ $N(x)$ sprawdzać wszystkie słowa do długości $|x|$. Jeden błąd na słowie $y_0$ „ucina” wszystkie dłuższe $x$. Zapętlenie się $N$ jest tu nieszkodliwe: liczy się tylko, czy akceptuje.

Na tablicy była też redukcja odwrotna $L_2\le_m L_1$: $N(x)$ szuka (przeplatając) słowa $w$ z $|w|\ge|x|$ akceptowanego przez $M$. Gdy $L(M)$ nieskończony, takie $w$ jest dla każdego $x$, więc $L(N)=\Sigma^*$; gdy skończony z najdłuższym słowem długości $m$, $N$ nie akceptuje słów dłuższych niż $m$.

**[Z wykładu]**

Konstrukcja z „bramką” (najpierw sprawdź coś o $M$, potem zachowuj się jak inna maszyna) to ten sam szablon co w dowodzie twierdzenia Rice’a. Pamiętaj, że numeracja $L_1,L_2,L_3$ z wykładu 4 jest inna niż $L_0$–$L_3$ z listy zadań. W4

  _(Ćw. 3 · Zad. 6)_ _(z tablicy)_

#### $L_3\le_m L_1$

**▸ Rozwiązanie**

$f(\langle M_1,M_2\rangle)=\langle N\rangle$, gdzie $N(x)$ sprawdza inkluzję na słowach „małych” względem $x$: krótkich i akceptowanych przez $M_1$ szybko.

```
N(x):
    dla y ∈ Σ≤|x|:
        jeśli M1(y) akc. w |x| krokach:
            uruchom M2(y)
            jeśli M2 odrzuciła:  odrzuć     // jeśli się zapętli, N też
    akceptuj
```

**1°**

$L(M_1)\subseteq L(M_2)$: każde $y$, które przechodzi warunek, jest w $L(M_1)$, więc i w $L(M_2)$; $M_2$ je akceptuje i się zatrzymuje. $N$ akceptuje każde $x$: $\langle N\rangle\in L_1$.

**2°**

$L(M_1)\not\subseteq L(M_2)$: istnieje $y_0\in L(M_1)\setminus L(M_2)$, akceptowane przez $M_1$ w $s$ krokach. Dla $x$ z $|x|\ge\max(|y_0|,s)$ pętla trafi na $y_0$, warunek będzie spełniony, a $M_2(y_0)$ odrzuci lub się zapętli. Takie $x$ nie jest akceptowane, więc $L(N)\ne\Sigma^*$: $\langle N\rangle\notin L_1$.

**[Poprawka względem tablicy]**

Na tablicy w pętli „for y” napisano `if M₁(x) akceptuje…` i `M₂(x)`. Powinno być **$M_1(y)$** i **$M_2(y)$**: sprawdzamy słowa $y$ z pętli, nie samo wejście. Z $x$ w środku redukcja nie działa (badałaby tylko jedno słowo i nie dawałaby $\Sigma^*$ w przypadku 1°).

Na tablicy była też prosta redukcja $L_1\le_m L_3$: $f(\langle M\rangle)=\langle M_{\Sigma^*},M\rangle$, gdzie $M_{\Sigma^*}$ akceptuje wszystko. Wtedy $\Sigma^*\subseteq L(M)\iff L(M)=\Sigma^*$.

  _(Ćw. 3 · Zad. 7)_ _(z tablicy)_

#### Separacja rozłącznych języków z coRE

Dla $A,B\in\mathrm{coRE}$ takich, że $A\cap B=\emptyset$, skonstruuj $C\in\mathrm{R}$ z $A\subseteq C$ oraz $C\subseteq\overline B$.

**▸ Rozwiązanie**

$A,B\in\mathrm{coRE}$ znaczy $\overline A,\overline B\in\mathrm{RE}$: mamy $M_{\bar A}$ akceptującą $\overline A$ i $M_{\bar B}$ akceptującą $\overline B$. Z $A\cap B=\emptyset$ (prawa de Morgana) $\overline A\cup\overline B=\Sigma^*$: **każde słowo jest akceptowane przez co najmniej jedną z nich**.

```
MC(x):
    dla k = 1, 2, 3, …:
        jeśli MĀ(x) akc. w k krokach:  odrzuć     // x ∉ A, wolno odrzucić
        jeśli MB̄(x) akc. w k krokach:  akceptuj   // x ∉ B, wolno zaakceptować
```

**1°**

**$M_C$ zawsze się zatrzymuje**, bo $x\in\overline A\cup\overline B$, więc któraś maszyna zaakceptuje po skończenie wielu krokach. Zatem $C=L(M_C)\in\mathrm{R}$.

**2°**

**$A\subseteq C$:** $x\in A\Rightarrow x\notin\overline A$, więc $M_{\bar A}$ nigdy nie akceptuje i nie odrzucimy. Musimy więc zatrzymać się przez $M_{\bar B}$: akceptujemy, $x\in C$.

**3°**

**$C\subseteq\overline B$** (czyli $x\in B\Rightarrow x\notin C$): $x\in B\Rightarrow x\notin\overline B$, więc $M_{\bar B}$ nigdy nie akceptuje, zatrzymujemy się przez $M_{\bar A}$ i odrzucamy.

**[Obrazek]**

$A$ i $B$ to dwa rozłączne „wyspy”. $C$ to rozstrzygalny „płot”, który otacza $A$ i omija $B$. Słowa spoza $A\cup B$ mogą trafić do $C$ dowolnie, zależnie od tego, która maszyna odpowie pierwsza. Dla $A,B\in\mathrm{RE}$ takie twierdzenie **nie** zachodzi.

### Ćwiczenia 4 hierarchia arytmetyczna

Numeracja języków na tablicy była inna niż na liście (np. na tablicy $L_4$ to $|L(M)|\ge 2026$). Poniżej trzymam się numeracji z listy. Zadania 1–3 z zestawu z 2 grudnia (języki rzadkie, dwa enumeratory, enumerator z wycofywaniem) są tu jako osobne karty.

  _(Ćw. 4 · Zad. 1)_ _(z tablicy)_

#### Najwęższa klasa dla $L_1,\dots,L_9$

**[Przepis w 4 krokach]**

1. Zapisz definicję języka formułą z $x\in L(M)$, $|L(M)|$ itd.
2. Zamień każde „$M$ akceptuje $x$” na $\exists t\ M(x)\text{ akc. w }t\text{ krokach}$, a „nie akceptuje” na $\forall t\ M(x)\text{ nie akc. w }t\text{ krokach}$.
3. Wyciągnij kwantyfikatory na zewnątrz (implikacja → alternatywa, negacja odwraca kwantyfikatory), połącz sąsiednie tego samego rodzaju, pomiń ograniczone.
4. Policz bloki: zaczyna się od $\exists$ → $\Sigma_n$, od $\forall$ → $\Pi_n$. Potem zastanów się, czy nie ma **sprytniejszej** formuły z mniejszą liczbą bloków (przykład: $L_1$).

##### Podsumowanie

| język | słownie | klasa | zupełny w klasie? |
|---|---|---|---|
| L₁ | wszystkie słowa $L(M)$ mają tę samą długość | **Π₁** | tak |
| L₂ | $L(M_1)\cap L(M_2)=\emptyset$ | **Π₁** = coRE | tak |
| L₃ | $L(M)$ nieskończony | **Π₂** | tak |
| L₄ | $L(M_1)\subseteq L(M_2)$ | **Π₂** | tak |
| L₅ | $\|L(M)\|\ge12$ | **Σ₁** = RE | tak |
| L₆ | $L(M)$ rozstrzygalny | **Σ₃** | tak |
| L₇ | żadne dwa różne słowa nie mają tej samej długości | **Π₁** | tak |
| L₈ | $L(M)$ ma słowa każdej długości | **Π₂** | tak |
| L₉ | $\overline{L(M)}$ skończony | **Σ₃** | tak |

Uzasadnienia „niżej się nie da” poniżej korzystają z faktów, których na wykładzie nie dowodziliśmy: $\{\langle M\rangle\mid L(M)=\emptyset\}$ jest $\Pi_1$-zupełny, $\{\langle M\rangle\mid L(M)\text{ skończony}\}$ jest $\Sigma_2$-zupełny, a $\{\langle M\rangle\mid L(M)\text{ nieskończony}\}$ i $\{\langle M\rangle\mid L(M)=\Sigma^*\}$ są $\Pi_2$-zupełne. Z wykładu: $H$ jest RE-zupełny (W5), „dopełnienie skończone” jest $\Sigma_3$-zupełne (W6).

**▸ Rozwiązanie, język po języku**

##### [Π₁] L₁ = {⟨M⟩ | ∃i: L(M) ⊆ Σⁱ}

Wprost z definicji wychodzi formuła $\exists\forall$, czyli tylko $\Sigma_2$:

$$\exists i\ \ \forall x\,\forall t\ \ \big[\ M(x)\text{ akc. w }t\text{ krokach}\Rightarrow|x|=i\ \big]$$

**Ale da się lepiej.** „Wszystkie słowa mają jedną długość $i$” to to samo co „nie ma dwóch akceptowanych słów o różnych długościach” (pusty język też spełnia oba warunki):

$$\begin{aligned}\langle M\rangle\in L_1\iff\forall x\,\forall y\,\forall t\ \ \big[\ &M(x)\text{ nie akc. w }t\text{ krokach}\\ \vee\ &M(y)\text{ nie akc. w }t\text{ krokach}\\ \vee\ &|x|=|y|\ \big]\end{aligned}$$

Same $\forall$, więc $L_1\in\Pi_1$.

Niżej się nie da: $\{\langle M\rangle\mid L(M)=\emptyset\}\le_m L_1$ przez $N(x)$: „jeśli $|x|\in\{1,2\}$, szukaj przeplatając dowolnego słowa akceptowanego przez $M$ i akceptuj, gdy znajdziesz”. Pusty $L(M)$ daje $L(N)=\emptyset\in L_1$, niepusty daje słowa długości 1 i 2. Pustość jest $\Pi_1$-zupełna, więc $L_1\notin\Sigma_1$.

**[Uwaga]**

To przykład, że „pierwsza formuła, która przyjdzie do głowy” nie zawsze daje *najwęższą* klasę. Zawsze spróbuj przeformułować warunek jako „nie istnieje świadek złamania”.

##### [Π₁] L₂ = {⟨M₁,M₂⟩ | L(M₁) ∩ L(M₂) = ∅}

$$\begin{aligned} \langle M_1,M_2\rangle\in L_2 &\iff \forall x\ \ \sim \big(\,x\in L(M_1)\ \wedge\ x\in L(M_2)\,\big)\\[4pt] &\iff \forall x\ \ \big(\,\forall t_1\,M_1(x)\text{ nie akc. w }t_1\text{ krokach}\ \vee\ \forall t_2\,M_2(x)\text{ nie akc. w }t_2\text{ krokach}\,\big)\\[4pt] &\iff \forall\langle x,t_1,t_2\rangle\ \big[\,M_1(x)\text{ nie akc. w }t_1\text{ krokach}\ \vee\ M_2(x)\text{ nie akc. w }t_2\text{ krokach}\,\big] \end{aligned}$$

Same $\forall$, więc $L_2\in\Pi_1=\mathrm{coRE}$.

Prościej, jak na tablicy: jedno $t$ wystarczy, bo „akceptuje w $\le t$ krokach” jest monotoniczne w $t$: $\forall x\,\forall t\ [M_1(x)\text{ nie akc. w }t\text{ krokach}\vee M_2(x)\text{ nie akc. w }t\text{ krokach}]$. Dopełnienie („przecięcie niepuste”) jest $\mathrm{RE}$-zupełne ($H\le_m\overline{L_2}$ przez $\langle M,x\rangle\mapsto\langle M_x,M\rangle$, gdzie $M_x$ akceptuje tylko $x$), więc $L_2\notin\mathrm{RE}$.

##### [Π₂] L₃ = {⟨M⟩ | L(M) nieskończony}

$$\langle M\rangle\in L_3\iff\underbrace{\forall n}_{\forall}\ \ \underbrace{\exists x\ \exists t}_{\exists}\ \ \big[\ |x|\ge n\ \wedge\ M(x)\text{ akc. w }t\text{ krokach}\ \big]$$

Bloki $\forall\exists$, więc $\Pi_2$. *Słownie:* dla każdej granicy $n$ jest akceptowane słowo dłuższe. (Na tablicy z $|x|\gt n$, to bez znaczenia.) **Niżej się nie da:** $\{\langle M\rangle\mid L(M)=\Sigma^*\}\le_m L_3$ redukcją z ćw. 3 zad. 5, a ten język jest $\Pi_2$-zupełny, więc $L_3\notin\Sigma_2$.

##### [Π₂] L₄ = {⟨M₁,M₂⟩ | L(M₁) ⊆ L(M₂)}

$$\begin{aligned} \langle M_1,M_2\rangle\in L_4 &\iff \forall x\ \ \big[\,x\in L(M_1)\ \Rightarrow\ x\in L(M_2)\,\big]\\[4pt] &\iff \forall x\ \ \big[\,\sim \exists t_1\ M_1(x)\text{ akc. w }t_1\text{ krokach}\ \ \vee\ \ \exists t_2\ M_2(x)\text{ akc. w }t_2\text{ krokach}\,\big]\\[4pt] &\iff \forall\langle x,t_1\rangle\ \ \exists t_2\ \ \big[\,M_1(x)\text{ nie akc. w }t_1\text{ krokach}\ \vee\ M_2(x)\text{ akc. w }t_2\text{ krokach}\,\big] \end{aligned}$$

Bloki $\forall\exists$, więc $\Pi_2$.

Na tablicy ktoś narysował przy $\forall(x,k_1)\exists k_2$ smutną minkę: to tylko znaczy, że nie da się zejść do $\Pi_1$ (inkluzja jest $\Pi_2$-zupełna, bo $L_1^{\text{ćw.3}}\le_m L_4$).

##### [Σ₁] L₅ = {⟨M⟩ | |L(M)| ≥ 12}

$$\langle M\rangle\in L_5\iff\exists\langle x_1,\dots,x_{12},\,t\rangle\ \ \Big[\ \bigwedge_{i\ne j}x_i\ne x_j\ \ \wedge\ \ \bigwedge_{i=1}^{12}M(x_i)\text{ akc. w }t\text{ krokach}\ \Big]$$

Jeden blok $\exists$, więc $\Sigma_1=\mathrm{RE}$. *Słownie:* zgadnij 12 różnych słów i liczbę kroków, sprawdź. (Na tablicy to samo dla 2026.) Wszystkie $\exists$ łączymy w jeden blok. Zupełność: $L_0\le_m L_5$ trikiem „wszystko albo nic” z ćw. 3 zad. 4 ($L(N)\in\{\emptyset,\Sigma^*\}$), więc $L_5$ jest RE-zupełny.

##### [Σ₃] L₆ = {⟨M⟩ | L(M) rozstrzygalny}

„Istnieje maszyna $M'$, która się zawsze zatrzymuje i akceptuje to samo co $M$”:

$$\begin{aligned} \langle M\rangle\in L_6\iff \underbrace{\exists M'}_{\exists}\ \ \underbrace{\forall x\ \forall k}_{\forall}\ \ \underbrace{\exists t}_{\exists}\ \ \Big[\ &M'(x)\text{ zatrzymuje się w }t\text{ krokach}\\ \wedge\ &\big(M(x)\text{ akc. w }k\text{ krokach}\Rightarrow M'(x)\text{ akc. w }t\text{ krokach}\big)\\ \wedge\ &\big(M'(x)\text{ akc. w }k\text{ krokach}\Rightarrow M(x)\text{ akc. w }t\text{ krokach}\big)\ \Big] \end{aligned}$$

Bloki: $\exists M'$, $\forall\langle x,k\rangle$, $\exists t$: $\exists\forall\exists\Rightarrow\Sigma_3$. *Dlaczego to poprawne:* $\forall k\exists t$ mówi „cokolwiek jedna maszyna zaakceptuje w $k$ krokach, druga też zaakceptuje (w jakimś $t$)”, czyli $L(M)=L(M')$; pierwszy człon mówi, że $M'$ zatrzymuje się na każdym $x$.

**Niżej się nie da** (dwie redukcje, każda „odcina” jedną klasę poziomu 2):

- $\{\langle M\rangle\mid L(M)\text{ skończony}\}\le_m L_6$: $N(y)$ szuka (przeplatając) słowa $w$ z $|w|\ge|y|$ akceptowanego przez $M$; gdy znajdzie, uruchamia maszynę uniwersalną i akceptuje, gdy $y\in H$. Skończony $L(M)$ (najdłuższe słowo długości $m$) daje $L(N)=H\cap\Sigma^{\le m}$: skończony, więc rozstrzygalny. Nieskończony daje $L(N)=H\notin\mathrm{R}$. Zatem $L_6\notin\Pi_2$.
- $\{\langle M\rangle\mid L(M)\text{ nieskończony}\}\le_m L_6$: $N(y)$ równolegle szuka $w$ z $|w|\ge|y|$ akceptowanego przez $M$ i sprawdza $y\in H$; akceptuje, gdy któreś się powiedzie. Nieskończony $L(M)$ daje $L(N)=\Sigma^*\in\mathrm{R}$. Skończony daje $L(N)=H\cup\Sigma^{\le m}$, które różni się od $H$ skończenie wieloma słowami, więc $\notin\mathrm{R}$. Zatem $L_6\notin\Sigma_2$.

Że $L_6$ jest wręcz $\Sigma_3$-zupełny, to znany fakt, którego na wykładzie nie dowodziliśmy.

Na tablicy były dwie wersje środka (z implikacjami i z „lub oba nie akceptują w $\le k$”). Sprawdziłem obie: są równoważne i poprawne.

##### [Π₁] L₇ = {⟨M⟩ | żadne dwa różne słowa z L(M) nie mają tej samej długości}

Łatwiej opisać dopełnienie („są dwa różne słowa tej samej długości”):

$$\begin{aligned}\langle M\rangle\in\overline{L_7}\iff\exists x,y\ \exists t\ \ \big[\ &x\ne y\ \wedge\ |x|=|y|\\ \wedge\ &M(x)\text{ akc. w }t\text{ krokach}\ \wedge\ M(y)\text{ akc. w }t\text{ krokach}\ \big]\end{aligned}$$

To $\Sigma_1=\mathrm{RE}$, więc $L_7\in\mathrm{coRE}=\Pi_1$. **Niżej się nie da:** $\{\langle M\rangle\mid L(M)=\emptyset\}\le_m L_7$ przez $N(x)$: „jeśli $|x|=1$, szukaj przeplatając słowa akceptowanego przez $M$ i akceptuj, gdy znajdziesz; inaczej odrzuć”. Pusty $L(M)$ daje $L(N)=\emptyset\in L_7$; niepusty daje $L(N)=\Sigma^1$, czyli dwa różne słowa długości 1, więc $\notin L_7$. Zatem $L_7\notin\Sigma_1$.

##### [Π₂] L₈ = {⟨M⟩ | L(M) zawiera słowa każdej długości}

$$\langle M\rangle\in L_8\iff\forall n\ \ \exists x\ \exists t\ \ \big[\ |x|=n\ \wedge\ M(x)\text{ akc. w }t\text{ krokach}\ \big]$$

Kwantyfikator $\exists x\in\Sigma^n$ jest ograniczony, ale $\exists t$ i tak zostaje, więc $\forall\exists$. Zupełność: $L_1^{\text{ćw.3}}\le_m L_8$ przez $N(x)$: „akceptuj, jeśli $M$ akceptuje wszystkie słowa długości $\le|x|$” (jak w ćw. 3 zad. 5).

##### [Σ₃] L₉ = {⟨M⟩ | dopełnienie L(M) skończone}

„Od pewnej długości $t$ wszystkie słowa są akceptowane”:

$$\begin{aligned} \langle M\rangle\in L_9 &\iff \exists t\ \ \forall x\ \ \big[\ |x|\ge t\ \Rightarrow\ \exists k\ M(x)\text{ akc. w }k\text{ krokach}\ \big]\\[4pt] &\iff \underbrace{\exists t}_{\exists}\ \ \underbrace{\forall x}_{\forall}\ \ \underbrace{\exists k}_{\exists}\ \ \big[\ |x|\lt t\ \vee\ M(x)\text{ akc. w }k\text{ krokach}\ \big] \end{aligned}$$

Bloki $\exists\forall\exists$, więc $\Sigma_3$. To dokładnie przykład z wykładu 6, rozpisany tam tymi samymi krokami; prowadzący podał, że ten język jest $\Sigma_3$-zupełny.

**[Poprawka względem tablicy]**

Na tablicy (tam jako $L_8$) druga linijka brzmiała „$=\{\langle M\rangle\mid L(M)\text{ nieskończony}\}$”. To **błąd**: „dopełnienie skończone” (koskończony) to dużo mocniejszy warunek niż „nieskończony”. Np. $L(M)=\{\text{słowa parzystej długości}\}$ jest nieskończony, ale jego dopełnienie też jest nieskończone. Dalsze linijki i wynik $\Sigma_3$ na tablicy są poprawne.

**[Z wykładu]**

Twierdzenie Rice’a (W4) szybko daje „$\notin\mathrm{R}$” dla $L_1, L_3, L_5, L_6, L_7, L_8, L_9$ z tej listy (nie dla $L_2, L_4$: dwie maszyny). Dla języków z $\Sigma_1$ lub $\Pi_1$ samo $\notin\mathrm{R}$ wystarcza jako „niżej się nie da”, bo język z $\Sigma_1\cap\Pi_1$ jest rozstrzygalny. Rice ale **nie daje poziomu w hierarchii**. Do „najwęższej klasy” potrzebny jest zapis kwantyfikatorowy, jak niżej. Na W5–W6 prowadzący pokazał tę metodę krok po kroku (charakteryzacja RE przez $\exists$, coRE przez $\forall$, rozłączność w coRE, dopełnienie skończone w $\Sigma_3$): metoda klasyfikacji. Już na W4 pokazał taki zapis: $\{\langle M\rangle\mid\varepsilon\in L(M)\}$ ma postać $\exists k$, a $\{\langle M\rangle\mid L(M)=\Sigma^*\}$ postać $\forall x\,\exists k$. W4

  _(Ćw. 4 · Zestaw 2.12, Zad. 1)_ _(z tablicy)_

#### Maszyny akceptujące języki rzadkie

Język $A$ jest rzadki, jeśli istnieje wielomian $p$ taki, że dla każdego $n$: $|A\cap\Sigma^n|\le p(n)$. Wskaż możliwie najmniejszą klasę hierarchii arytmetycznej, do której należy $L=\{\langle M\rangle\mid L(M)\text{ jest rzadki}\}$.

**[Język rzadki]**

$$A\ \text{rzadki}\iff\exists p\ \text{wielomian}\ \ \forall n:\ \ |A\cap\Sigma^n|\le p(n)$$

*Słownie:* słów każdej długości $n$ jest „mało”, najwyżej wielomianowo wiele (a wszystkich słów długości $n$ jest wykładniczo dużo, $|\Sigma|^n$). Przykład: $\{0^n\mid n\in\mathbb N\}$ jest rzadki (jedno słowo każdej długości), $\Sigma^*$ nie jest.

**▸ Rozwiązanie**

Odpowiedź: $L\in\Sigma_2$ i jest $\Sigma_2$-zupełny, więc to najmniejsza klasa.

**1**

**Wielomian zastępujemy jedną liczbą $c$.** Kwantyfikować „po wielomianach” jest niewygodnie, więc pokazujemy, że wystarczą wielomiany postaci $cn^c+c$. Dla $p(n)=\sum_{i=0}^{d}a_in^i$ od pewnego $n_0$ zachodzi $p(n)\le 2a_d n^d$ (najwyższa potęga dominuje), a dla małych $n\lt n_0$ wartości $p(n)$ są ograniczone stałą. Biorąc $c\ge\max(2a_d,\ d,\ \max_{n\lt n_0}p(n))$, mamy $p(n)\le cn^c+c$ dla wszystkich $n$. Zatem „istnieje wielomian” $\iff$ „istnieje $c\in\mathbb N$”.

**2**

**„Co najwyżej $k$ słów” zapisujemy jako „żaden zbiór $k+1$ słów nie jest cały akceptowany”.** Niech $k(c,n)=cn^c+c$.

$$\begin{aligned}\langle M\rangle\in L\iff\ &\underbrace{\exists c}_{\exists}\ \ \underbrace{\forall n\ \forall t}_{\forall}\ \ R(M,c,n,t),\quad\text{gdzie}\\[6pt] R(M,c,n,t)\ \equiv\ &\forall S\subseteq\Sigma^n,\ |S|=k(c,n)+1:\ \ \exists x\in S\ \ M(x)\text{ nie akc. w }t\text{ krokach}\end{aligned}$$

**3**

**Środek jest rozstrzygalny:** $\forall S\subseteq\Sigma^n$ i $\exists x\in S$ przebiegają *skończone* zbiory (kwantyfikatory ograniczone), więc maszyna może je sprawdzić wprost. Zostają bloki $\exists\forall$: $L\in\Sigma_2$.

**4**

**Dlaczego $\forall t$ jest dobrze:** „dla każdego $t$ w każdym zbiorze $S$ jest słowo nie zaakceptowane w $t$ krokach” znaczy, że żaden zbiór $k+1$ słów długości $n$ nie jest cały w $L(M)$, czyli $|L(M)\cap\Sigma^n|\le k$.

**5**

**Niżej się nie da** (redukcja z $\{\langle M\rangle\mid L(M)\text{ skończony}\}$, który jest $\Sigma_2$-zupełny): $f(\langle M\rangle)=\langle N\rangle$, gdzie $N(x)$ szuka (przeplatając) słowa $w$ z $|w|\ge|x|$ akceptowanego przez $M$ i akceptuje, gdy znajdzie. Jeśli $L(M)$ skończony z najdłuższym słowem długości $m$, to $L(N)=\Sigma^{\le m}$ jest skończony, więc rzadki. Jeśli $L(M)$ nieskończony, to $L(N)=\Sigma^*$, a $|\Sigma^n|=2^n$ nie jest ograniczone wielomianem (dla $|\Sigma|\ge2$).

**[Wzorzec]**

„Istnieje wielomian” $\to$ „istnieje liczba $c$”. „Co najwyżej $k$ elementów” $\to$ „każdy zbiór $k+1$ elementów ma element złamany”. Kwantyfikatory po skończonych zbiorach słów ustalonej długości nie liczą się do bloków.

  _(Ćw. 4 · Zestaw 2.12, Zad. 2)_ _(z tablicy)_

#### Dwa enumeratory wyliczające to samo w tej samej kolejności

Wskaż możliwie najmniejszą klasę hierarchii arytmetycznej dla $L=\{\langle E_1,E_2\rangle\mid E_1\text{ i }E_2\text{ wyliczają te same słowa w tej samej kolejności}\}$.

**▸ Rozwiązanie**

Odpowiedź: $L\in\Pi_2$ i jest $\Pi_2$-zupełny.

**1**

**Oznaczenie:** $\mathrm{pref}(E,k)$ to lista słów wypisanych przez $E$ w pierwszych $k$ krokach. Jest obliczalna (symulujemy $k$ kroków), więc predykaty o niej są rozstrzygalne.

**2**

**Warunek:** dwa ciągi wypisań są identyczne wtedy i tylko wtedy, gdy cokolwiek jeden wypisał do chwili $k$, drugi kiedyś wypisze w tej samej kolejności (i na odwrót). „Jest prefiksem” oznaczamy $\sqsubseteq$.

$$\begin{aligned}\langle E_1,E_2\rangle\in L\iff\underbrace{\forall k}_{\forall}\ \ \underbrace{\exists t}_{\exists}\ \ \Big[\ &\mathrm{pref}(E_1,k)\sqsubseteq\mathrm{pref}(E_2,t)\\ \wedge\ &\mathrm{pref}(E_2,k)\sqsubseteq\mathrm{pref}(E_1,t)\ \Big]\end{aligned}$$

**3**

**Poprawność:** (⇒) jeśli ciągi są równe, to po $t$ wystarczająco dużym drugi enumerator „dogoni” pierwszy. (⇐) jeśli ciągi różnią się na pozycji $j$ (różne słowa albo jeden ma mniej niż $j$ słów), weźmy $k$, po którym dłuższy z nich wypisał już $j$ słów; wtedy jego prefiks nie może być prefiksem listy drugiego dla żadnego $t$. Bloki $\forall\exists$: $\Pi_2$.

**4**

**Niżej się nie da** (redukcja z $\{\langle M\rangle\mid |L(M)|=\infty\}$, $\Pi_2$-zupełnego): $E_2$ wypisuje $0,00,000,\dots$ w nieskończoność, a $E_1$ przeplata symulację $M$ na wszystkich słowach i za każdym razem, gdy znajdzie *nowe* akceptowane słowo, wypisuje kolejne $0^i$. $L(M)$ nieskończony $\iff$ $E_1$ wypisze cały ciąg $0,00,\dots$ $\iff$ $\langle E_1,E_2\rangle\in L$.

Na tablicy ten sam warunek zapisano przez trzy przypadki: prefiksy równe, albo jeden krótszy i drugi go „dogania” w pewnym czasie $t$. To ta sama formuła $\forall k\,\exists t$.

  _(Ćw. 4 · Zad. 2 · Zestaw 2.12, Zad. 3)_ _(z tablicy)_

#### Enumerator z wycofywaniem słów

Enumerator z wycofywaniem, poza wypisywaniem słów, może je wycofywać. Słowo należy do jego języka, jeśli w pewnym momencie zostało wypisane i już nigdy później nie jest wycofywane.

1. Pokaż, że każdy język z $\mathrm{RE}\cup\mathrm{coRE}$ jest wyliczany przez enumerator z wycofywaniem. 2. Pokaż, że każdy taki język należy do $\Sigma_2$. 3. Pokaż, że każdy język z $\Sigma_2$ jest wyliczany przez enumerator z wycofywaniem (nie było na zajęciach).

**[Język enumeratora z wycofywaniem]**

$$w\in L(E)\iff\exists t\ \ \Big[\ P(w,t)\ \wedge\ \forall s\gt t\ \ \sim W(w,s)\ \Big]$$

$P(w,t)$: „$E$ w kroku $t$ wypisuje $w$”, $W(w,s)$: „$E$ w kroku $s$ wycofuje $w$”. Oba są rozstrzygalne (symulujemy $E$ przez $t$ lub $s$ kroków). *Słownie:* słowo należy do języka, jeśli kiedyś zostało wypisane i od tej pory nigdy nie zostało wycofane.

**▸ Podpunkt 1: RE ∪ coRE**

##### Przypadek $L\in\mathrm{RE}$: mamy $M$ z $L(M)=L$

```
E():
    dla k = 0, 1, 2, …:
        dla x ∈ Σ≤k:
            jeśli M(x) akc. w k krokach:  wypisz x
```

Niczego nie wycofujemy. To zwykły enumerator z twierdzenia „$\mathrm{RE}$ = języki enumerowalne”.

##### Przypadek $L\in\mathrm{coRE}$: mamy $M$ z $L(M)=\overline L$

```
E():
    dla k = 0, 1, 2, …:
        wypisz wszystkie słowa o długości dokładnie k
        dla x ∈ Σ≤k:
            jeśli M(x) akc. w k krokach:  wycofaj x
```

Pomysł: **najpierw zakładamy, że każde słowo jest w $L$**, a wycofujemy je, gdy $M$ potwierdzi, że jest w $\overline L$. Każde $x$ zostaje wypisane w rundzie $|x|$, zanim mogłoby zostać wycofane.

- $x\in L$: $M$ nigdy nie akceptuje $x$, więc $x$ nie jest wycofane i zostaje w $L(E)$.
- $x\notin L$: $M$ akceptuje $x$ w pewnych $t$ krokach, więc w rundzie $\max(|x|,t)$ słowo $x$ zostaje wycofane i już nie wraca.

W wersji z listy (ćw. 4 zad. 2) jest dodatkowy warunek, że enumerator ma co najmniej jedno niewycofane słowo; wtedy $L=\emptyset$ nie da się wyliczyć i teza zachodzi tylko dla $L\ne\emptyset$. W wersji z zestawu warunku nie ma, a dla $L=\emptyset$ konstrukcja RE po prostu nic nie wypisuje.

**▸ Podpunkt 2: każdy taki język jest w Σ₂**

Wystarczy spojrzeć na formułę z ramki definicji. $P$ i $W$ są rozstrzygalne, a kwantyfikatory to $\exists t$ i potem $\forall s$:

$$w\in L(E)\iff\underbrace{\exists t}_{\exists}\ \ \underbrace{\forall s}_{\forall}\ \ \big[\ P(w,t)\ \wedge\ (s\le t\ \vee\ \sim W(w,s))\ \big]$$

Bloki $\exists\forall$, więc $L(E)\in\Sigma_2$. (Warunek $s\gt t$ wciągnęliśmy do środka jako $s\le t\vee\dots$, żeby kwantyfikator był „czysty”.)

**▸ Podpunkt 3: każdy język z Σ₂ ma taki enumerator**

$L\in\Sigma_2$ znaczy, że dla pewnego rozstrzygalnego $R$:

$$x\in L\iff\exists y\ \ \forall z\ \ R(x,y,z)$$

*Słownie:* $x\in L$, jeśli istnieje „świadek” $y$, którego nie da się obalić żadnym „kontrprzykładem” $z$.

**Pomysł:** dla każdego słowa $x$ pamiętamy aktualnego kandydata na świadka $y_x$. Dopóki nie znaleźliśmy kontrprzykładu, trzymamy $x$ jako wypisane. Gdy znajdziemy $z$ z $\sim R(x,y_x,z)$, wycofujemy $x$ i przechodzimy do następnego kandydata.

```
E():
    dla s = 1, 2, 3, …:                         // etap s
        dla x wśród pierwszych s słów Σ*:
            jeśli x pojawia się pierwszy raz:  yx := pierwsze słowo
            jeśli istnieje z wśród pierwszych s słów z ¬R(x, yx, z):
                jeśli x jest wypisane:  wycofaj x
                yx := następne słowo po yx
            inaczej:
                jeśli x nie jest wypisane:  wypisz x
```

**⇒**

**$x\in L$:** niech $y^*$ będzie najmniejszym (w porządku kanonicznym) świadkiem. Kandydat $y_x$ zmienia się tylko po znalezieniu kontrprzykładu, a $y^*$ nigdy go nie ma, więc $y_x$ nigdy nie minie $y^*$. Każdy kandydat przed $y^*$ ma kontrprzykład, który znajdziemy w skończonym czasie. Zatem od pewnego etapu $y_x=y^*$ na zawsze, $x$ zostaje wypisane i już nigdy nie jest wycofywane: $x\in L(E)$.

**⇐**

**$x\notin L$:** każdy kandydat $y$ ma kontrprzykład, więc $y_x$ zmienia się nieskończenie wiele razy i $x$ jest wycofywane nieskończenie wiele razy. Po każdym wypisaniu przychodzi późniejsze wycofanie, więc $x\notin L(E)$.

Z podpunktami 2 i 3 dostajemy: **języki enumeratorów z wycofywaniem to dokładnie $\Sigma_2$**.

**[Intuicja „zgaduj i poprawiaj”]**

Zwykły enumerator może tylko dodawać, więc „wie” tylko $\exists$ ($\mathrm{RE}=\Sigma_1$). Możliwość wycofania pozwala zmieniać zdanie skończenie wiele razy: $\exists$ świadek, który $\forall$ przetrwa. To jest dokładnie jeden poziom wyżej, $\Sigma_2$.

### Ćwiczenia 5 redukcje SAT i wielomianowe przypadki

Do ćwiczeń 5–7 nie było zdjęć tablicy, więc rozwiązania są przygotowane od zera standardowymi metodami. W zestawie z 2 grudnia te same zadania mają inne numery: Zad. 4 = zad. 2 poniżej, Zad. 6 = zad. 1 poniżej, Zad. 7 = ćw. 6 zad. 1. Nowe jest tylko Zad. 5 (Rectangles), na końcu tej sekcji.

  _(Ćw. 5 · Zad. 1)_ _(opracowane)_

#### Redukcje do SAT-3CNF

**[Równospełnialność]**

Redukcja $\varphi\mapsto\psi$ nie musi dawać formuły *równoważnej* ($\psi$ ma nowe zmienne). Wystarczy, że jest **równospełnialna**: $\varphi\in\text{SAT}\iff\psi\in\text{SAT}$. Do tego trzeba pokazać dwa kierunki: z wartościowania $\varphi$ zrobić wartościowanie $\psi$ i odwrotnie.

**▸ a) SAT-4CNF ≤ SAT-3CNF**

Klauzule o co najwyżej 3 literałach zostawiamy bez zmian. Każdą klauzulę $(a\vee b\vee c\vee d)$ zastępujemy dwiema, z nową zmienną $y$ (osobną dla każdej klauzuli):

$$(a\vee b\vee c\vee d)\ \longmapsto\ (a\vee b\vee y)\wedge(\neg y\vee c\vee d).$$

- (⇒) Jeśli $a\vee b$ prawdziwe, ustaw $y=0$; inaczej $c\vee d$ prawdziwe i ustaw $y=1$. Obie nowe klauzule spełnione.
- (⇐) Gdyby $a,b,c,d$ były fałszywe, pierwsza klauzula wymusza $y=1$, a druga $y=0$: sprzeczność. Więc oryginalna klauzula jest spełniona.

Rozmiar rośnie liniowo, czas wielomianowy.

**▸ b) SAT-CNF ≤ SAT-3CNF**

Klauzulę z $k$ literałami zamieniamy zależnie od $k$:

- $k=0$ (klauzula pusta): formuła jest niespełnialna, zwracamy np. $(y)\wedge(\neg y)$.
- $k=1$: $(l)\mapsto(l\vee y_1\vee y_2)(l\vee y_1\vee\neg y_2)(l\vee\neg y_1\vee y_2)(l\vee\neg y_1\vee\neg y_2)$ (wszystkie cztery naraz wymuszają $l=1$).
- $k=2$: $(l_1\vee l_2)\mapsto(l_1\vee l_2\vee y)(l_1\vee l_2\vee\neg y)$.
- $k=3$: bez zmian.
- $k\gt3$: **łańcuch** z nowymi $y_1,\dots,y_{k-3}$:
$$\begin{aligned}&(l_1\vee l_2\vee y_1)\\ \wedge\ &(\neg y_1\vee l_3\vee y_2)\\ \wedge\ &(\neg y_2\vee l_4\vee y_3)\\ &\ \ \vdots\\ \wedge\ &(\neg y_{k-3}\vee l_{k-1}\vee l_k)\end{aligned}$$

**Dlaczego łańcuch działa:** $y_i$ znaczy „prawdziwy literał jest gdzieś dalej niż $l_{i+1}$”. (⇒) Jeśli prawdziwy jest $l_j$, ustaw $y_i=1$ dla klauzul przed $l_j$ i $y_i=0$ po nim. (⇐) Jeśli wszystkie $l_i$ fałszywe, pierwsza klauzula wymusza $y_1=1$, to wymusza $y_2=1$, …, aż ostatnia klauzula $(\neg y_{k-3}\vee\dots)$ jest fałszywa. To uogólnienie podpunktu a).

Z klauzuli długości $k$ robi się $k-2$ klauzul, więc rozmiar liniowy.

**▸ c) 3CNF → 3CNF, w którym każda zmienna występuje ≤ 3 razy**

Zmienną $x$ występującą $k\gt3$ razy zastępujemy kopiami $x_1,\dots,x_k$ (każde wystąpienie dostaje swoją kopię, z zachowaniem negacji) i dodajemy **cykl implikacji**:

$$(\neg x_1\vee x_2)\wedge(\neg x_2\vee x_3)\wedge\dots\wedge(\neg x_{k-1}\vee x_k)\wedge(\neg x_k\vee x_1),$$
 czyli $x_1\Rightarrow x_2\Rightarrow\dots\Rightarrow x_k\Rightarrow x_1$. Cykl wymusza, że wszystkie kopie mają tę samą wartość, więc formuły są równospełnialne.

**Liczenie wystąpień:** $x_i$ występuje raz w oryginalnej klauzuli, raz pozytywnie w $(\neg x_{i-1}\vee x_i)$ i raz negatywnie w $(\neg x_i\vee x_{i+1})$: razem 3. ✓

Klauzule cyklu mają 2 literały; w konwencji „3CNF = co najwyżej 3 literały” to jest w porządku i tak trzeba: jeśli każda klauzula ma **dokładnie** 3 różne zmienne, a każda zmienna występuje $\le3$ razy, formuła jest zawsze spełnialna (twierdzenie Toveya), więc tamta wersja jest w P i redukcji do niej nie ma.

**▸ d) SAT ≤ SAT-3CNF (transformacja Tseitina)**

Dowolna formuła $\varphi$ (z $\wedge,\vee,\neg$). Naiwne sprowadzenie do CNF przez rozdzielność może dać formułę **wykładniczo** większą, więc robimy inaczej: każdej podformule (każdemu „węzłowi” drzewa formuły) dajemy nową zmienną $g$ i zapisujemy, że $g$ równa się wartości tej podformuły:

| węzeł | warunek | klauzule (≤ 3 literały) |
|---|---|---|
| g = a ∧ b | g ⇔ (a ∧ b) | (¬g ∨ a)(¬g ∨ b)(g ∨ ¬a ∨ ¬b) |
| g = a ∨ b | g ⇔ (a ∨ b) | (g ∨ ¬a)(g ∨ ¬b)(¬g ∨ a ∨ b) |
| g = ¬a | g ⇔ ¬a | (g ∨ a)(¬g ∨ ¬a) |

Na koniec dodajemy klauzulę $(g_{\text{korzeń}})$. Wynik: $\psi$ ma $O(|\varphi|)$ klauzul po $\le3$ literały (krótsze można dopełnić jak w b).

(⇒) Wartościowanie spełniające $\varphi$ rozszerzamy, licząc $g$ każdego węzła z jego definicji: wszystkie klauzule $\Leftrightarrow$ spełnione, a korzeń prawdziwy. (⇐) W wartościowaniu spełniającym $\psi$ każde $g$ jest równe wartości swojej podformuły (indukcja od liści), więc korzeń, czyli $\varphi$, jest prawdziwy.

**[Wniosek]**

Z a)–d) wynika, że SAT-3CNF jest NP-zupełny (bo SAT jest, z tw. Cooka–Levina, a oba problemy są w NP: certyfikatem jest wartościowanie), a nawet wersja, w której zmienne występują ≤ 3 razy. Nowe zmienne pomocnicze to podstawowe narzędzie: rozbijają duże więzy na małe.

  _(Ćw. 5 · Zad. 2)_ _(opracowane)_

#### Wielomianowe przypadki SAT

**▸ a) CNF, każda zmienna występuje ≤ 2 razy**

Powtarzaj, dopóki są zmienne:

- Klauzula zawiera $x$ i $\neg x$ jednocześnie: jest zawsze prawdziwa, usuń ją.
- Zmienna $x$ występuje tylko w jednym znaku (np. tylko $x$): ustaw ją tak, by te klauzule były prawdziwe, i usuń je. Nikomu to nie szkodzi.
- Zmienna występuje raz jako $x$ w $C_1=(x\vee A)$ i raz jako $\neg x$ w $C_2=(\neg x\vee B)$: zastąp obie **rezolwentą** $(A\vee B)$.
- Pojawiła się pusta klauzula: **niespełnialna**. Nie ma klauzul: **spełnialna**.

**Dlaczego rezolucja jest poprawna:** $(x\vee A)\wedge(\neg x\vee B)$ jest spełnialne (z jakimś $x$) wtedy i tylko wtedy, gdy $A\vee B$ jest prawdziwe. (⇒) jeśli $x=1$, to $B$ musi być prawdziwe; jeśli $x=0$, to $A$. (⇐) jeśli $A$ prawdziwe, ustaw $x=0$; jeśli $B$, to $x=1$. Zmienna $x$ występowała tylko w tych dwóch klauzulach, więc nic innego się nie psuje.

**Czas:** każdy krok usuwa jedną zmienną i nie zwiększa liczby wystąpień innych zmiennych (rezolwenta ma dokładnie wystąpienia z $A$ i $B$). Najwyżej $n$ kroków, każdy wielomianowy.

**▸ b) Horn-SAT (każda klauzula ma ≤ 1 literał pozytywny)**

Klauzulę Horna czytamy jako implikację:

- $(\neg p_1\vee\dots\vee\neg p_k\vee q)\equiv(p_1\wedge\dots\wedge p_k\Rightarrow q)$ (dla $k=0$: fakt „$q$”),
- $(\neg p_1\vee\dots\vee\neg p_k)\equiv(p_1\wedge\dots\wedge p_k\Rightarrow\bot)$ (zakaz).

```
ustaw wszystkie zmienne na 0
powtarzaj, dopóki coś się zmienia:
    jeśli jest klauzula (p1∧…∧pk ⇒ q), w której wszystkie pi = 1, a q = 0:
        ustaw q := 1
jeśli jakiś zakaz (p1∧…∧pk ⇒ ⊥) ma wszystkie pi = 1:  niespełnialna
inaczej:  spełnialna (znalezione wartościowanie działa)
```

**Poprawność:** każda zmienna ustawiona na 1 jest *wymuszona*: w każdym wartościowaniu spełniającym musi być 1 (indukcja po kolejności ustawiania). Jeśli więc zakaz jest złamany, żadne wartościowanie nie istnieje. Jeśli nie jest, nasze wartościowanie spełnia wszystkie implikacje (pętla się skończyła) i wszystkie zakazy. Czas $O(n\cdot|\varphi|)$: najwyżej $n+1$ przejść, każde liniowe w długości formuły (każda zmienna zmienia się najwyżej raz).

**▸ c) SAT-2CNF**

Klauzula $(a\vee b)$ jest równoważna $\neg a\Rightarrow b$ oraz $\neg b\Rightarrow a$. Budujemy **graf implikacji**: wierzchołki to $2n$ literałów, a każda klauzula daje dwie krawędzie $\neg a\to b$, $\neg b\to a$. Klauzulę jednoliterałową $(a)$ traktujemy jak $(a\vee a)$: krawędź $\neg a\to a$.

Tw.: formuła jest niespełnialna $\iff$ dla pewnej zmiennej $x$ literały $x$ i $\neg x$ leżą w tej samej silnie spójnej składowej (jest ścieżka $x\leadsto\neg x$ i $\neg x\leadsto x$).

- (⇐) Ścieżka to łańcuch implikacji. $x=1$ wymusza $\neg x=1$, a $x=0$ wymusza $x=1$. Sprzeczność w obu przypadkach.
- (⇒, szkic) Jeśli żadna para nie jest w jednej składowej, liczymy składowe (Tarjan/Kosaraju, $O(n+m)$) i porządek topologiczny grafu składowych; każdej zmiennej dajemy $x=1$, gdy składowa $x$ jest później w porządku topologicznym niż składowa $\neg x$. Wtedy żadna krawędź nie prowadzi z 1 do 0. Dowód: graf jest symetryczny ($u\to v\iff\neg v\to\neg u$), więc $\mathrm{top}(u)\le\mathrm{top}(v)$ oraz $\mathrm{top}(\neg v)\le\mathrm{top}(\neg u)$. Gdyby krawędź $u\to v$ szła z $u=1$ do $v=0$, to $\mathrm{top}(u)\gt\mathrm{top}(\neg u)$ i $\mathrm{top}(\neg v)\gt\mathrm{top}(v)$, czyli $\mathrm{top}(u)\le\mathrm{top}(v)\lt\mathrm{top}(\neg v)\le\mathrm{top}(\neg u)\lt\mathrm{top}(u)$: sprzeczność.

Całość działa w czasie liniowym.

**[Ogólny obraz]**

Granica „łatwe/trudne” jest ostra: 2CNF w P, 3CNF NP-zupełne; zmienne ≤ 2 razy w P, ≤ 3 razy NP-zupełne (z zad. 1c, przy klauzulach o co najwyżej 3 literałach). Gdy dostaniesz „SAT z ograniczeniem X”, szukaj: rezolucji, propagacji jednostkowej albo grafu implikacji.

  _(Ćw. 5 · Zestaw 2.12, Zad. 5)_ _(opracowane)_

#### Redukcja Rectangles do SAT-2CNF

Dany jest zbiór prostokątów na płaszczyźnie. Czy da się wybrać po jednej przekątnej z każdego prostokąta tak, żeby żadne dwie wybrane przekątne się nie przecinały? Podaj redukcję Rectangles do SAT-2CNF.

**▸ Rozwiązanie**

**1**

**Zmienne.** Każdy prostokąt $R_i$ ma dokładnie dwie przekątne: $d_i^0$ (z lewego dolnego do prawego górnego rogu) i $d_i^1$ (z lewego górnego do prawego dolnego); dla prostokątów obróconych oznaczamy dwie przekątne dowolnie. Wybór jest binarny, więc wprowadzamy jedną zmienną $x_i$: $x_i=1$ oznacza „wybieram $d_i^1$”, $x_i=0$ oznacza „wybieram $d_i^0$”.

**2**

**Klauzule.** Dla każdej pary $i\lt j$ i każdej kombinacji $a,b\in\{0,1\}$ sprawdzamy geometrycznie, czy odcinki $d_i^a$ i $d_j^b$ się przecinają. Jeśli tak, ta kombinacja jest zakazana:

$$\neg\big(\,x_i=a\ \wedge\ x_j=b\,\big)\ \equiv\ \big(\,x_i\ne a\ \vee\ x_j\ne b\,\big)\ \equiv\ \big(\,\ell_i^a\ \vee\ \ell_j^b\,\big)$$

$$\text{gdzie}\quad \ell_i^a=\begin{cases}x_i & \text{gdy } a=0\\ \neg x_i & \text{gdy } a=1\end{cases}$$

Każda taka klauzula ma 2 literały, więc formuła $\varphi$ jest w 2CNF. Przykład z rysunku: jeśli $d_1^0$ przecina $d_2^1$, dodajemy $(x_1\vee\neg x_2)$, czyli „nie wybieraj naraz $d_1^0$ i $d_2^1$”.

**3**

**Poprawność.** Wartościowania $x$ odpowiadają dokładnie wyborom przekątnych. Wartościowanie spełnia $\varphi$ $\iff$ żadna wybrana para przekątnych nie jest na liście par przecinających się $\iff$ wybór jest dobry. (Dwie przekątne *tego samego* prostokąta się przecinają, ale nigdy nie wybieramy obu, bo jest jedna zmienna na prostokąt.)

**4**

**Czas.** $n$ prostokątów daje $\binom n2\cdot4=O(n^2)$ testów przecięcia odcinków, każdy w czasie stałym (test orientacji: znak iloczynu wektorowego). Redukcja jest wielomianowa.

Wniosek: SAT-2CNF jest w P (graf implikacji, zad. 2c), więc Rectangles też jest w P.

**[Kiedy myśleć o 2-SAT]**

Gdy każdy obiekt ma **dokładnie dwie opcje**, a ograniczenia dotyczą **par** obiektów („nie mogą naraz wybrać X i Y”), to jest 2-SAT: jedna zmienna na obiekt, jedna 2-klauzula na każdą zakazaną parę wyborów. Typowe przykłady: etykiety na mapie (nad/pod punktem), przydział dwóch terminów, przekątne.

### Ćwiczenia 6 domknięcia P i NP, redukcje do SAT i ILP

  _(Ćw. 6 · Zad. 1)_ _(opracowane)_

#### Domknięcie P i NP na konkatenację i gwiazdkę Kleene’ego

**[Operacje]**

$AB=\{uv\mid u\in A,\ v\in B\}$ (konkatenacja). $A^*=\{w_1w_2\cdots w_k\mid k\ge0,\ w_i\in A\}$ (gwiazdka; zawsze $\varepsilon\in A^*$).

**▸ a) A, B ∈ P ⇒ AB ∈ P**

Dla $x$ długości $n$ sprawdzamy wszystkie $n+1$ podziałów $x=uv$ i dla każdego pytamy deterministyczne maszyny dla $A$ i $B$:

```
dla i = 0..n:   jeśli x[1..i] ∈ A i x[i+1..n] ∈ B:  akceptuj
odrzuć
```

Czas $O(n\cdot(p_A(n)+p_B(n)))$: wielomian.

**▸ b) A ∈ P ⇒ A* ∈ P (programowanie dynamiczne)**

Liczba podziałów słowa na kawałki jest wykładnicza ($2^{n-1}$), więc nie możemy ich przeglądać. Zamiast tego tablica $T[j]$ = „czy prefiks $x[1..j]$ należy do $A^*$”:

$$T[0]=1,\qquad T[j]=\bigvee_{0\le i\lt j}\big(T[i]\wedge x[i+1..j]\in A\big).$$

Akceptujemy, gdy $T[n]=1$. $O(n^2)$ zapytań do wielomianowej maszyny dla $A$, więc razem wielomian. Poprawność: $x[1..j]\in A^*$ wtedy i tylko wtedy, gdy ostatni kawałek $x[i+1..j]$ jest w $A$, a reszta $x[1..i]$ w $A^*$.

**▸ c) A ∈ NP ⇒ A* ∈ NP**

W NP wystarczy **zgadnąć** podział, więc problem wykładniczej liczby podziałów znika. Certyfikat dla $x\ne\varepsilon$: pozycje cięć $0=i_0\lt i_1\lt\dots\lt i_k=n$ (niepuste kawałki, więc $k\le n$) oraz certyfikaty $c_1,\dots,c_k$ przynależności każdego kawałka do $A$.

Weryfikator sprawdza każdy kawałek weryfikatorem $A$: $k\le n$ wywołań, każde wielomianowe. Długość certyfikatu $\le n\log n+n\cdot p(n)$: wielomian. Dla $x=\varepsilon$ akceptujemy od razu.

**[Różnica między b) i c)]**

W P musimy **znaleźć** podział sami (pomaga programowanie dynamiczne). W NP podział jest częścią **certyfikatu**. To typowy schemat: dowód „$\in\mathrm{NP}$” = opisz certyfikat, sprawdź, że jest wielomianowo długi i wielomianowo weryfikowalny.

  _(Ćw. 6 · Zad. 2)_ _(opracowane)_

#### Graph-3-Coloring ≤ᴾₘ SAT

**[Problem]**

3-Coloring: czy wierzchołki grafu $G=(V,E)$ można pokolorować 3 kolorami tak, by końce każdej krawędzi miały różne kolory? Formalnie: $\exists c:V\to\{1,2,3\}\ \forall\{u,v\}\in E:\ c(u)\ne c(v)$.

**▸ Rozwiązanie**

Zmienne $x_{v,k}$ = „wierzchołek $v$ ma kolor $k$”, dla $v\in V$, $k\in\{1,2,3\}$. Klauzule:

- **każdy ma kolor:** $(x_{v,1}\vee x_{v,2}\vee x_{v,3})$ dla każdego $v$;
- **co najwyżej jeden kolor** (opcjonalne, ale porządkuje dowód): $(\neg x_{v,k}\vee\neg x_{v,l})$ dla $k\lt l$;
- **sąsiedzi różni:** $(\neg x_{u,k}\vee\neg x_{v,k})$ dla każdej krawędzi $\{u,v\}$ i każdego $k$.

(⇒) Z kolorowania $c$ ustaw $x_{v,k}=1\iff c(v)=k$. (⇐) Z wartościowania wybierz dla każdego $v$ dowolny $k$ z $x_{v,k}=1$ (istnieje z pierwszej klauzuli); klauzule krawędzi gwarantują różne kolory sąsiadów. Rozmiar $O(|V|+|E|)$.

  _(Ćw. 6 · Zad. 3–7)_ _(opracowane)_

#### Redukcje do ILP

**[ILP i dwa triki]**

ILP: dany układ $A\mathbf x\le\mathbf b$; czy istnieje $\mathbf x\in\mathbb Z^n$ go spełniający?

- **Zmienna 0/1:** $0\le x\le1$ (czyli $-x\le0$ i $x\le1$) + całkowitość ⇒ $x\in\{0,1\}$. Taką zmienną traktujemy jak wartość logiczną.
- **Równość i „≥”:** $a\cdot x=b$ zapisujemy jako $a\cdot x\le b$ i $-a\cdot x\le-b$; $a\cdot x\ge b$ jako $-a\cdot x\le-b$.

We wszystkich redukcjach poniżej (⇒) z rozwiązania problemu robimy wektor 0/1, a (⇐) z wektora 0/1 odczytujemy rozwiązanie. Liczba nierówności jest wielomianowa.

**▸ Zad. 3: Graph-3-Coloring ≤ ILP**

Zmienne $x_{v,k}\in\{0,1\}$ jak w zad. 2.

$$x_{v,1}+x_{v,2}+x_{v,3}=1\qquad\text{dla każdego } v\in V$$

$$x_{u,k}+x_{v,k}\le1\qquad\text{dla każdej krawędzi } \{u,v\}\in E \text{ i } k\in\{1,2,3\}$$

Pierwsze: dokładnie jeden kolor. Drugie: sąsiedzi nie mają obaj koloru $k$.

**▸ Zad. 4: SAT-3CNF ≤ ILP**

Zmienna $x_i\in\{0,1\}$ dla każdej zmiennej logicznej. Literał $x_i$ to $x_i$, literał $\neg x_i$ to $1-x_i$. Klauzula prawdziwa ⇔ suma jej literałów $\ge1$. Np.:

$$(x_1\vee\neg x_2\vee x_3)\ \longmapsto\ x_1+(1-x_2)+x_3\ge1$$

$$\text{czyli w postaci } A\mathbf x\le\mathbf b:\quad -x_1+x_2-x_3\le0$$

**▸ Zad. 5: Clique ≤ ILP**

$x_v\in\{0,1\}$ = „$v$ jest w klice”.

$$\sum_{v\in V}x_v\ge k,\qquad x_u+x_v\le1\ \ \text{dla każdej pary } u\ne v \text{ z } \{u,v\}\notin E.$$

Drugie: nie wolno wybrać dwóch wierzchołków, które **nie** są połączone. Wybrane wierzchołki są więc parami połączone, a jest ich co najmniej $k$ (każdy podzbiór kliki jest kliką, więc „$\ge k$” wystarcza). $O(|V|^2)$ nierówności.

**▸ Zad. 6: SubsetSum ≤ ILP**

$y_i\in\{0,1\}$ = „$i\in I$”. Jedna równość: $\displaystyle\sum_{i=1}^n x_i\,y_i=t$ (zapisana jako dwie nierówności). Liczby $x_i$ i $t$ są tu współczynnikami, nie zmiennymi.

**▸ Zad. 7: SetCover ≤ ILP**

$y_i\in\{0,1\}$ = „bierzemy zbiór $Y_i$”.

$$\sum_{i=1}^n y_i\le k,\qquad\sum_{i:\ e\in Y_i}y_i\ge1\ \ \ \forall e\in X.$$

Pierwsze: co najwyżej $k$ zbiorów. Drugie: każdy element jest pokryty przez co najmniej jeden wybrany zbiór.

**[Schemat na kolokwium]**

(1) Zmienna 0/1 na każdą decyzję „bierzemy / nie bierzemy”. (2) Każdy warunek problemu jako nierówność liniowa: „co najmniej jeden” = suma $\ge1$, „nie oba” = suma $\le1$, „dokładnie jeden” = suma $=1$, „co najwyżej $k$” = suma $\le k$. (3) Dwa kierunki poprawności. Wniosek: ILP jest NP-trudny.

### Ćwiczenia 7 samoredukowalność, problemy liczbowe

  _(Ćw. 7 · Zad. 1)_ _(opracowane)_

#### Jeśli SAT jest P-selektywny, to SAT ∈ P

**[P-selektywność]**

$L$ jest P-selektywny, jeśli istnieje $f$ liczona w czasie wielomianowym, taka że
$$f(x,y)\in\{x,y\},\qquad(x\in L\vee y\in L)\Rightarrow f(x,y)\in L.$$
 *Słownie:* $f$ nie umie powiedzieć, czy $x$ albo $y$ jest w $L$, ale z dwóch kandydatów zawsze wskaże „lepszego”: jeśli choć jeden jest w $L$, wskaże taki, który jest.

**▸ Rozwiązanie**

Używamy **samoredukowalności** SAT: $\varphi$ jest spełnialna $\iff$ $\varphi[x_1:=0]$ lub $\varphi[x_1:=1]$ jest spełnialna.

```
SAT(φ):    // φ ma zmienne x₁, …, xₙ
    dla i = 1..n:
        φ0 := φ[xi := 0];   φ1 := φ[xi := 1]
        φ  := f(φ0, φ1)
    akceptuj wtw φ (bez zmiennych) ma wartość 1
```

**Niezmiennik:** jeśli wejściowa $\varphi$ jest spełnialna, to po każdym kroku bieżąca $\varphi$ też jest spełnialna. Dowód: spełnialna $\varphi$ ma spełnialne $\varphi_0$ lub $\varphi_1$, więc $f$ wybierze spełnialną. Na końcu formuła bez zmiennych spełnialna = prawdziwa: akceptujemy.

Jeśli wejściowa $\varphi$ jest niespełnialna, każde podstawienie też jest, więc na końcu wychodzi 0: odrzucamy.

Czas: $n$ wywołań $f$ i podstawień, każde wielomianowe (formuły się nie wydłużają). Zatem SAT ∈ P.

**[Wniosek]**

Ponieważ SAT jest NP-zupełny, wynik znaczy: jeśli SAT jest P-selektywny, to P = NP. Schemat „ustal zmienne po kolei, za każdym razem wybierając spełnialną gałąź” wraca w zad. 2.

  _(Ćw. 7 · Zad. 2)_ _(opracowane)_

#### Od decyzji do znalezienia podzbioru (SubsetSum)

Mając funkcję decyzyjną $\text{SubsetSum}(t,s_1,\dots,s_n)$ (odpowiada tak/nie), znajdź sam podzbiór.

**▸ Rozwiązanie**

```
jeśli ¬SubsetSum(t, s1, …, sn):  zwróć „brak”
I := ∅
dla i = 1..n:
    jeśli SubsetSum(t, si+1, …, sn):   // da się bez s_i?
        pomiń si
    inaczej:                                // s_i jest konieczne
        I := I ∪ {i};  t := t − si
zwróć I
```

**Niezmiennik:** przed krokiem $i$ istnieje podzbiór $\{s_i,\dots,s_n\}$ o sumie $t$. Jeśli da się bez $s_i$, pomijamy go i niezmiennik zachodzi. Jeśli nie da się, to każdy dobry podzbiór zawiera $s_i$, więc bierzemy go, a resztę $t-s_i$ musi dać $\{s_{i+1},\dots,s_n\}$. Na końcu zostaje $t=0$ (pusty podzbiór), a $I$ ma sumę równą wyjściowemu $t$.

Łącznie $n+1$ wywołań: jeśli decyzja jest wielomianowa, to szukanie też. Dla liczb naturalnych $t$ nigdy nie spada poniżej 0; przy ujemnych $x_i$ zakładamy, że wyrocznia przyjmuje $t\in\mathbb Z$, albo najpierw stosujemy zamianę z zad. 3 (krok 0).

**[Z wykładu]**

Na W1 prowadzący pokazał ten sam pomysł na Factoring: mając odpowiedź „czy $n$ ma nietrywialny czynnik $\le k$?”, znajdujemy czynnik wyszukiwaniem binarnym po $k$. Podkreślił, że przegląd liniowy byłby **wykładniczy** względem rozmiaru wejścia $\Theta(\log n)$. W1

  _(Ćw. 7 · Zad. 3)_ _(opracowane)_

#### SubsetSum ≤ᴾₘ Partition

**[Partition]**

Dany zbiór $\{s_1,\dots,s_n\}$. Czy da się go podzielić na dwie rozłączne części o równych sumach? Czyli czy istnieje podzbiór o sumie równej połowie całości.

**Ważne:** instancję traktujemy jako ciąg (multizbiór) $s_1,\dots,s_n$ i dzielimy zbiór **indeksów** $\{1,\dots,n\}$, więc powtórzenia są dozwolone. Tak samo w SubsetSum.

**▸ Rozwiązanie**

**Krok 0 (liczby ujemne):** w SubsetSum $x_i\in\mathbb Z$. Każde $x_i\lt0$ zamieniamy na $|x_i|$, a cel na $t'=t+\sum_{x_i\lt0}|x_i|$. Podzbiór $I$ o sumie $t$ odpowiada podzbiorowi $J=(I\cap P)\cup(N\setminus I)$ o sumie $t'$ ($P,N$ = indeksy dodatnie i ujemne), więc odpowiedź się nie zmienia. Dalej liczby są naturalne.

Instancja SubsetSum: ciąg $s_1,\dots,s_n$ (liczby naturalne), cel $t$. Niech $\sigma=\sum s_i$. Jeśli $t\gt\sigma$, odpowiedź to „nie”: zwracamy dowolną instancję Partition z odpowiedzią „nie”, np. $\{1\}$. W przeciwnym razie:

$$f(s_1,\dots,s_n;\,t)=(s_1,\dots,s_n,a,b),\qquad a=2\sigma-t,\quad b=\sigma+t.$$

Suma nowego zbioru: $\sigma+(2\sigma-t)+(\sigma+t)=4\sigma$, więc każda część musi mieć sumę $2\sigma$.

**⇒**

Jeśli $I\subseteq S$ ma sumę $t$, to $I\cup\{a\}$ ma sumę $t+2\sigma-t=2\sigma$. Reszta też $2\sigma$. ✓

**⇐**

$a+b=3\sigma\gt2\sigma$ (dla $\sigma\gt0$), więc $a$ i $b$ są w różnych częściach. Część z $a$ ma $2\sigma$, więc pozostałe jej elementy (z $S$) sumują się do $2\sigma-a=t$. ✓

Nowe liczby mają długość $O(\log\sigma)$, więc redukcja jest wielomianowa (przypadek $\sigma=0$ jest trywialny).

**[Trik]**

Dokładamy dwa „ciężkie” elementy tak dobrane, że (1) nie mogą być razem, (2) uzupełniają szukaną sumę $t$ do połowy całości. Ten pomysł „balastu” działa w wielu redukcjach liczbowych.

  _(Ćw. 7 · Zad. 4)_ _(opracowane)_

#### GeometricSubsetSum ∈ P

Dany posortowany niemalejąco zbiór $\{s_1,\dots,s_n\}$ i $t\in\mathbb N_+$. Czy istnieje podzbiór o sumie $t$?

**[Brakujące założenie]**

W treści (i w notatkach) brakuje warunku na $s_i$. Bez niego to zwykły SubsetSum, który jest NP-zupełny, więc teza „$\in\mathrm{P}$” byłaby otwartym problemem P vs NP. Nazwa „geometryczny” wskazuje na ciąg rosnący co najmniej jak geometryczny o ilorazie 2: $s_1\gt0$, $s_{i+1}\ge2s_i$. Rozwiązanie zakłada ten warunek.

**▸ Rozwiązanie**

**1**

**Lemat:** $s_{i+1}\ge2s_i$ daje $s_{i+1}\gt s_1+\dots+s_i$ (każdy element jest większy od sumy wszystkich mniejszych). Indukcja: $s_{i+1}\ge2s_i=s_i+s_i\gt s_i+(s_1+\dots+s_{i-1})$.

**2**

**Algorytm zachłanny od największego:**

```
dla i = n, n−1, …, 1:
    jeśli si ≤ t:  t := t − si     // bierzemy s_i
akceptuj wtw t = 0
```

**3**

**Wybór jest wymuszony.** Jeśli $s_i\gt t$, nie możemy wziąć $s_i$. Jeśli $s_i\le t$, musimy go wziąć: bez niego mamy do dyspozycji tylko mniejsze elementy, a ich suma $\lt s_i\le t$. Więc jedyny kandydat na rozwiązanie to ten znaleziony zachłannie; akceptujemy wtedy i tylko wtedy, gdy trafia w $t$.

Czas $O(n)$ działań na liczbach długości wejścia: wielomian.

Ten sam algorytm działa też wtedy, gdy każdy element dzieli następny ($s_i\mid s_{i+1}$, np. potęgi 2, powtórzenia dozwolone, co pasuje do „posortowany niemalejąco”): jeśli $s_i\le t$, a rozwiązanie nie używa $s_i$, to mniejsze użyte elementy, dodawane od największego, dają sumy częściowe będące wielokrotnościami kolejnego elementu, więc trafiają dokładnie w $s_i$ i można je zamienić na $s_i$.

To samo działa przy słabszym założeniu „ciąg superrosnący”: $s_{i+1}\gt\sum_{j\le i}s_j$. Na tym pomyśle opierał się kryptosystem plecakowy Merklego–Hellmana.

  _(Ćw. 7 · Zad. 5)_ _(opracowane)_

#### EqualSubsets ∈ P

Dane $s_1,\dots,s_n\in\mathbb N_+$ z $\sum s_i\lt2^n-3$. Czy istnieją rozłączne, niepuste $I,J\subseteq\{1,\dots,n\}$ o równych sumach?

**▸ Rozwiązanie**

Odpowiedź na każdą poprawną instancję brzmi „tak”, więc algorytm to: sprawdź warunek z treści i zaakceptuj.

**1**

**Zasada szufladkowa.** Podzbiorów $\{1,\dots,n\}$ jest $2^n$. Suma każdego leży w $\{0,1,\dots,\sigma\}$, gdzie $\sigma=\sum s_i\lt2^n-3$: to mniej niż $2^n$ możliwych wartości. Zatem dwa **różne** podzbiory $I'\ne J'$ mają tę samą sumę.

**2**

**Usuwamy część wspólną:** $I=I'\setminus J'$, $J=J'\setminus I'$. Są rozłączne i nadal mają równe sumy (odjęliśmy to samo).

**3**

**Oba niepuste:** gdyby np. $I=\emptyset$, to $I'\subsetneq J'$, a wtedy suma $J'$ byłaby ostro większa (liczby są dodatnie). Sprzeczność z równością sum. Analogicznie $J\ne\emptyset$.

Algorytm sumuje $s_i$ i porównuje z $2^n-3$: czas liniowy.

**[Ciekawostka]**

Problem **decyzyjny** jest trywialny, ale **znalezienie** $I,J$ już takie nie jest: to problem klasy PPP (dowody istnienia z zasady szufladkowej) i nie znamy algorytmu wielomianowego. Dobry przykład, że samoredukowalność z zad. 2 nie zawsze pomaga: tu decyzja jest zawsze „tak” i nic nie mówi.

**[Z wykładu]**

Prowadzący na W1 sam podał ten typ przykładu: problemy, w których odpowiedź zawsze brzmi „tak” (szufladki: $n+1$ elementów z $n$-elementowego zbioru), a trudne jest dopiero znalezienie świadka. To argument, kiedy wersja decyzyjna nie wystarcza. W1

### Dodatkowe zadania z tablicy nie było ich na liście, ale pojawiły się na zajęciach

  _(Dodatkowe)_ _(z tablicy)_

#### $\mathrm{RE}\cap\mathrm{coRE}=\mathrm{R}$

**▸ Rozwiązanie**

**(⊇)** $L\in\mathrm{R}$: maszyna rozstrzygająca akceptuje $L$, więc $L\in\mathrm{RE}$. Zamieniając w niej $q_Y\leftrightarrow q_N$, dostajemy maszynę rozstrzygającą $\overline L$, więc $\overline L\in\mathrm{RE}$, czyli $L\in\mathrm{coRE}$.

**(⊆)** $M_1$ akceptuje $L$, $M_2$ akceptuje $\overline L$:

```
M3(x):
    dla k = 1, 2, …:
        jeśli M1(x) akc. w k krokach:  akceptuj
        jeśli M2(x) akc. w k krokach:  odrzuć
```

Każde $x$ jest w $L$ albo w $\overline L$, więc $M_3$ zawsze się zatrzymuje i odpowiada poprawnie.

  _(Dodatkowe)_ _(z tablicy)_

#### Język prefiksowy z RE jest w R

Dany nieskończony ciąg symboli $y_0,y_1,\dots\in\Sigma$. Pokaż: jeśli $L=\{\varepsilon,y_0,y_0y_1,y_0y_1y_2,\dots\}\in\mathrm{RE}$, to $L\in\mathrm{R}$.

**▸ Rozwiązanie**

$L$ ma **dokładnie jedno słowo każdej długości**. Z enumeratora $E$ dla $L$ budujemy enumerator w porządku długości:

```
E'():
    dla n = 0, 1, 2, …:
        dla w wypisywanego przez E():     // uruchamiane od nowa
            jeśli |w| = n:  wypisz w;  przerwij
```

Słowo długości $n$ istnieje i $E$ kiedyś je wypisze, więc każda runda się kończy. $E'$ wypisuje $L$ w porządku rosnących długości, więc z ćw. 3 zad. 1 $L\in\mathrm{R}$. (Na tablicy była też wersja $E''$ bez restartowania: czyta $E$ raz i z każdego nowego, dłuższego słowa wypisuje brakujące prefiksy, bo prefiks słowa z $L$ też jest w $L$.)

  Opracowanie na podstawie listy „Ćwiczenia TOIZO” i zdjęć tablicy z zajęć. Ćwiczenia 5–7 oraz zadania 1.3–1.5, 2.3, 2.6 opracowano bez zdjęć.
