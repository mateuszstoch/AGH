# Notatki z wykładu

## Podsumowanie

Wykład skupił się na kluczowych koncepcjach teorii obliczeń, w tym podstawowych definicji i modelach obliczeń. Omówiono różne typy problemów, z czego szczególną uwagę zasługują problemy decyzyjne. Przedstawiła się również klasyfikacja języków formalnych oraz operacje na nich. Podano przykład testowania pierwszości jako problemu decyzyjnego. Wprowadzono pojęcie maszyny Turinga jako modelu obliczeń, opisując jej konfigurację i formalną definicje. Rozważono także złożoność Kołmogorowa oraz praktyczne zastosowania maszyn Turingowych. Wykład obejrzać można w nagraniach dostępnych online, a kolokwia stanowią jeden z form oceny. Zaliczenie wymaga zrozumienia tych koncepcji oraz zdobycia doświadczenia poprzez rozwiązywanie problemów, takich jak faktoryzacja liczb. Literatura udostępniona jest studentom dla dalszego samodzielnego nauki.

## Spis treści

- Sprawy organizacyjne
- Wykład i nagrania
- Kolokwia
- Zaliczenie
- Podsumowanie
- Literatura
- Definicja Obliczenia
- Klasyfikacja Problemów
- Problem Decyzyjny
- Operacje na językach
- Przykład: Testowanie Pierwszości
- Języki Formalne
- Definicja Maszyny Turinga
- Kodowanie Obiektów
- Maszyna Turinga w Praktyce
- Maszyna Turinga jako Model Obliczeń
- Złożoność Kołmogorowa
- Formalna Definicja Maszyny Turinga
- Konfiguracja Maszyny Turinga
- Problem Decyzyjny i Maszyna Turinga
- Przykład: Problem Factoring-Dec

---

## Sprawy organizacyjne

### UPEL: TOiZO 2026/2027

- **Link do wykładu (WebEx):** Przedmiot dostępny na UPEL pod nazwą "TOiZO 2026/2027" lub "TOiZO 2627".
- **Metody zapisów:** 
  - Zapisywanie ręczne: 1 użytkownik
  - Zapisywanie samodzielne jako 'Student': 0 użytkowników
  - Dostęp dla gości: 0 użytkowników

### Zasady zdobywania zaliczenia

- **Kolokwia:** Dwa kolokwia, każdy warte 6 punktów.
  - **Zadania:** 2 zadania (0/1/2 punkty)
  - **Pytania testowe:** 4 pytania jednokrotnego wyboru (po 0.5 punktu)

- **Aktywności na ćwiczeniach:** Maksymalnie 4 plusy (każde plus = 0.5 punktu), maksymalnie jeden plus na ćwiczenie.

- **Zaliczenie wymaga zgromadzenia 6 punktów.**

## Wykład i nagrania

- Nagrania wykładów będą dostępne na UPEL pod kluczem dostępu `toizo2627`.

## Kolokwia

- **Czas realizacji:** Kolokwia odbywają się w terminie wykładów.
- **Tematy:** Pierwsze kolokwium obejmuje teorię obliczeń, drugie – teorię złożoności obliczeniowej.
- **Struktura kolokwiów:**
  - **Zadania:** 2 zadania (0/1/2 punkty)
  - **Pytania testowe:** 4 pytania jednokrotnego wyboru (0.5 punktu)

## Zaliczenie

- **Minimalna ocena:** Sześć punktów.
- **Możliwości uzyskania dodatkowych punktów:**
  - Plusy na ćwiczeniach (maks. 4 plusy, 1 plus na ćwiczenie = 0.5 punktu).

## Podsumowanie

Organizacja przedmiotu jest oparta na platformie e-learningowej UPEL, gdzie można znaleźć link do wykładów, zasady zdobywania zaliczenia oraz wyniki kolokwiów. Zaliczenie wymaga zgromadzenia sześciu punktów poprzez kolokwia i aktywność na ćwiczeniach.

## Sprawy organizacyjne

Sprawozdanie prowadzenia wykładu będzie oparte na platformie e-learningowej UPEL, gdzie znajdą Państwo linki do wykładów, zasady zdobywania zaliczenia oraz wyniki kolokwiów.

### Kolokwia i Zaliczenie

