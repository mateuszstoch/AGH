# Notatki z wykładu

## Podsumowanie

The lecture covered several key concepts in theoretical computer science, including the operation of a Turing machine with a printer and one with two tapes as enumerators, the concept of a universal Turing machine, properties of decidable and recursively enumerable languages, and the undecidability of certain problems such as the halting problem. It also discussed encoding languages using a universal Turing machine and the method of diagonalization to prove the existence of undecidable problems. The lecture concluded by emphasizing the significance of these concepts in understanding the limits of computation.

## Spis treści

- Maszyna Turinga z drukarką (enumerator)
- Maszyna Turinga z dwukartą (enumerator)
- Uniwersalna maszyna Turinga
- Własności klasy języków rozstrzygalnych i nieograniczonych
- Podsumowanie
- Uniwersalna maszyna Turinga i kodowanie języków
- Problem stopu
- Metoda diagonalizacji

---

## Maszyna Turinga z drukarką (enumerator)

Maszyna Turinga z drukarką, znana również jako enumerator, to specjalna forma maszyny dwutaśmowej. W przeciwieństwie do zwykłej maszyny dwutaśmowej, która ma stan akceptujący/koniecny, enumerator nie posiada tego stanu. Zamiast tego ma dodatkowy stan wyliczenia $q_E$.

### Struktura maszyny

- **Taśma robocza**: Ta taśma służy do obliczeń.
- **Taśma drukarki**: Ta taśma jest używana do wyliczania słów języka. Na niej można zapisywać symbole z alfabetu wejściowego $\Sigma$ lub nie przesuwać głowicy.

### Mechanizm działania

1. **Stan wyliczenia**:
   - Gdy enumerator wchodzi w stan wyliczenia $q_E$, zawartość drugiej taśmy (drukarki) zostaje zatrzymana na pewnym słowie z alfabetu $\Sigma^*$. To słowo jest "wyliczone".
   
2. **Wyliczenie**:
   - Druga taśma jest mazana i głowica wraca na jej początek. Proces wyliczania kontynuuje się od nowego słowa.

### Język wyliczany przez enumerator

- **Definicja**: Jeśli e to jest enumerator, język wyliczany przez e to zbiór wszystkich słów wyliczanych przez e uruchomiony na pustym wejściu: $L(E) = \{ w \mid E(w) \text{ akceptuje} \}$.

- **Interpretacja**: W praktyce, enumerator uruchamiamy z pustym wejściem, a on zaczyna wyliczać wszystkie możliwe słowa języka. Każde wyliczone słowo należy do języka.

### Związki z klasami obliczeń

- **Twierdzenie**: Język L należy do klasy RE (rozstrzygalnych) wtedy i tylko wtedy, gdy istnieje wyliczający go enumerator E, taki że $L(E) = L$. 

To oznacza, że język nieskończony może być "wyliczany" przez enumeratora, który ciągle generuje wszystkie jego słowa.

### Maszyna Turinga z dwukartą (enumerator)

**Definicja**: Maszyna Turinga z dwukartą (enumerator) to typ maszyny Turinga, który:
- Ma dwie taśmy: taśma roboczą i taśmę drukarki.
- Nie ma stanu akceptującego/koncowego.
- Ma dodatkowy stan $q_E$, nazywany stanem wyliczenia.
- Na drugiej taśmie można wytyczone zapisywać symbole z alfabetu $\Sigma$.
- Gdy enumerator uchodzi do stanu wyliczenia:
  - Zatrzymuje drugą taśmę (pierwsze stwo z $\Sigma^*$) zostaje "wyliczone".
  - Druga taśma jest marta, a głowica wraca na początek.

**Język wyliczany przez enumeratora**:
- Definiujemy język wyliczany przez enumeratora E jako $L(E) = \{ w \mid E(w) \text{ akceptuje} \}$.

