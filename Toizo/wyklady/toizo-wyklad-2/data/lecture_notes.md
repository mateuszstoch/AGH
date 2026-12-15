# Notatki z wykładu

## Podsumowanie

Wykład skupił się na definicji i analizie konцепcji maszyny Turinga oraz jej relacji z rozpoznawaniem języków. Przedstawił podstawowe definicje, takie jak konfiguracje maszyny Turinga i relacje między nimi. Wykazano różnice między akceptowaniem a rozstrzyganiem języka przez maszynę Turinga. Podkreślono klasy języków RE (równoliczne) i R (rozstrzygalnych), przedstawiono diagram ich relacji. Dyskusja prowadziła do problemu stopu i twierdzenia o akceptowaniu języka przez maszyny Turinga. Przedstawiono schemat dowodu dla konwersji wejść i techniki liniowego przyspieszenia. Zakończyło się omówieniem tezy Turinga-Churcha, która stwierdza równoważność modeli obliczeń.

## Spis treści

- Definicja relacji między konfiguracjami maszyny Turinga
- Definicja maszyny Turinga i relacji między konfiguracjami
- Zakończenie
- Definicja Maszyny Turinga
- Definicja Akceptowania Języka przez Maszynę Turinga
- Definicja Rozstrzygania Języka przez Maszynę Turinga
- Podsumowanie
- Definicje Akceptowania i Rozstrzygania Języka przez Maszynę Turinga
- Klasa Języków RE i R
- Diagram Relacji Klas Języków
- Problem Stopu i Rozstrzyganie Języka
- Teza Turinga-Churcha
- Twierdzenie o Akceptowaniu Języka przez Maszyny Turinga
- Reprezentacja konfiguracji maszyny symulowanej
- Maszyna Turinga
- Maszyna Symulująca
- Schemat Dowodu
- x1 x2 ... xn # # ...
- Konwersja Wejść
- Zakończenie dowodu liniowego przyspieszenia

---

## Definicja relacji między konfiguracjami maszyny Turinga

### Relacja $\mathbf{1}_M$

Definiujemy relację $\mathbf{1}_M$ między konfiguracjami maszyny Turinga $M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_N, \square)$ w następujący sposób:

Jeśli funkcja przejścia $\delta(l, q) = (c, q', \leftarrow)$, to:
$$ \alpha q l \beta \mathbf{1}_M \alpha q' a c \beta $$

To oznacza, że jeśli maszyna znajduje się w stanie $q$ i widzi symbol $l$, a następnie wykonuje krok w lewo, zapisując symbol $c$ i przechodząc do stanu $q'$, to konfiguracja $\alpha q l \beta$ jest w relacji $\mathbf{1}_M$ z konfiguracją $\alpha q' a c \beta$.

### Relacja $\overline{t_M}$

Analogicznie definiujemy relację $\overline{t_M}$:

Jeśli $\delta(l, q) = (c, q', \rightarrow)$, to:
$$ \alpha q l \beta \overline{t_M} \alpha c q' \beta $$

To oznacza, że jeśli maszyna znajduje się w stanie $q$ i widzi symbol $l$, a następnie wykonuje krok w prawo, zapisując symbol $c$ i przechodząc do stanu $q'$, to konfiguracja $\alpha q l \beta$ jest w relacji $\overline{t_M}$ z konfiguracją $\alpha c q' \beta$.

### Ciche Ignorowanie Błędu

W przypadku braku możliwości wykonania kroku (np. próbka ruchu w lewo z pustego miejsca), definicja relacji jest następująca:

- Jeśli $\delta(l, q) = (c, q', \leftarrow)$ i nie ma symbolu po lewej stronie, to konfiguracja $\alpha q l \beta$ jest w relacji $\mathbf{1}_M$ z konfiguracją $\alpha q' \beta$.
- Analogicznie dla kroku w prawo.

To oznacza, że jeśli maszyna próbuje przesunąć głowicę w lewo z pustego miejsca, to ta operacja jest ignorowana, a maszyna pozostaje na tym samym miejscu, ale przechodzi do innego stanu.

### Przykład Konfiguracji

Konfiguracja maszyny Turinga może być przedstawiona jako:
$$ \alpha q \beta $$
gdzie:
- $\alpha$ - ciąg symboli przed głowicą
- $q$ - bieżący stan maszyny
- $\beta$ - ciąg symboli za głowicą (nieskończony ciąg $\square$)

Przykładowa konfiguracja:
1 0 1 1 ∞ 0 1 1

Gdzie:
- $\alpha = 1 0 1 1$
- $q$ - stan maszyny
- $\beta = ∞ 0 1 1$

### Wyjaśnienie Kroków Maszyny Turinga

Każdy krok maszyny Turinga opisuje się przez trójkę: symbol na którym stoi głowica, bieżący stan i ruch (w lewo lub w prawo). Na przykład:
- $(B, Q, \leftarrow)$ oznacza, że maszyna znajduje się w stanie $Q$ i widzi symbol $B$, a następnie przesuwa się w lewo.
- $(C, Q', \rightarrow)$ oznacza, że maszyna znajduje się w stanie $Q'$ i widzi symbol $C$, a następnie przesuwa się w prawo.

Relacje $\mathbf{1}_M$ i $\overline{t_M}$ formalnie opisują te kroki.

## Definicja maszyny Turinga i relacji między konfiguracjami

### Maszyna Turinga (MT)
Maszyna Turinga jest formalnym modelem obliczeń opisanym jako:
$$ M = (\Sigma, \Gamma, Q, \delta, q_S, q_Y, q_N, \square) $$
gdzie:
- $\Sigma$ - alfabet wejściowy ($\square \notin \Sigma$)
- $\Gamma$ - alfabet roboczy ($\square \in \Gamma$), $\Sigma \subseteq \Gamma$
- $Q$ - skończony zbiór stanów ($q_S, q_Y, q_N \in Q$)
- $\delta: (\Gamma \times Q) \rightarrow (\Gamma \times Q \times \{\leftarrow, \rightarrow\})$ - funkcja przejścia
- $q_S$ - stan statyczny
- $q_Y$ - stan akceptujący
- $q_N$ - stan odrzucający
- $\square$ - symbol pusty

### Konfiguracja maszyny Turinga
Konfiguracja maszyny Turinga to napis postaci:
$$ \alpha q \beta \quad \text{gdzie} \quad \alpha, \beta \in \Gamma^* $$
- $|\beta| \geq 1$
- $q \in Q$

Uwaga: Jeśli za $\beta$ jest niekończenie wiele symboli $\square$, to konfiguracja ma postać:
$$ \alpha q \downarrow \square $$

### Relacja między konfiguracjami
Definiujemy relację $t_M$ między konfiguracjami $M$ w następujący sposób:

Jeśli $\delta(v, q) = (c, q', \leftarrow)$ to
$$ \alpha q \beta \stackrel{t_M}{\longrightarrow} \alpha q' \alpha c \beta $$

Jeśli $\delta(v, q) = (c, q', \rightarrow)$ to
$$ \alpha q \beta \stackrel{t_M}{\longrightarrow} \alpha c q' \beta \square $$

Jeśli $\delta(v, q) = (c, q', \leftarrow)$ to
$$ \varepsilon q \beta \stackrel{t_M}{\longrightarrow} \varepsilon q' c \beta \square $$

### Akceptowanie słowa przez maszynę Turinga
Maszyna Turinga $M$ akceptuje słowo $x \in \Sigma^*$ jeśli:
$$ q_S x \stackrel{t_M^*}{\longrightarrow} q_Y \beta \quad \text{lub} \quad q_S x \stackrel{t_M^*}{\longrightarrow} q_N \beta $$
gdzie $q_Y$ jest stanem akceptującym, a $q_N$ - odrzucającym.

### Definicja relacji $t_M^*$
Definiujemy relację $t_M^*$ między konfiguracjami jako ciąg kroków:
$$ \alpha_0 q_0 \beta_0, \alpha_1 q_1 \beta_1, \ldots, \alpha_t q_t \beta_t $$
także:
- $\alpha_0 q_0 \beta_0 = \alpha q \beta$
- $\alpha_t q_t \beta_t = x q' y$
- dla $i \in \{1, \ldots, t\}$: $\alpha_{i-1} q_{i-1} \beta_i \stackrel{t_M}{\longrightarrow} \alpha_i q_i \beta_i$

### Ignorowanie błędu
Ignorowanie błędu oznacza, że maszyna może przeskoczyć pewne sytuacje bez wpływu na dalsze obliczenia. Ciche ignorowanie "utrudnienia dotyczącego haku możliwego kroku" to sposób, w jaki ta funkcjonalność jest zaimplementowana w definicji relacji $t_M$.

## Zakończenie

Dzięki tej definicji możemy dokładnie opisać, jak maszyna Turinga wykonuje obliczenia i akceptuje słowa.

## Definicja Maszyny Turinga

Maszyna Turinga $M$ jest opisana jako:
$$ M = (\Sigma, \Gamma, Q, \delta, q_S, q_Y, q_N, \square) $$
gdzie:
- $\Sigma$ – alfabet wejściowy (symbol pusty $\square \notin \Sigma$)
- $\Gamma$ – alfabet roboczy (symbol pusty $\square \in \Gamma$), $\Sigma \subseteq \Gamma$
- $\square$ – symbol pusty
- $Q$ – skończony zbiór stanów ($q_S, q_Y, q_N \in Q$)
- $q_S$ – stan statyczny
- $q_Y$ – stan akceptujący
- $q_N$ – stan odrzucający
- $\delta: \left( \Gamma \times Q \right) \rightarrow \left( \Gamma \times Q \times \{ \leftarrow, \rightarrow \} \right)$ – funkcja przejścia

Konfiguracja maszyny Turinga to napis postaci:
$$ \alpha q \beta $$
gdzie:
- $\alpha, \beta \in \Gamma^*$
- $|\beta| \geq 1$
- $q \in Q$

(czytamy jako, że za $\beta$ jest nieskończony ciąg symboli $\square$)

## Definicja Akceptowania Języka przez Maszynę Turinga

Maszyna Turinga $M$ akceptuje język $L \subseteq \Sigma^*$, jeśli dla każdego słowa $x \in L$:
$$ q_S \stackrel{M}{\rightarrow}^* q_Y \beta \quad (\text{kiedy } \alpha \in \Gamma^*, \beta \in \Gamma^+). $$

Jest to zdefiniowane jako:
- Każde słowo z języka musi być zaakceptowane.
- Słowa spoza języka mogą być odrzucone wprost lub przez działanie w nieskończoność.

Definicje notacji:
- $RE = \{L \subseteq \Sigma^* \mid \exists \text{TM } M [L(M) = L]\}$
- $R = \{L \subseteq \Sigma^* \mid \exists \text{TM } M [M \text{ rozstrzyga o języku } L]\}$

Klasa RE zawiera języki, które są rekurncyjnie przeliczalne (akceptowane przez maszynę Turinga).
Klasa R zawiera języki, które są rekurncyjne (rozstrzygane przez maszynę Turinga).

## Definicja Rozstrzygania Języka przez Maszynę Turinga

Maszyna Turinga $M$ rozstrzyga o języku $L \subseteq \Sigma^*$, jeśli:
1. Akceptuje każde słowo z języka.
2. Odrzuca każde słowo spoza języka.

Zdefiniowana jest jako:
$$ M \text{ rozstrzyga o języku } L \subseteq \Sigma^* $$

Notacja:
- $M -$ maszyna Turinga
- $L(M) -$ język akceptowany przez maszynę $M$

Definicje notacji:
- $RE = \{L \subseteq \Sigma^* \mid (\exists M) [L(M) = L]\}$
- $R = \{L \subseteq \Sigma^* \mid (\exists M) [M \text{ rozstrzyga o języku } L]\}$

## Podsumowanie

Definicje akceptowania i rozstrzygania języków przez maszyny Turinga są kluczowe w teorii obliczeń. Klasa RE zawiera języki rekurncyjnie przeliczalne, a klasa R – rekurncyjne języki.

## Definicje Akceptowania i Rozstrzygania Języka przez Maszynę Turinga

Definiujemy, że maszyna Turinga $M$ akceptuje język $L \subseteq \Sigma^*$, jeśli dla każdego słowa $x \in \Sigma^*$:

- Jeśli $x \in L$, to maszyna $M$ akceptuje słowo $x$.
- Jeśli $x \notin L$, to maszyna $M$ odrzuca słowo $x$.

Formalnie:

$$ M \text{ akceptuje } x \iff x \in L(M) $$

Maszyna $M$ rozstrzyga o języku $L \subseteq \Sigma^*$, jeśli:

- Akceptuje każde słowo z języka.
- Odrzuca każde słowo spoza języka.

Formalnie:

$$ M \text{ rozstrzyga o } L \iff (\forall x \in \Sigma^*) [x \in L \implies M \text{ akceptuje } x] \land (\forall x \in \Sigma^*) [x \notin L \implies M \text{ odrzuca } x] $$

## Klasa Języków RE i R

Definicje klas języków:

- **Klasa RE (rekursywnie przeliczalnych języków)**:
  $$ \text{RE} = \left\{ L \subseteq \Sigma^* \middle| (\exists M \in \mathcal{N}) [L(M) = L] \right\} $$
  
  - Zbiór języków, które są rekursywnie przeliczalne, tzn. istnieje maszyna Turinga $M$, która akceptuje język $L$.

- **Klasa R (rekursyjnych języków)**:
  $$ \text{R} = \left\{ L \subseteq \Sigma^* \middle| (\exists M \in \mathcal{N}) [M \text{ rozstrzyga o języku } L] \right\} $$
  
  - Zbiór języków, dla których istnieje maszyna Turinga, która rozstrzyga o języku.

- **Klasa coRE** (dopelnienia języków z klasy RE):
  $$ \text{coRE} = \{ \overline{L} \mid L \in \text{RE} \} $$
  
  - Zbiór języków, które są dopelnieniami języków z klasy RE.

## Diagram Relacji Klas Języków

Zbiór wszystkich języków zawiera klasę R, która jest mniejsza lub równa klasy RE. Klasy RE i coRE są symetrycznie ułożone względem zbioru wszystkich języków:

```mermaid
graph LR;
    A[Wszechobecny zbiór języków] --> B[RE];
    B --> C[R];
    B --> D[coRE];
```

## Problem Stopu i Rozstrzyganie Języka

Problem stopu polega na sprawdzeniu, czy dana maszyna Turinga na danym słowie się zatrzyma. Rozstrzyganie języka wymaga, aby maszyna akceptowała każde słowo z języka i odrzucała każde słowo spoza języka. W rozstrzyganiu języka nie ma konieczności zakończenia obliczeń na słowach spoza języka, co różni je od problemu stopu.

## Teza Turinga-Churcha

Teza stwierdza, że pojęcie maszyny Turinga jest równoważne intuicyjnemu pojęciu algorytmu. Choć nie da się tego udowodnić formalnie, matematycy i naukowcy zgodzą się z nią pod warunkiem, że pokazano wiele równoważnych modeli obliczeń. W tym kontekście teza opiera się na wielu dowodzeniach równoważności między różnymi modelami obliczeń, co daje silny społeczny dowód jej prawdziwości.

### Rozszerzenia Maszyny Turinga

Maszyna Turinga może być rozszerzona w kilku sposobach:
1. **Maszyna z taśmą nieskończoną w obie strony**: Ta maszyna ma taśmę nieskończoną w obie strony, co pozwala głowie poruszać się wolniej lub szybciej bez ograniczeń.
2. **Maszyna k-taśmowa (k ∈ IN, stała)**: Ta maszyna posiada k taśm, gdzie każda taśma ma swoją własną głowicę, która może przeprowadzić indywidualne operacje.

### Definicja Funkcji Przejścia

Funkcja przejścia dla maszyny k-taśmowej jest zdefiniowana jako:
$$
\delta: \left( \Gamma^k \times Q \right) \rightarrow \left( \Gamma^k \times Q \times \{ \leftarrow, \rightarrow, \cdot \}^k \right)
$$
gdzie:
- $\Gamma$ to alfabet taśmy,
- $Q$ to zbiór stanów,
- $\leftarrow$, $\rightarrow$, $\cdot$ reprezentują ruchy głowicy: w lewo, w prawo i pozostanie na miejscu.

Przykład funkcji przejścia dla trzytaśmowej maszyny Turinga:
$$
\delta(a, b, a, q) = (b, c, a, q')
$$
co oznacza, że jeśli maszyna znajduje się w stanie $q$ i widzi symbole $(a, b, a)$ na.taśmach, to zamieni te symbole na $(b, c, a)$, zmieni stan na $q'$, a każda z głowic poruszy się w lewo.

### Twierdzenie Równoważności

Twierdzenie stwierdza, że język jest akceptowany przez k-taśmową maszynę Turinga wtedy i tylko wtedy, gdy jest akceptowany przez jednotaśmową maszynę Turinga. Zatem, nie ma znaczenia, czy używamy jednego lub kilku taśm do rozstrzygnięcia języka.

### Dowód

Dowód polega na tym, że jeśli język L jest akceptowany przez jednotaśmową maszynę Turinga, to można go również akceptować przez k-taśmową maszynę Turinga. Na przykład, dla trzytaśmowej maszyny:
- Każde stanowe przejście jednotaśmowej maszyny może być przekształcone w odpowiednie przejście dla trzytaśmowej.
- Kolejność ruchów na różnych taśmach może być harmonizowana tak, aby zachować poprawność obliczeń.

Zatem, jeśli język L może być akceptowany szybciej na dwutaśmowej maszynie, to na jednotaśmowej też damy radę, choć może to wymagać większej liczby kroków.

## Podsumowanie

Teza Turinga-Churcha stwierdza, że pojęcie maszyny Turinga jest równoważne intuicyjnemu pojęciu algorytmu. Rozszerzenia maszyny Turinga, takie jak taśma nieskończona w obie strony i wielotaśmowe maszyny, nie zmieniają podstawowego pojęcia obliczalności. Twierdzenie pokazuje, że język jest akceptowany przez k-taśmową maszynę Turinga wtedy i tylko wtedy, gdy jest akceptowany przez jednotaśmową.

## Twierdzenie o Akceptowaniu Języka przez Maszyny Turinga

### Podsumowanie

Twierdzenie stwierdza, że język $L$ jest akceptowany przez k-taśmową maszynę Turinga wtedy i tylko wtedy, gdy jest akceptowany przez 1-taśmową maszynę Turinga. Dowód tego twierdzenia polega na symulacji k-taśmowej maszyny Turinga na 1-taśmowej.

### Schemat Dowodu

1. **Reprezentacja Konfiguracji:**
   - Definiujemy alfabet dla 1-taśmowej maszyny Turinga jako $\Gamma' = \Sigma \cup \{\#, \square\} \cup \{s' \mid s \in \Gamma\}$, gdzie $\Gamma$ to standardowy alfabet maszyny Turinga.
   - Reprezentujemy konfigurację k-taśmowej maszyny Turinga na jednym taśmie 1-taśmowej maszyny Turinga poprzez użycie symboli hash (\#) do oddzielenia różnych sekcji taśmy (każda sekcja odpowiada jednej z k taśm).

2. **Symulacja Kroków Maszyny:**
   - Symulujemy każdy krok k-taśmowej maszyny Turinga na 1-taśmowej maszynie Turinga, zachowując pozycje głowic i stan maszyny.
   - Używamy specjalnych symboli (np. $q'$) do reprezentowania stanów i pozycji głowic.

### Przykład

Dla słowa `x y x x` w trzech taśmach:
- Taśma 1: `x y x x`
- Taśma 2: `x y y y x`
- Taśma 3: `x x y`

Reprezentacja na 1-taśmowej maszynie Turinga:
##x y x x #x y y y x #x x y

### Dowód

1. **Jeśli L jest akceptowany przez 1-taśmową maszynę Turinga:**
   - Każde kroki k-taśmowej maszyny można symulować na 1-taśmowej maszynie Turinga, zachowując poprawność obliczeń.

2. **Jeśli L jest akceptowany przez k-taśmową maszynę Turinga:**
   - Możemy zasymulować działania k-taśmowej maszyny na 1-taśmowej maszynie Turinga, używając symboli hash (\#) do reprezentacji taśm i pozycji głowic.

### Zakończenie

Teza Turinga-Churcha stwierdza, że pojęcie maszyny Turinga jest równoważne intuicyjnemu pojęciu algorytmu. Rozszerzenia maszyny Turinga, takie jak wielotaśmowe maszyny, nie zmieniają podstawowego pojęcia obliczalności.

## Reprezentacja konfiguracji maszyny symulowanej

### Maszyna Symulowana i Symulująca

Maszyna symulowana $M = (\Gamma, \Sigma, Q, \delta, q_s, q_y, q_n, \square)$ ma kilka taśm, które są reprezentowane jako sekcje tekstu na jednej taśmie maszyny symulującej. Ta sama konfiguracja jest opisana za pomocą symboli hash (\#), które oddzielają różne sekcje. Symboly prim ($s'$) reprezentują stan głowicy na danej taśmie.

### Schemat Dowodu

1. **Reprezentacja Konfiguracji**:
   - Konfigurację maszyny symulowanej reprezentujemy na taśmie symulującej używając symboli hash (\#) do oddzielenia sekcji.
   - Dla każdego symbolu na taśmie symulowanej istnieje jego wersja z primem (np., jeśli na symulowanej taśmie jest "x", to na symulującej będzie "x'").

2. **Wykonanie Pojedynczego Kroku**:
   - Przesuwamy głowicę od pierwszego do ostatniego hasza, zapamiętując symbola podglądanego przez symulowaną maszynę.
   - Utrzymanie głowicy od ostatniego hasza do pierwszego, wykonując takie same ruchy, jak symulowana maszyna.

3. **Problem Rozmiaru Taśmy**:
   - Podczas symulowania kroku maszyny symulowanej może się pojawić sytuacja, gdy trzeba przesunąć zawartość taśmy w prawo po trafieniu na hash. W takim przypadku, musimy rozszerzyć taśmę dodając nowe pola po hash.

### Przykład

Na przykład, jeśli maszyna symulowana ma konfigurację `xyxx #xyyyx #xxyyyx`, to na taśmie symulującej będzie wyglądało tak:

##xyx
xyx
##xyyyx
##xxyyyx
##xxyx
##xy
## 

Głowica przechodzi od pierwszego do ostatniego hasza, rejestrując stan głowic na każdej sekcji.

### Problem Miejscowości

- Jeśli podczas symulacji kroku maszyna symulowana próbuje przesunąć głowicę po hash, to musimy rozszerzyć taśmę, przesuwając zawartość w prawo.
- To jest problem, ponieważ może spowodować brak miejsca na taśmie symulującej.

### Zakończenie

Przez tą procedurę możemy symulować działania wielotaśmowej maszyny Turinga na jednej taśmie. Krok po kroku reprezentujemy stan maszyny symulowanej i wykonujemy odpowiednie operacje, co pokazuje równoważność obu typów maszyn Turinga.

## Maszyna Turinga

Maszyna Turinga (MT) to model obliczeniowy, który składa się z:
- Alfabetu simuluowanego ($\Gamma$)
- Alfabetu wejścia ($\Sigma$)
- Stosunku stanów ($Q$)
- Funkcji przejścia ($\delta$)
- Stanu początkowego ($q_s$)
- Stanów akceptujących ($q_y$, $q_N$)
- Symbolu blanka ($\square$)

## Maszyna Symulująca

Maszyna symulująca (M') jest konstrukcją, która reprezentuje działania wielotaśmowej maszyny Turinga na jednej taśmie. Jej definicja obejmuje:
- Alfabet simuluowanego ($\Gamma'$), który zawiera dodatkowe symbole, takie jak hash (\#) i sztuczne blanki z primem.
- Stosunek stanów ($Q'$)
- Funkcja przejścia ($\delta'$)
- Stan początkowy ($q_s$)
- Stan akceptujący ($q_y$)
- Stan nieakceptujący ($q_n$)
- Symbol blanka ($\square$)

## Schemat Dowodu

### Krok 1: Reprezentacja Konfiguracji
Konfigurację wielotaśmowej maszyny Turinga reprezentujemy na jednej taśmie za pomocą symboli hash (\#). Na przykład, wejście `xyx` jest przetłumaczone na `#xyx#`.

### Krok 2: Wykonanie Pojedynczego Kroku
- Przesuwamy głowice od pierwszego do ostatniego hash, zapamiętując podglądane przez symulowaną maszynę symbole.
- Utrzymanie głowicy od ostatniego hash do pierwszego, wykonując takie same ruchy głowicy, jakie wykonuje maszyna symulowana.

### Problem!
Podczas symulacji kroku maszyna może spotkać sytuację, gdy brakuje miejsca na taśmie. Jeśli wykonując krok w prawo trafiemy na hash, musimy rozszerzyć taśmę, przesuwając zawartość w prawo.

### Krok 3: Konwersja Wejść
Przed rozpoczęciem obliczeń, maszyna symulowana ma słowo wejściowe na swojej pierwszej taśmie. Maszyna symulująca powinna zapisywać konfigurację w formacie, który zawiera symbol hash na początku i resztę wejścia po nim. Na przykład, dla wejścia `x1 x2 ... xn` konwersja jest następująca:
## x1 x2 ... xn # # ...

## Zakończenie

Każdy krok schematu dowodu jest niezbędny, aby pokazać równoważność wielotaśmowej maszyny Turinga i jednostronowej maszyny Turinga. Po przejściu przez wszystkie kroki, maszyna symulująca akceptuje lub odrzuca słowo, co odpowiada zachowaniu oryginalnej maszyny Turinga.

## Konwersja Wejść

### Maszyna Symulowana
Maszyna symulowana ma wejście przedstawione na taśmie, gdzie symboly wejściowe są rozdzielone tylko przez spacje:
$$ \begin{array}{|c|}
\hline
x_1 \, x_2 \, x_3 \, \ldots \, x_n \\
\hline
\end{array} $$

### Maszyna Symulująca
Maszyna symulująca musi zapisywać ten sam wejście na swojej taśmie, ale z dodatkowymi znakami hash (`#`) oddzielającymi różne części konfiguracji. Na przykład, dla wejścia `x1 x2 ... xn` konwersja wygląda następująco:
$$
\# \, x_1 \, x_2 \, x_3 \, \ldots \, x_n \, \# \, \cdot' \, \#
$$
Gdzie `#` oznacza granice wejścia i `·'` jest symbolikiem używanym do reprezentowania stanu maszyny.

### Problem!
Podczas symulacji kroku, jeśli maszyna symulowana trafi na `#`, to musimy zarejestrować wszystkie pola od tego `#` do końca taśmy. To oznacza, że musimy przepisać wszystkie symbole po `#` na taśmie symulatora.

## Zakończenie

Konwersja wejść jest kluczowa w symulacji wielotaśmowej maszyny Turinga przez jednostronną maszynę Turinga. Dzięki temu możemy przechowywać i symulować zachowanie oryginalnej maszyny na jednej taśmie, co ułatwia porównanie i dowodzenie równoważności obu typów maszyn.

## Zakończenie dowodu liniowego przyspieszenia

W tym fragmencie wykładu omawiamy zagadnienie wykrywania zapętlenia w maszynie Turinga podczas symulacji wielotaśmowej maszyny Turinga przez jednostronną maszynę Turinga.

### Wykrywanie Zapętlenia

Podczas symulacji wielotaśmowej maszyny Turinga przez jednostronną maszynę Turinga musimy mieć pewność, że nasza symulacja nie wpada w nieskończoną pętlę. Jeśli maszyna symulowana trafi na konfigurację, która już była wcześniej (np. gdy powtarzamy zachowanie maszyny na stałą liczbie komórek taśmy), to oznacza, że wpadliśmy w pętlę. Aby wykryć takie zapętlenie, musimy zastosować następujące kroki:

1. **Reprezentacja Konfiguracji**: Przedstawiać konfiguracje maszyny Turinga na jednej taśmie za pomocą specjalnych symboli, np. `#` jako granicę wejścia i `·'` do reprezentowania stanu.
2. **Przechowywanie Stanów**: Zapisywać wszystkie możliwe stany i ich położenia na taśmie, aby móc wykryć powtórzenia.
3. **Sprawdzanie Zapętlenia**: Gdy wykonujemy więcej kroków niż jest możliwe dla danej liczby różnych wartości na taśmie (razy liczba stanów i pozycji głowicy), to znaczy, że powtarzamy konfigurację.

### Przykład

Na tablicy przedstawiono diagram przetwarzania danych, który ilustruje proces wykrywania zapętlenia:

- Na górze znajduje się narysowany prostokąt z trzema kolumnami zawierającymi liczby 8, 6 i 1.
- Poniżej prostokąta znajduje się narysowany prostokąt z liczbami 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0.
- Poniżej tego prostokąta znajduje się narysowany prostokąt z literą "d" i indeksem 9.
- Strzałki wskazują na różne elementy, sugerując proces przetwarzania danych.

### Zakończenie Wykładu

Wykład kończy się wyjaśnieniem, że jeśli symulacja wpada w pętlę, możemy ją wykryć i odpowiednio obsłużyć. Autor podkreśla, że nie ma więcej pytań od uczestników, a nagrywanie jest wyłączone.