- **Kolokwia:** Dwa kolokwia warte po 6 punktów każdego.
- **Zadania:** Dwa zadania (0/1/2 punkty).
- **Pytania testowe:** Cztery pytania jednokrotnego wyboru (0.5 punktu).

Minimalna ocena wymagana do zaliczenia wynosi sześć punktów. Dodatkowe punkty można zdobyć poprzez plusy na ćwiczeniach (maksymalnie 4 plusy, co maksymalnie 1 plus na ćwiczenie = 0.5 punktu).

### Mechanizm Haralda i Hermiany

Mechanizm Haralda i Hermiany polega na tym, że podczas wykładu wybieram losowo osoby z listy obecności. Osoba, która jest Haroldem, wybiera liczbę od 1 do 10, a ja przesuwam się albo w górę, albo w dół na liście obecności. Decyzja o kontynuowaniu tego mechanizmu będzie oparta na decyzji roczników informatyki, data science oraz uczenia maszynowego i sztucznej inteligencji.

## Literatura

Podstawowy podręcznik to:

1. **Michael Sipser**, *Uprowadzenie do teorii obliczeń* (wydanie trzecie, tłumaczenie PWN)

Inne klasyczne podręczniki obejmują:

2. **Christos Papadimitriou**, *Złożoność obliczeniowa*
3. **Daniel Bovea** i **Pierluigi Crescenzi**, *Introduction to the Theory of Complexity*
4. **Michele Garay** i **David Johnson**, *Computers and Intractability*

Ostatnim podręcznikiem, który zostanie omówiony, jest:

5. **Antoni Kościelski**, *Teoria obliczeń* (Uniwersytet Wrocławski, wydanie 1997).

Ten materiał stanowi fundament dla dalszego rozwoju tematów w ramach przedmiotu.

## Definicja Obliczenia

Obliczenie jest procesem mechanicznym, bez użycia inteligencji, który można formalnie opisać. W kontekście teorii obliczeń, obliczenie oznacza wykonanie pewnej operacji lub rozwiązywanie problemu za pomocą algorytmu. Algorytm to skończone i precyzyjne instrukcje, które prowadzą do rozwiązania danego problemu.

### Granice Obliczalności

Granice obliczalności to pytanie, jakie problemy są obliczalne, a które nie. Okazuje się, że istnieją problemy, których rozwiązanie wymaga więcej niż tylko skończonego ilości czasu i pamięci. Na przykład, maszyna Turinga, która jest modelowaniem abstrakcyjnym obliczeń, pokazała, że istnieją problemy nierozwiązywalne, takie jak problem stopu (czy program zatrzyma się dla danej wejścia).

### Konsekwencje Nieobliczalności

Konsekwencje nieobliczalności to realne konsekwencje tego faktu w praktyce. Na przykład, eliminacja martwego kodu przez kompilator jest problemem nierozstrzygalnym – nie da się stwierdzić z absolutną pewnością, że dany fragment kodu nigdy nie zostanie uruchomiony.

## Klasyfikacja Problemów

Problem może być klasyfikowany na różne typy:

- **Problemy Decyzyjne**: Pytania, na które odpowiedź brzmi "tak" lub "nie". Przykłady: czy graf posiada cykl, czy liczba jest pierwsza.
  
- **Problemy Funkcjonalne**:
  - **Poszukiwawcze**: Są one formułowane jako pytanie o istnienie obiektu spełniającego określone warunki, np. $\exists x: P(x)$.
  - **Optymalizacyjne**: Zajmują się minimalizacją lub maksymalizacją funkcji, np. $\min f(x)$, $\max f(x)$.

### Koncepcja Problematyczna

Kluczowym aspektem tego przedmiotu jest skupienie się na problemach decyzyjnych, ponieważ te problemy są bardziej podstawowe i łatwiejsze do formalnej klasyfikacji. W praktyce często można przekształcić problemy funkcyjne w problemy decyzyjne, co pozwala na lepszą analizę złożoności obliczeniowej.

## Podsumowanie

W ramach tego przedmiotu będziemy się skupiać na klasycznych problemach decyzyjnych, które mają kluczowe znaczenie dla teorii obliczeń. Kluczowe cechy tego przedmiotu to:
- Skupienie na problemach decyzyjnych
- Analiza granic obliczalności
- Rozpatrywanie konsekwencji nieobliczalności
- Klasyfikacja problemów na poszukiwawcze i optymalizacyjne