**Klasa języków RE (rozstrzygalnych)**:
- Język L należy do klasy RE (rozstrzygalnych) wtedy i tylko wtedy, gdy istnieje wyliczający go enumerator E, taki że $L(E) = L$.

### Dowód

1. **Mamy enumeratora E. Chcemy pokazać, że $L(E) \in RE$:**
   - Definiujemy maszynę Turinga M taką, że:
     ```plaintext
     M(x):
     for y ∈ E():
         if x = y: accept
         reject
     ```

2. **Mamy $L \in RE$ i nukamy enumeratora E:**
   - Tworzymy pętlę for k od 1 do ∞:
     ```plaintext
     for k = 1 to ∞:
         for x ∈ Σ^≤k:
             if M(x): enumerate x
     ```

3. **Dowodzenie w obie strony:**
   - Jeśli $L(E) \in RE$, to istnieje enumerator E taki, że $L(E) = L$.
   - Jeśli istnieje enumerator E, to język L należy do klasy RE.

4. **Zakładamy, że mamy enumerator E. Chcemy pokazać, że $L(E) \in RE$:**
   - Definiujemy maszynę Turinga M taką, że:
     ```plaintext
     M(x):
     for y ∈ E():
         if x = y: accept
         reject
     ```
   - Ta maszyna akceptuje słowo x, jeśli x jest wyliczone przez E.

5. **Mamy L ∈ RE i nukamy enumeratora E:**
   - Tworzymy pętlę for k od 1 do ∞, przeglądając wszystkie słowa do długości k:
     ```plaintext
     for k = 1 to ∞:
         for x ∈ Σ^≤k:
             if M(x): enumerate x
     ```

### Przykład

- Maszyna Turinga M symuluje działanie enumeratora E.
- Symulacja zaczyna się od najkrótszych słów (długość 1), a następnie przechodzi do dłuższych.
- Jeśli M(x) akceptuje w k-krokach, to x jest "wyliczone" przez E.

### Podsumowanie

- Maszyna Turinga z dwukartą (enumerator) pozwala na wyliczenie języka nieograniczonego.
- Język L należy do klasy RE wtedy i tylko wtedy, gdy istnieje enumerator E taki, że $L(E) = L$.
- Dowód polega na konstrukcji maszyny Turinga M, która symuluje działanie enumeratora E.

## Maszyna Turinga z dwukartą (enumerator)

### Definicja Maszyny Turinga z dwukartą

Maszyna Turinga z dwukartą (enumerator) to typ specjalnej maszyny Turinga, który ma następujące cechy:
- Nie ma stanu akceptującego/korzystającego.
- Ma dodatkowy stan $q_E$, znany jako stan wyliczenia.
- Na drugiej karcie można wytyczać symboli z alfabetu $\Sigma$.
- Gdy enumerator uchodzi do stanu wyliczenia, zatrzymuje drugą kartę na pierwszym stowarzyszonym z $\Sigma^*$. Stwo zostaje "wyliczone".
- Druga karta jest marana, a głowica wraca na początek.

### Enumeracja Języków

Język L należy do klasy RE wtedy i tylko wtedy, gdy istnieje enumerator E taki, że $L(E) = L$.

### Dowód

1. **Mamy enumeratora E. Chcemy pokazać, że $L(E) \in RE$**

   - Definiujemy maszynę Turinga M tak, aby symulować działanie enumeratora E:
     ```plaintext
     M(x):
         for y ∈ E():
             if x = y: accept
             reject
     ```
   - Definiujemy funkcję E:
     ```plaintext
     E():
         for k = 1 to ∞:
             for x ∈ Σ^≤k:
                 if M(x): enumerate x
     ```

2. **Dowód konsekwencji**

   - Każde słowo, które jest akceptowane przez maszynę M (czyli należące do języka L), zostanie w pewnym momencie wyliczone przez enumeratora E.
   - Jeśli jakieś słowo nie jest akceptowane przez maszynę M, to nigdy go nie wyliczy enumerator E.

