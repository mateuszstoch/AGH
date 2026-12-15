# Notatki z wykładu

## Podsumowanie

The lecture covered various aspects of computability theory, focusing on different types of Turing machines and their properties. It began with the concept of a Turing machine equipped with a printer, then discussed the equivalence between the class of recursively solvable languages (R) and the intersection of recursively enumerable (RE) and co-recursively enumerable (co-RE) languages. The universality of Turing machines was also explored, along with the undecidability of the halting problem. Additionally, the lecture touched upon recursion and fixed-point theorems, as well as the method of diagonalization to prove certain properties in computational theory. Finally, it concluded with some observations and consequences related to these theoretical constructs.

## Spis treści

- Maszyna Turinga z drukarką
- Twierdzenie
- Maszyna Turinga z dwukartą (enumerator)
- Własności klasy języków rozstrzygalnych (R), rekurencyjnie wyliczalnych (RE) i ko-rekurenc
- Dowód równości R i RE ∩ coRE
- Uniwersalna maszyna Turinga
- Obserwacje
- Konsekwencje
- Model komputera z programem i pamięcią
- Problem stopu
- Twierdzenie o rekursji
- Twierdzenie o rekurwacji
- Metoda diagonalizacji
- Uwagi

---

## Maszyna Turinga z drukarką

- **Definicja**: Maszyna dwutaśmowa o nazwie handlowej "maszyna Turinga z drukarką", ale formalnie to jest _enumerator_.
- **Taśmy**:
  - Taśma robocza (taśma wejściowa)
  - Taśma drukarki (taśma wyjściowa)
- **Stan**:
  - Brak stanu akceptującego/koniecczącego
  - Dodatkowy stan $q_E$ (stan wyliczenia)
- **Działania na taśmie drukarki**:
  - Możliwość zapisywania symboli z alfabetu wejściowego $\Sigma$
  - Nie można wprowadzić blanka (symbol pustki)
- **Zakładanie wyliczenia**:
  - Gdy maszyna wchodzi w stan $q_E$, zawartość drugiej taśmy staje się pewnym słowem nad $\Sigma$.
  - Druga taśma jest mazana i głowica wraca na jej początek.

## Twierdzenie

- **Twierdzenie**: Język L należy do klasy RE wtedy i tylko wtedy, gdy istnieje wyliczający go enumerator E. Czyli język L jest równy zbiorowi słów wyliczanych przez E uruchomiony na pustym wejściu ($L(E)$).

## Maszyna Turinga z dwukartą (enumerator)

### Struktura Maszyny
- Taśma robocza
- Taśma drukarki

### Charakterystyka
- Brak stanu akceptującego/koncowego
- Stan wyliczenia: $q_E$
- Na drugiej taśmie można wytyczone zapisywać symbole z alfabetu $\Sigma$ lub nieprzerwane głowice
- Gdy enumerator uchodzi do stanu wyliczenia:
  - Zatrzymuje drugą taśmę, zapisując pierwsze słowo z $\Sigma^*$
  - Druga taśma jest marana, a głowica wraca na początek

### Definicje
- **E** - enumerator
- **$L(E)$** - zbiór stów wyliczanych przez E uruchomiony na pustym wejściu

### Twierdzenie
- $L \in RE$ utw. gdy istnieje enumerator E t.i., $L(E) = L$

### Dowód
1. **Mamy enumeratora E. Chcemy pokazać, że $L(E) \in RE$:**
   - Maszyna Turinga M(x):
     ```plaintext
     for y ∈ E():
         if x = y: accept
         reject
     ```

2. **Mamy $L \in RE$ i nukamy:**
   - Dla k = 1 do ∞:
     - Dla x ∈ Σ^≤k:
       - If M(x) akceptuje: enumerate x

### Algorytm Dovetailing
- Dla k = 1 do ∞:
  - Dla x ∈ Σ^≤k:
    - If M(x) akceptuje: enumerate x

### Notatki
- Maszyna M(x) akceptuje x jeśli x ∈ L(E).
- RE oznacza język rozpoznawalny.

## Własności klasy języków rozstrzygalnych (R), rekurencyjnie wyliczalnych (RE) i ko-rekurencyjnie wyliczalnych (coRE)