## Problem Decyzyjny

Problem decyzyjny to kluczowy pojęcie w teorii obliczeń, który obejmuje pytanie, czy istnieje obiekt o określonej własności. W przeciwieństwie do problemów funkcyjnych, które polegają na znalezieniu rozwiązania lub wartości, problemy decyzyjne są skoncentrowane na odpowiedzi "tak" lub "nie". Na przykład, problem factoring-dec polega na sprawdzeniu, czy istnieje nietrywialny czynnik liczby naturalnej $n$ mniejszy lub równy pewnej wartości $k$.

### Przykład Problemu Factoring-Dec

W ramach tego wykładu rozważono problem faktoryzacji jako przykład problemu decyzyjnego. Zaczynamy od standardowego problemu factoringa:
- **Problem: Factoring**
  - Dane: $n \in \mathbb{N}$
  - Zadanie: Znajdź rozkład $n$ na czynniki pierwsze.

Aby przekształcić ten problem w problem decyzyjny, dodajemy liczbę $k$:
- **Problem: Factoring-Dec**
  - Dane: $n \in \mathbb{N}$, $k \in \mathbb{N}$
  - Pytanie: Czy $n$ posiada niechybny czynnik $\leqslant k$?

### Relacja między Problemami Factoring i Factoring-Dec

Składając się na problem decyzyjny, problem factoring-dec ma następujące właściwości:
- Jeśli potrafię rozwiązać problem factoring (znaleźć wszystkie czynniki pierwsze liczby $n$), to również potrafię rozwiązać problem factoring-dec.
- Jeśli potrafię rozwiązać problem factoring-dec, to również potrafię rozwiązać problem factoring. To jest możliwe dzięki wyszukiwaniu binarnemu, które pozwala efektywnie znaleźć najmniejszy nietrywialny czynnik liczby $n$.

### Złożoność Obliczeniowa

Wyszukiwanie binarne pozwala na rozwiązanie problemu factoring-dec w czasie wielomianowym względem logarytmicznego rozmiaru danych wejściowych ($\log n$). W przeciwieństwie do liniowego przeglądania liczb od 2 do $\sqrt{n}$, które byłoby wykładniczo trudne, wyszukiwanie binarne zapewnia efektywne rozwiązanie.

### Podsumowanie

Problem decyzyjny jest kluczowy dla analizy złożoności obliczeniowej, ponieważ pozwala na formalne opisanie i klasifikację problemów, które mogą być rozwiązane za pomocą maszyn Turinga. Problem factoring-dec pokazuje, jak standardowe problemy można przekształcić w formę decyzyjną, zachowując równoważność z solucją oryginalnego problemu.

## Problem Decyzyjny

Problem decyzyjny $\Pi$ jest zdefiniowany jako para $(D_\Pi, Y_\Pi)$, gdzie:
- $D_\Pi$ to zbiór egzemplarzy problemu,
- $Y_\Pi \subseteq D_\Pi$, a elementy tego zbioru zawierają odpowiedzi "tak".

Przykłady problemów decyzyjnych:
- **Problem Factoring**:
  - Dane: $n \in \mathbb{N}$
  - Zadanie: Znaleźć rozkład $n$ na czynniki pierwsze.
  
- **Problem Factoring-Dec**:
  - Dane: $n \in \mathbb{N}$, $k \in \mathbb{N}$
  - Pytanie: Czy $n$ posiada nieparzysty czynnik $\leq k$?

### Relacje między Problemami

Jeśli potrafimy rozwiązać problem Factoring, to również potrafimy rozwiązać problem Factoring-Dec i odwrotnie.

### Definicja Alfabetu i Słów

Alfabet $\Sigma$ to dowolny, skończony, niepusty zbiór symboli. Przykłady alfabetów:
- $\Sigma = \{0, 1\}$
- $\Sigma = \{a, b, c, ..., z\}$
- $\Sigma = \{1\}$ (alfabet unarny)

Słowo nad alfabetem $\Sigma$ jest dowolnym skończonym ciągiem symboli z tego alfabetu. Przykłady słów:
- "0101"
- "000000"
- ε (słowo puste)