3. **Własności Klas R i RE**

   - Klasy R, RE oraz coRE są zamknięte ze względu na podstawowe operacje:
     - Suma ($A \cup B$)
     - Przecięcie ($A \cap B$)
     - Konkatenacja ($AB$)
     - Gwiazdka ($A^*$)

4. **Twierdzenie o równoważności klasy R i RE**

   - Język L należy do klasy R wtedy i tylko wtedy, gdy istnieje enumerator wyliczający go w kolejności niemalejących długości.
   - Twierdzenie udowadnia, że $R = RE \cap coRE$.

### Podsumowanie

- Maszyna Turinga z dwukartą pozwala na wyliczenie języka nieograniczonego.
- Język L należy do klasy RE, jeśli istnieje enumerator E taki, że $L(E) = L$.
- Dowód polega na konstrukcji maszyny Turinga M, która symuluje działanie enumeratora E.

---

**Uwaga:** Wszystkie te informacje są oparte na notatkach z wykładu i nie zawierają dodatkowych informacji spoza tego fragmentu nagrania.

## Uniwersalna maszyna Turinga

Uniwersalna maszyna Turinga (UMT) to koncepcja bardzo ważna w teorii obliczeń. Zawiera ona ideę, że jedna maszyna Turinga może wykonywać zadania, które zwykle wymagają wielu różnych maszyn Turinga specjalizowanych dla konkretnych problemów. UMT umożliwia reprezentację innych maszyn Turinga jako kod, który może być przetwarzany przez samą UMT.

### Definicja UMT