### Ułaskiwania:
- **A, B ∈ RE ⇒ A ∪ B ∈ RE**
- **A, B ∈ RE ⇒ A ∩ B ∈ RE**
- **A, B ∈ RE ⇒ AB ∈ RE**
- **A* ∈ RE**

To samo zachodzi dla R, coRE.

- **A ∈ R ⇒ A̅ ∈ R**

### Twierdzenie:
- Klasa R jest równa RE przeciętemu z ko-RE: 
  $$\frac{tu}{R} = RE \cap coRE$$

## Dowód równości R i RE ∩ coRE

- Jeśli L oraz L dopełnione należą do RE, to L jest rozstrzygalne.
- Klasa R jest dokładnie przecięciem RE i ko-RE.

## Uniwersalna maszyna Turinga

### Definicje i kodowanie

- Maszyna Turinga $M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_n, \square)$
  - $\Sigma = \{0, 1, \#\}$
  - Kodowanie:
    - $\langle \Gamma \rangle = \ln(|\Gamma|)$
    - $\langle Q \rangle = \ln(|Q|)$
    - $Q = \{0, 1, 2, \ldots, |Q|-1\}$
    - $q_s = 0$, $q_y = 1$, $q_n = 2$

- Delta funkcji przejścia:
  - $\langle \delta(q, a) \rangle = \# \langle q \rangle \# \langle a \rangle \# \langle q' \rangle \# \langle b \rangle \# \langle m \rangle$ gdzie $m \in \{<, \rightarrow\}$
  - $\langle \delta \rangle = \# \langle \delta(0, a) \rangle \# \langle \delta(1, a) \rangle \# \ldots \# \langle \delta(|Q|-1, a) \rangle$

### Własności klasy języków

- $A, B \in RE \Rightarrow A \cup B \in RE$, $A \cap B \in RE$, $AB \in RE$, $A^* \in RE$
- $A \in R \Rightarrow \overline{A} \in R$
- $\frac{tu}{R} = RE \cap coRE$
- Jeśli $L, \overline{L} \in RE$ to $L \in R$

[00:39:25]

## Uniwersalna maszyna Turinga

### Definicja uniwersalnej maszyny Turinga
- Maszyna Turinga $M = (\Sigma, \Gamma, Q, \delta, q_S, q_H, q_N, \square)$
- $\Sigma = \{0, 1, \#\}$
- Kodowanie:
  - $\langle \Gamma \rangle = \langle |\Gamma| \rangle = \ln(|\Gamma|)$
  - $\langle Q \rangle = \langle |Q| \rangle = \ln(|Q|)$
  - $Q = \{0, 1, 2, \ldots, |Q| - 1\}$; $q_S = 0$, $q_H = 1$, $q_N = 2$
  - $\delta(q, a) = (q', b, m)$, gdzie $m \in \{<, \rightarrow\}$
  - $\langle \delta(q, a) \rangle = \# \langle q \rangle \# \langle a \rangle \# \langle q' \rangle \# \langle b \rangle \# \langle m \rangle$
  - $\langle M \rangle = \langle \Gamma \rangle \# \langle Q \rangle \# \langle \delta \rangle \# \#$

### Uniwersalna maszyna Turinga jako model komputera z programem w pamięci
- Maszyna Turinga symuluje inną maszynę Turinga otrzymując jej opis na wejściu.
- $\langle M, x \rangle$ jest napisem, który reprezentuje obliczenie $M(x)$.

## Obserwacje

- Liczb naturalnych jest tyle co maszyn Turinga: Każda maszyna Turinga może być zakodowana jako liczba naturalna i odwrotnie.
- Języków jest tyle co podzbiorów liczb naturalnych: Każdy język można zakodować jako zbiór słów, co odpowiada podzbiorowi liczb naturalnych.

## Konsekwencje

- Największa większość języków jest nierozstrzygalna, ponieważ istnieją języki, które nie są rozstrzygalne przez żadną maszynę Turinga.

## Model komputera z programem i pamięcią

- **Obserwacje**:
  - Maszyn Turinga jest tyle co linia naturalna,
  - Języków jest tyle co podział linii naturalnej,
  - Języków jest więcej niż maszyn Turinga (prawie wszystkie języki są nieoczystygalne)

## Problem stopu

- **Definicja języka H**: 
  $$ H = \{ \langle n, x \rangle \mid M(x) \text{ akceptuje} \} $$
- **Twierdzenie o rekursji**:
  - Istnieje maszyna Turinga M, która uruchomiona z pustym wejściem wypisuje napis M.

## Twierdzenie o rekursji

### Intuicja
- Istnieje maszyna Turinga, która może wypisać swój własny kod źródłowy.

### Generalizacja
- Każda maszyna Turinga może być zmodyfikowana, aby wypisywać swoją własną definicję, co jest znanym jako twierdzenie o rekursji generalizowane.

## Problem stopu

### Definicja
$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

### Dowód nierozstrzygalności problemu stopu

1. **Załóżmy nie uprost**, że język $H$ należy do klasy rozstrzygalnych ($R$).
2. **Konstrukcja nowej maszyny**:
   - Maszyna $M$ na wejściu $x$:
     - Jeśli $\langle M, x \rangle \in H$, to odmawia.
     - W przeciwnym przypadku akceptuje.

3. **Sprzeczność**:
   - Jeśli $M(x)$ akceptuje, to $\langle M, x \rangle \notin H$.
   - Jeśli $M(x)$ nie akceptuje, to $\langle M, x \rangle \in H$.

4. **Wniosek**:
   - Założenie, że język stopu jest rozstrzygalny prowadzi do sprzeczności, co dowodzi, że język stopu nie może być rozstrzygalny.

## Twierdzenie o rekurwacji

- Istnieje maszyna Turinga, która uruchomiona z pustym wejściem wypisuje swój własny kod źródłowy.

### Dowód

1. **Załóżmy nie uprost**, że język $H$ należy do klasy rozstrzygalnych ($R$).
2. **Konstrukcja nowej maszyny**:
   - Maszyna $M$ na wejściu $x$:
     - Jeśli $\langle M, x \rangle \in H$, to odmawia.
     - W przeciwnym przypadku akceptuje.

3. **Sprzeczność**:
   - Jeśli $M(x)$ akceptuje, to $\langle M, x \rangle \notin H$.
   - Jeśli $M(x)$ nie akceptuje, to $\langle M, x \rangle \in H$.

4. **Wniosek**:
   - Założenie, że język stopu jest rozstrzygalny prowadzi do sprzeczności, co dowodzi, że język stopu nie może być rozstrzygalny.

## Problem stopu

### Definicja języka H
$$H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \}$$
Tu $H \notin R$

### Dowód nierozstrzygalności języka H
Zakładamy, że $H \in R$ (skąd inny, że HERE)

Konstruujemy nową maszynę Turinga $M$:
$$ M(x): $$
$$ \text{if } \langle x, x \rangle \in H: \\
\text{reject} $$
\text{else: accept}

Sporność! Jeśli $M(x)$ akceptuje, to $\langle M, x \rangle \notin H$, czyli $M(x)$ nie akc.
Jeśli $M(x)$ nie akc., to $\langle M, x \rangle \in H$, czyli $M(x)$ akc.

### Wykorzystanie twierdzenia o rekursji
Istnieje maszyna Turinga $M$, która uruchomiona z pustym wejściem wypisuje $\langle M \rangle$.

Dowód:
"wyślij poniżej dwa razy, drugi raz w cudzysłówie"

Tu o rekursji generalizuje się → każdą maszynę Turinga można zmodyfikować tak, że wypisuje utarty opis (klodowanie) i umieszcza je na swoim wejściu.

### Zakończenie dowodu
Sporność! Czyli $H \notin R$.

## Metoda diagonalizacji

### Dowód nierozstrzygalności języka H

- **Zakładamy**, że $H \in R$.
- Konstruujemy maszynę Turinga $M$:
  M(x):
    if ⟨x, x⟩ ∈ H:
        reject
    else:
        accept

- Czy $M$ akceptuje stworzony $⟨M⟩$?
  - Jeśli tak: znamy, że $⟨M, M⟩ \in H$, czyli $M$ odnosi się do siebie.
  - Jeśli nie: znamy, że $⟨M, M⟩ \notin H$, czyli $M$ akceptuje siebie.

- Sporność! (Symetria)

### Problem stopu

- Definiujemy język $H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \}$.

- Zakładamy, że $H \in R$. Sporność!
  - Konstruujemy nową maszynę $M$:
    M(x):
      if ⟨M, x⟩ ∈ H:
          reject
      else:
          accept
  - Sporność!

### Metoda diagonalizacji

- **Macierz opisów maszyn Turinga**:

|   | ε | 0 | 1 | 00 | 01 | 10 | 11 | 000 |
|---|---|---|---|----|----|----|----|-----|
| M_1 | ε | A | R | A | A | A | A | A |
| M_2 | 0 | R | R | A | R | A | A | R |
| M_3 | 1 | R | R | A | R | R | R | A |
| M_4 | 00 | A | R | A | A | R | R | R |

- **Język przekątnej**: 
  $$ L = \left\{ \langle M \rangle \mid M \text{ nie akceptuje } \langle M \rangle \right\} $$
  
- **Dopełnienie języka przekątnej**:
  $$ \overline{L} = \left\{ \langle M \rangle \mid M \text{ akceptuje } \langle M \rangle \right\} $$

### Konsekwencje

- Języki $L$ i $\overline{L}$ są nierozstrzygalne.
- Problem stopu jest nierozstrzygalny, ale należy do klasy RE.

## Uwagi

- Metoda diagonalizacji pokazuje, że istnieją języki, które są nierozstrzygalne.
- Problem stopu jest przykładem takiego języka.

## Metoda diagonalizacji

- Maszyna Turinga z kodami maszyn Turinga na wejściu.
- Język $L = \{ \langle M \rangle \mid M \text{ nie akceptuje } \langle M \rangle \}$ jest nierozstrzygalny.
- Język $\overline{L} = \{ \langle M \rangle \mid M \text{ akceptuje } \langle M \rangle \}$ jest również nierozstrzygalny.
- Klasy RE i KRE są różne.

### Przykład

| & ε | 0 | 1 | 00 | 01 | 10 | 11 | 000 | ... |
|---|---|---|---|----|----|----|----|-----|
| M_1 | ε | A | R | A | A | A | A | A | A |
| M_2 | 0 | R | R | A | R | A | A | A | R |
| M_3 | 1 | R | R | A | R | R | R | A | A |

- Maszyna M2 nie akceptuje słowa 0, więc opis M2 należy do języka L.
- Maszyna M3 akceptuje swoje własne opisy, więc nie należy do języka L.

## Problem stopu

- Maszyna Turinga z problemem stopu: $H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \}$.
- $H \notin R$.
- Dowód:
  - Załóżmy, że $H \in R$.
  - Konstruujemy maszynę $M$, która:
    - Jeśli $\langle M, x \rangle \in H$, odrzuca.
    - W przeciwnym przypadku akceptuje.
  - To prowadzi do sprzeczności, ponieważ $M$ nie może być w $H$.

### Maszyna Turinga z dwukawką (enumerator)

- Tasma robocza i tasma drukarki.
- Brak stanów akceptujących/odmawiających.
- Stan wyliczenia $q_E$.
- Druga tasma drukuje symbole z alfabetu $\Sigma$.
- Gdy enumerator uchodzi do stanu wyliczenia, zatrzymuje drugą tasmę i wraca głowica na początek.

**Definicje:**
- $L(E)$ - zbiór stów wyliczanych przez $E$ uzupełniony na pustym rejestrze.
- Język $L \in RE$ utworzony, gdy istnieje enumerator $E$ takie, że $L(E) \in RE$.

**Dowód:**
1. Dla danego enumeratora $E$:
   ```plaintext
   M(x):
   for y in E():
     if x = y: accept
   reject
   ```
2. Dla języka $L \in RE$:
   ```plaintext
   for n: L(n) = L(E)
   for k = 1 to ∞:
     for x in Σ^≤k:
       if M(x) akc. w k krokach:
         enumerate x
   ```

## Uwagi

- Maszyna Turinga z dwukawką może wykonywać powtórzenia lub nie wypisywać nic.
- Liniowa kolejność stów.