Język nad alfabetem $\Sigma$ to dowolny zbiór słów nad tym alfabetem. Przykłady języków:
- $L_1 = \{0, 010, 1111\}$
- $L_2 = \{0^n1^n | n \in \mathbb{N}\}$

Operator potęgi w notacji $0^n1^n$ oznacza powtórzenie ciągu $0^n$ N-krotnie po $1^n$. Operator konkatenacji jest reprezentowany przez kropkę lub spacje między wyrazami.

W ten sposób formalnie definiujemy problem decyzyjny i podstawowe pojęcia teorii języków formalnych, które są kluczowe dla analizy złożoności obliczeniowej.

## Operacje na językach

Operacje na językach są kluczowe w teorii języków formalnych. Definiujemy je jako:
- **Unia**: $L_1 \cup L_2$ – to zbiór wszystkich słów należących do albo do jednego, albo drugiego języka.
- **Intersekcja**: $L_1 \cap L_2$ – to zbiór wszystkich słów należących jednocześnie do obu języków.
- **Konkatenacja**: $L_1 \cdot L_2 = \{xy \mid x \in L_1, y \in L_2\}$ – to zbiór wszystkich konkatenacji słów z pierwszego języka ze słowami z drugiego języka.

### Przykłady Języków

Przykłady języków nad alfabetem $\Sigma = \{0, 1\}$:
- $L_1 = \{0, 010, 1111\}$
- $L_2 = \{0^n1^n \mid n \in \mathbb{N}\}$

### Potęgi Klina

Potęga klina języka jest definiowana jako:
$$ L^* = \{\varepsilon\} \cup L \cup L^2 \cup L^3 \cup \ldots $$

To oznacza, że język zawiera słowo puste oraz wszystkie możliwe konkatenacje słów z danego języka. Na przykład dla języka $L = \{a, w, awa\}$:

- $L^2 = \{aa, aw, aawa, wa, waw, wawa, awaa, awaw, awawa\}$
- $L^* = \{\varepsilon\} \cup \{a, w, awa\} \cup L^2 \cup L^3 \cup \ldots$

### Zastosowanie Operacji na Językach

Operacje te są używane do modelowania różnych problemów, takich jak testowanie pierwszości w liczbach unarnych. Język $L_3 = \{1^p \mid p \text{ jest liczbą pierwszą}\}$ służy do tego celu, ponieważ słowa z tego języka odpowiadają długościom napisów, które są liczbami pierwszymi.

## Przykład: Testowanie Pierwszości

Język $L_3$ zawiera tylko ciągi jedynek o długościach będących liczbami pierwszymi. Na przykład:
- "1" należy do $L_3$ (1 jest liczbą pierwszą)
- "1111" nie należy do $L_3$ (4 nie jest liczbą pierwszą)

Jeśli dany ciąg jedynek należy do języka $L_3$, to jego długość jest liczbą pierwszą. To pozwala formalnie opisać kwestię testowania pierwszości dla liczb unarnych.

## Podsumowanie

Operacje na językach, takie jak unia, intersekcja i konkatenacja, pozwalają nam formalnie opisywać różnorodne problemy obliczeniowe. Potęga klina ($L^*$) pozwala na uwzględnienie dowolnej liczby powtórzeń słów z danego języka. Języki, takie jak $L_3$, służyłyby do modelowania problemu testowania pierwszości w liczbach unarnych.

## Języki Formalne

Język formalny to dowolny zbiór stoje nad pewnym alfabetem. Alfabet Σ jest skończonym, niepustym zbiorом symboli. Stoje nad alfabetem Σ to ciągi symboli z tego alfabetu, np. "0101", "0000000" lub ε (puste stoje). Język L nad alfabetem Σ to dowolny zbiór tych stoje.

### Operacje na Jęzlach

- **Unia**: $L_1 \cup L_2$ - to język zawierający wszystkie słowa należące jednocześnie do $L_1$ lub $L_2$.
- **Intersekcja**: $L_1 \cap L_2 = \{xy | x \in L_1, y \in L_2\}$ - to język zawierający wszystkie kombinacje słów ze $L_1$ i $L_2$.
- **Konkatenacja**: $L_1 \rightarrow L_2 = L_1L_2$ - to język zawierający wszystkie możliwe konkatenacje słów ze $L_1$ i $L_2$.
- **Potęga klina**: $L^* = \{\varepsilon\} \cup L \cup L^2 \cup L^3 \cup \ldots$ - to język zawierający puste stoje oraz wszystkie powtarzające się konkatenacje słów ze $L$.