UMT jest opisana jako:
$$ M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_n, \square) $$
gdzie:
- $\Sigma$ – alfabet wejściowy (np. $\{0, 1, \#\}$),
- $\Gamma$ – alfabet roboczy,
- $Q$ – zbiór stanów,
- $\delta: Q \times \Gamma \rightarrow Q \times \Gamma \times \{\leftarrow, \rightarrow\}$ – funkcja przejścia,
- $q_s$ – stan startowy,
- $q_y$ – stan akceptujący,
- $q_n$ – stan odrzucający,
- $\square$ – symbol blanka.

### Kodowanie UMT

Kodowanie UMT polega na zakodowaniu wszystkich jego elementów w postaci binarnej:

1. **Alfabet roboczy** ($\Gamma$):
   - $$ \langle \Gamma \rangle = \langle |\Gamma| \rangle = \ln(|\Gamma|) $$
2. **Zbiór stanów** ($Q$):
   - $$ \langle Q \rangle = \langle |Q| \rangle = \ln(|Q|) $$
3. **Funkcja przejścia** ($\delta$):
   - Zakodowane delta dla konkretnego stanu i symbolu:
     $$ \langle \delta(q, a) \rangle = \# \langle q \rangle \# \langle a \rangle \# \langle q' \rangle \# \langle b \rangle \# \langle m \rangle $$
     gdzie $m \in \{<, \rightarrow\}$.
4. **Cała funkcja przejścia** ($\delta$):
   - $$ \langle \delta \rangle = \# \langle \delta(0, a) \rangle \# \langle \delta(1, a) \rangle \# \ldots \# \langle \delta(|Q| - 1, a) \rangle $$
5. **Kodowanie UMT**:
   - $$ \langle M \rangle = \langle \Gamma \rangle \# \langle Q \rangle \# \langle \delta \rangle \# \# $$

### Konwencje

- Ostatni symbol jest blankiem (np. numer blanka to liczność alfabetu wejściowego).
- Symbole z $\Sigma$ są zakodowane przed symbolemi z $\Gamma$.

## Własności klasy języków rozstrzygalnych i nieograniczonych

- Język $L \in R$ utworzony jest, gdy istnieje enumerator wyliczający go w kolejności niemaksymalnej.
- Twierdzenie o równoważności klasy $R$ i $RE \cap coRE$:
  - $$ \frac{tu}{R} = RE \cap coRE $$
  - Jeśli $L, \overline{L} \in RE$, to $L \in R$.

## Podsumowanie

UMT pozwala na reprezentację innych maszyn Turinga jako kod, który może być przetwarzany przez samą UMT. Kodowanie UMT obejmuje opakowanie wszystkich jego elementów w postaci binarnej, a własności klasy języków rozstrzygalnych i nieograniczonych pokazują, że język należy do klasy $R$, jeśli istnieje enumerator wyliczający go w kolejności niemaksymalnej.

## Uniwersalna maszyna Turinga

Uniwersalna maszyna Turinga (UMT) to koncept kluczowy w teorii obliczeń, który pozwala na symulację dowolnej innej maszyny Turinga. UMT ma na wejściu opis innej maszyny Turinga oraz jej wejście, a następnie wykonuje obliczenie, jakby była to ta sama maszyna Turinga.

### Kodowanie maszyny Turinga

Każda maszyna Turinga $M$ składa się z czterech głównych elementów:
- Alfabet wejściowy ($\Sigma$)
- Alfabet roboczy ($\Gamma$)
- Zbiór stanów ($Q$)
- Funkcja przejścia ($\delta$)

Kodowanie tych elementów:
1. **Alfabet roboczy** ($\Gamma$):
   - $\langle \Gamma \rangle = \langle |\Gamma| \rangle$, gdzie $|\Gamma|$ oznacza liczbę symboli w alfabetie roboczym.
2. **Zbiór stanów** ($Q$):
   - $\langle Q \rangle = \langle |Q| \rangle$, gdzie $|Q|$ oznacza liczbę stanów.
3. **Funkcja przejścia** ($\delta$):
   - $\delta(q, a) = (q', b, m)$, gdzie $m$ jest kierunkiem ruchu głowicy ($<$ lub $\rightarrow$).
4. **Stan początkowy**, stan akceptacji i stan nieakceptacji:
   - $q_S = 0$
   - $q_H = 1$
   - $q_N = 2$

### Kodowanie funkcji przejścia

Jeśli $\delta(q, a) = (q', b, m)$:
- $\langle \delta(q, a) \rangle = \# \langle q \rangle \# \langle a \rangle \# \langle q' \rangle \# \langle b \rangle \# \langle m \rangle$

Kodowanie całości maszyny Turinga:
\[ \langle M \rangle = \langle \Gamma \rangle \# \langle Q \rangle \# \langle \delta \rangle \# \#

### Uniwersalna maszyna Turinga jako model komputera z programem w pamięci

UMT symuluje działanie innej maszyny Turinga na podstawie jej opisu. Na wejściu ma napis $\langle M, x \rangle$, gdzie:
- $M$ jest opisem maszyny Turinga,
- $x$ jest wejściem dla tej maszyny.

### Konsekwencje teoretyczne

1. **Maszyn Turinga jest tyle co linia naturalna**:
   - Każda maszyna Turinga może być zakodowana jako ciąg znaków, który jest liczbą naturalną.
2. **Języków jest tyle co podzbiorów liter naturalnych**:
   - Każdy język można przedstawić jako zbiór słów, a każde słowo jako liczba naturalną.
   - Zatem liczba języków jest równa liczbie podzbiorów zbioru liczb naturalnych, co jest większa niż liczba naturalna.

### Podsumowanie

Znalezienie uniwersalnej maszyny Turinga dowodzi, że istnieją języki nierozstrzygalne, które są naturalne i nie da się rozstrzygnąć przez żadną maszynę Turinga. Tego faktu nie było jasno widoczne w początkach teorii obliczeń, ale teraz jest to oczywiste konsekwencja modelu obliczeń opisanego przez UMT.

## Uniwersalna maszyna Turinga i kodowanie języków

### Uniwersalna maszyna Turinga (UMT)

Uniwersalna maszyna Turinga (UMT) jest konstrukcją kluczową w teorii obliczeń. Definiujemy ją jako:

- **M = (Σ, Γ, Q, δ, qS, qY, qN, □)**

  - **Σ** – alfabet wejścia, ustawiliśmy go jako Σ = {0, 1, #}.
  - **Γ** – alfabet roboty.
  - **Q** – zestaw stanów, uznaliśmy Q = {0, 1, 2, ..., |Q|-1}, gdzie qS = 0, qY = 1, qN = 2.
  - **δ** – funkcja przejścia.

Funkcja przejścia δ ma postać:

$$ \delta(q, a) = (q', b, m) $$

gdzie $m \in \{<, \rightarrow\}$. Kodowanie tej funkcji jest zdefiniowane jako:

$$ \langle \delta(q, a) \rangle = \# \langle q \rangle \# \langle a \rangle \# \langle q' \rangle \# \langle b \rangle \# \langle m \rangle $$

Kodowanie całego automatu UMT jest:

$$ \langle M \rangle = \langle \Gamma \rangle \# \langle Q \rangle \# \langle \delta \rangle \# $$

### Model komputera z programem i pamięcią

- Maszyn Turinga jest tyle co linia naturalna,
- Języków jest tyle co podzbiorów linii naturalnych,
- Języków jest więcej niż maszyn Turinga (prawie wszystkie języki są nieoczystygalne).

### Problem stopu

Problem stopu to pytanie, czy dana maszyna Turinga M akceptuje słowo x. Definiujemy język H stopu jako:

$$ H = \left\{ \langle n, x \rangle \mid M(x) \text{ akceptuje} \right\} $$

### Twierdzenie o rekursji

Twierdzenie o rekursji mówi, że istnieje maszyna Turinga M, która uruchomiona z pustym wejściem wypisuje swój własny kod. Na przykład, jeśli M jest maszyną Turinga, to M powinno wypisać kod $\langle M \rangle$ gdy uruchamiany z pustym wejściem.

### Podsumowanie

Zakładając, że język H jest rozstrzygalny, konstruujemy maszynę M, która wypisze swój kod, jeśli ona sama akceptuje wejście. To prowadzi do sprzeczności, co dowodzi, że język H nie jest rozstrzygalny.

### Problem stopu

Problem stopu to pytanie, czy dana maszyna Turinga $M$ akceptuje słowo $x$. Definiujemy język $H$ stopu jako:

$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

### Twierdzenie o rekursji

Twierdzenie o rekursji mówi, że istnieje maszyna Turinga $M$, która uruchomiona z pustym wejściem wypisuje swój własny kod źródłowy. Na przykład, jeśli $M$ jest maszyną Turinga, to powinno ono wypisać kod $\langle M \rangle$ gdy uruchamiany z pustym wejściem.

#### Intuicja i Generalizacja

Intuicją za tym twierdzeniem jest możliwość tworzenia programów, które mogą wypisać swój własny kod źródłowy. Każda maszyna Turinga może być zmodyfikowana tak, aby wypisywać swoją treść na swoim wejściu. To znaczy, że można stworzyć maszynę Turinga, która wypisze swój opis (kodowanie) na swoim wejściu.

#### Dowód Niezrozstrzygalności Problemu Stopu

Zakładamy nie uprost, że język $H$ jest rozstrzygalny, czyli istnieje maszyna Turinga, która może rozstrzygnąć, czy dowolna para $\langle M, x \rangle$ należy do języka $H$.

Konstruujemy nową maszynę $M$:

M(x):
if ⟨M, x⟩ ∈ H:
    reject
else:
    accept

Jeśli maszyna $M$ akceptuje słowo $x$, to oznacza, że $\langle M, x \rangle \in H$. Ale z drugiej strony, jeśli maszyna $M$ odmawia słowa $x$, to oznacza, że $\langle M, x \rangle \notin H$. Oba przypadki prowadzą do sprzeczności, co dowodzi, że język $H$ nie jest rozstrzygalny.

## Problem stopu

### Definicja języka
Język $H$ opisany jest wzorem:
$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \}. $$

To oznacza, że dla pary $\langle M, x \rangle$, where $M$ is a Turing machine and $x$ is an input string, $\langle M, x \rangle$ belongs to the language $H$ if and only if $M$ accepts $x$. 

### Twierdzenie o rekurwacji
Twierdzenie o rekurwacji stwierdza, że istnieje maszyna Turinga $M$, która uruchomiona z pustym wejściem wypisuje swój własny kod $\langle M \rangle$.

### Dowód nierozstrzygalności problemu stopu
#### Zakładanie nie uprost
Zakładamy, że język $H$ jest rozstrzygalny (czyli $H \in R$).

#### Konstrukcja maszyny $M$
Konstruujemy nową maszynę $M$:

$$ M(x): $$
if $\langle M, x \rangle \in H:$
    reject
else:
    accept

#### Sporność
- Jeśli $M$ akceptuje $\langle M, x \rangle$, to $\langle M, x \rangle \notin H$.
- Jeśli $M$ odmawia $\langle M, x \rangle$, to $\langle M, x \rangle \in H$.

Te dwa przypadki prowadzą do sprzeczności, co dowodzi, że język $H$ nie może być rozstrzygalny.

### Wyjaśnienie
- Problem stopu polega na decydujecie, czy dla danej maszyny Turinga i wejścia, ta maszyna zakończy działanie. 
- Twierdzenie o rekurwacji pozwala nam stworzyć maszynę, która wypisuje swój własny kod, a następnie korzystając z tego, konstruujemy maszynę $M$, która wykorzystuje założenie, że język $H$ jest rozstrzygalny, aby prowadzić do sprzeczności.
- Sformalizowane twierdzenie o rekurwacji mówi, że każdą maszynę Turinga można zmodyfikować tak, aby wypisała utarty opis (klodowanie) i umieściła go na swoim wejściu.

### Podsumowanie
- Zakładamy, że język $H$ jest rozstrzygalny.
- Konstruujemy maszynę $M$, która akceptuje lub odmawia słowa $\langle M, x \rangle$ w zależności od tego, czy $\langle M, x \rangle$ należy do języka $H$.
- Sporność wynika z tego, że jeśli $M$ akceptuje $\langle M, x \rangle$, to $\langle M, x \rangle \notin H$, a jeśli odmawia, to $\langle M, x \rangle \in H$. Oba przypadki prowadzą do sprzeczności, co dowodzi, że język $H$ nie jest rozstrzygalny.

## Metoda diagonalizacji

### Problem Stopu

Definiujemy język $H$ jako:
$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

Zaktadamy, że $H \in \mathbb{R}$. Konstruujemy nową maszynę Turinga $M$:

$$ M(x): $$
$$ \begin{cases}
\text{if } \langle x, x \rangle \in H: & \text{reject} \\
\text{else: accept}
\end{cases} $$

Czy $M$ akceptuje słowo $\langle M \rangle$?

- Jeśli tak, to znamy, że $\langle M, M \rangle \in H$, czyli $M$ odnosi się do swojego kodu.
- Jeśli nie, to znamy, że $\langle M, M \rangle \notin H$, czyli $M$ akceptuje swojego kodu.

Sporność! Jeśli $M(x)$ akceptuje, to $\langle M, x \rangle \notin H$; jeśli nie akceptuje, to $\langle M, x \rangle \in H$.

### Diagonalizacja

Definiujemy język:
$$ L = \left\{ \langle M \rangle \mid M \text{ nie akceptuje } \langle M \rangle \right\} $$

Ten język jest nierozstrzygalny. Przykładowa macierz maszyn Turinga:

|   | ε | 0 | 1 | 00 | 01 | 10 | 11 | 000 |
|---|---|---|---|----|----|----|----|-----|
| M1 | ε | A | R | A  | A  | A  | A  | A   |
| M2 | 0 | R | R | A  | R  | A  | A  | R   |
| M3 | 1 | R | R | A  | R  | R  | R  | A   |
| M4 | 00| A | R | A  | A  | R  | R  | R   |

Pierwsza przekątna macierzy tworzy opisy maszyn, które nie akceptują swojego kodu.

### Problem Stopu i Kolejne Rozpatrywania

Definiujemy język:
$$ H = \left\{ \langle M_{1,\times} \rangle \right\} $$
Ten język jest nierozstrzygalny i nie należy do RE (rozstrzygalnych języków).

Problem stopu jest przykładem nierozstrzygalnego języka.

## Problem stopu

Problem stopu jest przykładem języka nierozstrzygalnego, który nie należy do klasy rozstrzygalnych języków (RE). Ten język opisuje sytuację, gdy maszyna Turinga $M$ nie akceptuje swojego własnego kodu $\langle M \rangle$. Zdefiniowany jest jako:

$$ H = \left\{ \langle M_{1,\times} \rangle \right\} $$

Ten język jest nierozstrzygalny i nie należy do RE.

### Metoda diagonalizacji

Metoda diagonalizacji jest techniką używaną do dowodu, że język jest nierozstrzygalny. W tej metodzie tworzymy macierz opisów maszyn Turinga, gdzie wiersze odpowiadają maszynom, a kolumny są kodami wejść. Przykładowa macierz maszyn Turinga wygląda następująco:

|   | ε | 0 | 1 | 00 | 01 | 10 | 11 | 000 |
|---|---|---|---|----|----|----|----|-----|
| M1 | ε | A | R | A  | A  | A  | A  | A   |
| M2 | 0 | R | R | A  | R  | A  | A  | R   |
| M3 | 1 | R | R | A  | R  | R  | R  | A   |
| M4 | 00| A | R | A  | A  | R  | R  | R   |

Przekątna macierzy tworzy opisy maszyn, które nie akceptują swojego kodu. Na przykład, M1 nie akceptuje epsilon, M2 nie akceptuje 0, itd.

Definiujemy język $L$ jako:

$$ L = \{ \langle M \rangle \mid M \text{ nie akceptuje } \langle M \rangle \} $$

A jego dopełnienie $\overline{L}$ jako:

$$ \overline{L} = \{ \langle M \rangle \mid M \text{ akceptuje } \langle M \rangle \} $$

Problem stopu jest językiem nierozstrzygalnym, ponieważ istnieje maszyna Turinga, która nie może rozstrzygnąć, czy dana maszyna Turinga zatrzyma się na swoim własnym kodzie.

### Dowód problemu stopu

Dowód problemu stopu polega na konstrukcji nowej maszyny Turinga $M$, która wypisuje swój własny kod $\langle M \rangle$, jeśli ona sama akceptuje wejście $\langle M, x \rangle$. Jeśli maszyna odmawia, to nie powinien wypisać swojego kodu. W ten sposób prowadzi do sprzeczności, co dowodzi, że język $H$ nie jest rozstrzygalny.

$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

Jeśli maszyna $M$ akceptuje $\langle M, x \rangle$, to jej kod $\langle M \rangle$ należy do języka $H$. Jeśli odmawia, to jej kod nie należy do języka $H$. Sprzeczność wynika z tego, że język $H$ nie może być rozstrzygalny, bo jego rozstrzyganie prowadzi do sprzeczności.

### Klasy języków

Znalezienie języka nierozstrzygalnego w RE pokazuje, że klasy RE i KRE są różne. RE to klasa języków rozstrzygalnych, a KRE to dopełnienia języłów z RE.