### Problem Decyzyjny

Każdy język L definiuje problem decyzyjny:

Problem: $\Pi_L$

Dane: $x \in \Sigma^*$ (zbiór wszystkich napisów nad Σ)

Pytanie: Czy $x \in L$?

Każdy sensowny problem decyzyjny definiuje język poprzez funkcję kodującą, która jednoznacznie i efektywnie reprezentuje obiekty matematyczne jako napisy nad alfabetem. Na przykład, jeśli x jest liczbą naturalną, jej kodowanie w systemie binarnym jest zapisywane jako $\langle x \rangle$. Dla pary liczb naturalnych x i y, ich kodowanie może być zrobione jako $\langle x \rangle \# \langle y \rangle$, gdzie # jest symbolikiem oddzielającym je. Jeśli x to graf, jego kodowanie może być macierzą sąsiedztwa lub inną reprezentacją.

### Przykłady Kodowania

- **Kodowanie liczby**: Jeśli x = 3, to $\langle x \rangle = 11$.
- **Kodowanie pary liczb**: Jeśli x = 3 i y = 2, to $\langle x, y \rangle = 11 \# 10$.
- **Kodowanie grafu**: Graf G kodowany jako $\langle G \rangle = \text{macierz sąsiedztwa}$.

Problem decyzyjny dla języka L definiuje pytanie, czy dany napis należy do języka L.

## Definicja Maszyny Turinga

Maszyna Turinga jest abstrakcyjnym modelem obliczeń, który opisuje proces obliczeń za pomocą konfiguracji taśmy, głowicy piszącej i stanów. Formalnie definiuje się ją jako osiemkową krotkę:

$$ M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_N, \square) $$

gdzie:
- $\Sigma$ – alfabet wejściowy (blank nie należy do $\Sigma$)
- $\Gamma$ – alfabet roboczy (blank należy do $\Gamma$), $\Sigma \subset \Gamma$
- $Q$ – skończony zbiór stanów
- $\delta: Q \times \Gamma \rightarrow Q \times \Gamma \times \{L, R\}$ – funkcja przejść
- $q_s \in Q$ – stan początkowy
- $q_y \in Q$ – stan akceptacji
- $q_N \in Q$ – stan odrzucenia
- $\square$ – symbol pusty

Konfiguracja maszyny Turinga to napis postaci $\alpha q \beta$, gdzie $\alpha, \beta \in \Gamma^*$.

## Kodowanie Obiektów

Kodowanie obiektów jest kluczowe dla formalnego opisu problemów decyzyjnych. Definicje kodowania dla różnych typów obiektów są następujące:

- **Liczby naturalne**: Jeśli $x = 3$, to $\langle x \rangle = 11$.
- **Pary liczb**: Jeśli $x = 3$ i $y = 2$, to $\langle x, y \rangle = 11 \# 10$.
- **Grafy**: Graf G kodowany jako $\langle G \rangle = \text{macierz sąsiedztwa}$.

Problem decyzyjny dla języka L definiuje pytanie, czy dany napis należy do języka L.

## Maszyna Turinga w Praktyce

Maszyna Turinga ma pewne kluczowe cechy:
- Ma kartkę papieru (taśmę) nieskończoną w jednym kierunku.
- Mieści się na kartce oznaczenia stanów i symbole.
- W każdym momencie wie, jakie są jej obecne oznaczenia (stany i symbole).

Konfiguracja maszyny Turinga to snapshot jej działania, czyli stan maszyny oraz symboli na taśmie. Funkcja przejść $\delta$ określa, co maszyna robi na podstawie bieżącego stanu i znaku na taśmie: zmienia znak, przechodzi do innego stanu i przesuwa głowicę w lewo lub prawo.

## Problem Decyzyjny

Problem decyzyjny dla języka L definiuje pytanie:

**Problem**: $\Pi_L$

Dane: $x \in \Sigma^*$

Pytanie: Czy $x \in L$?

Każdy język L definiuje problem decyzyjny, a każdy sensowny problem decyzyjny definiuje język.

## Maszyna Turinga jako Model Obliczeń

Maszyna Turinga jest abstrakcyjnym modelowaniem obliczeń, który pozwala formalnie opisać i analizować problemy. Kluczowe cechy maszyny Turinga to:
- Taśma nieskończona
- Głowica pisząca-czytająca
- Stan obecny

Funkcja przejść $\delta$ opisuje, jak maszyna reaguje na bieżący symbol i stan, zmieniając symbol, przenosząc głowicę i zmieniając stan.

## Złożoność Kołmogorowa

Złożoność kołmogorowa to złożoność konkretnych napisów, gdzie trzeba bardzo precyzyjnie kodować wszystko. W praktyce komputery stosują konwencje, takie jak 64-bitowe liczby, co ogranicza złożoność do maneglowania tą konwencją. Procesy obliczeń w modelu maszyny Turinga nie mają takich ukrytych stałych, co pozwala na bardziej generalne podejście.

## Formalna Definicja Maszyny Turinga

Formalnie definiujemy maszynę Turinga jako:

$$ M = (Q, \Sigma, \Gamma, \delta, q_s, q_y, q_N) $$

gdzie:
- $Q$ – skończony zbiór stanów
- $\Sigma$ – alfabet wejściowy
- $\Gamma$ – alfabet roboczy
- $\delta: Q \times \Gamma \rightarrow Q \times \Gamma \times \{L, R\}$ – funkcja przejść
- $q_s \in Q$ – stan początkowy
- $q_y \in Q$ – stan akceptacji
- $q_N \in Q$ – stan odrzucenia

Konfiguracja maszyny Turinga to napis postaci $\alpha q \beta$, gdzie $\alpha, \beta \in \Gamma^*$.

## Konfiguracja Maszyny Turinga

Konfiguracja maszyny Turinga jest zdefiniowana jako dowolny napis postaci:

$$ \alpha q \beta $$

gdzie:
- $\alpha, \beta \in \Gamma^*$
- $|\beta| \geq 1$
- $q \in Q$

Ta konfiguracja reprezentuje stan obliczenia, w którym na taśmie przed głowicą znajduje się napis $\alpha$, głowica patrzy na pierwszy symbol beta, a jednocześnie jesteśmy w stanie $q$. Czyli konfiguracja daje nam snapshot wykonania maszyny Turinga.

## Problem Decyzyjny i Maszyna Turinga

Problem decyzyjny dla języka L definiuje się jako:

Problem: $\Pi_L$

Dane: $x \in \Sigma^*$

Pytanie: Czy $x \in L$?

Każdy język L definiuje problem decyzyjny, a każdy sensowny problem decyzyjny definiuje język. To pozwala nam formalnie opisać problemy, które możemy rozwiązać za pomocą maszyn Turinga.

## Przykład: Problem Factoring-Dec

Problem factoring-dec jest przykładem problemu decyzyjnego. Zadaniem jest sprawdzenie, czy dana liczba $n$ ma dzielnik pierwszy mniejszy lub równy $k$. Formalna definicja tego problemu to:

Problem: Factoring-Dec
Dane: $n \in \mathbb{N}$, $k \in \mathbb{N}$
Zadanie: Czy istnieje dzielnik pierwszy $p$, takie że $1 < p \leq k$ i $p | n$?

## Podsumowanie

- Maszyna Turinga umożliwia formalne opisanie procesów obliczeń.
- Problemy decyzyjne są kluczowe w teorii komputerów.
- Maszyna Turinga jest abstrakcyjnym modelowaniem obliczeń, które pozwala nam formalnie opisać i analizować problemy.

## Problem Decyzyjny i Maszyna Turinga

Problem decyzyjny to formalna definicja problemu, który może być rozwiązywany przez maszynę Turinga. Problem decyzyjny dla języka $L$ definiuje się jako:

- **Problem**: $\Pi_L$
- **Dane**: $x \in \Sigma^*$
- **Pytanie**: Czy $x \in L$?

Maszyna Turinga umożliwia formalne opisanie procesów obliczeń, a problemy decyzyjne są kluczowe w teorii komputerów.

### Przykład: Problem Factoring-Dec

Problem factoring-dec jest przykładem problemu decyzyjnego. Zadaniem jest sprawdzenie, czy dana liczba $n$ ma dzielnik pierwszy mniejszy lub równy $k$. Formalnie:

- **Problem**: Factoring-Dec
- **Dane**: $n \in \mathbb{N}$, $k \in \mathbb{N}$
- **Pytanie**: Czy istnieje dzielnik pierwszy $p$ tak, że $1 < p \leq k$ i $p | n$ ?

Jeśli potrafimy rozwiązać problem factoring, to możemy również rozwiązać problem factoring-dec, ponieważ problem factoring-dec jest podproblemem problemu factoring.

### Klasyfikacja Problematyczna

Nie wszystkie problemy decyzyjne są równoważne w trudności. Istnieją problemy, dla których zawsze istnieje rozwiązanie, ale nie jest łatwe jego znalezienie. Na przykład, problem znajdywania dwóch elementów w ciągu o długości $n+1$ jest prostym problemem decyzyjnym, ponieważ odpowiedź na pytanie "czy jakieś dwa elementy są takie same" jest oczywistą "tak". Jednak jeśli ten zbiór jest dany w sposób implicytowy, znalezienie tych elementów może być trudne.

### Złożoność Problemów Decyzyjnych

Problem decyzyjny można formalnie opisać jako para $(D_\Pi, Y_\Pi)$, gdzie:
- **$D_\Pi$** - zbiór egzemplarzy problemu
- **$Y_\Pi \subseteq D_\Pi$** - zbiór egzemplarzy z odpowiedzią "tak"

Przykład: Problem drzewa (Tree) to para $(D_{\text{Tree}}, Y_{\text{Tree}})$:
- **$D_{\text{Tree}}$** - zbiór grafów nieskierowanych
- **$Y_{\text{Tree}$}** - zbiór spójnych grafów acyklicznych

### Maszyna Turinga i Problemy Decyzyjne

Konfiguracja maszyny Turinga to snapshot jej działania, czyli stan maszyny oraz symboli na taśmie. Definicja maszyny Turinga to osiemkowa krotka:

$$ M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_N, \square) $$

gdzie:
- $\Sigma$ – alfabet wejściowy (blank nie należy do $\Sigma$)
- $\Gamma$ – alfabet roboczy (blank należy do $\Gamma$), $\Sigma \subset \Gamma$
- $\square$ – symbol pusty
- $Q$ – skończony zbiór stanów
- $\delta: (\Gamma \times Q) \rightarrow (\Gamma \times Q \times \{\leftarrow, \rightarrow\})$ – funkcja przejścia

Maszyna Turinga ma kartkę papieru (taśmę) nieskończoną w jednym kierunku, mieści się na kartce oznaczenia stanów i symbole, a w każdym momencie wie, jakie są jej obecne oznaczenia (stany i symbole).

### Przykład Problemu Decyzyjnego: Vertex Cover

Problem vertex cover to przykład problemu decyzyjnego. Zadaniem jest znalezienie możliwie jak najmniejszej liczby wierzchołków takich, że każda krawędź dotyka przynajmniej jednego z tych wierzchołków. Formalnie:

- **Problem**: Vertex Cover-Dec
- **Dane**: graf G i liczba k
- **Pytanie**: Czy da się wybrać k wierzchołków tak, że każda krawędź dotyka co najmniej jednego z nich?

Zdefiniowany jako problem decyzyjny, ten problem jest łatwy do modelowania przez maszynę Turinga.

### Konfiguracja Maszyny Turinga

Konfiguracja maszyny Turinga to snapshot jej działania, czyli stan maszyny oraz symboli na taśmie. Na przykład, konfiguracja [1/011] qY [011] oznacza, że maszyna znajduje się w stanie qY, a na taśmie widoczne są symbole 1, 0, 1, 1.

## Podsumowanie

Problemy decyzyjne są kluczowe w teorii komputerów, ponieważ pozwalamy nam formalnie opisać i analizować problemy obliczeniowe. Maszyna Turinga umożliwia formalne opisanie procesów obliczeń, a problem factoring-dec pokazuje, jak można sformułować trudne problemy decyzyjne.
