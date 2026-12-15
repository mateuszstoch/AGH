# Notatki z wykładu

## Podsumowanie

The lecture covered the properties of languages, focusing on the definitional aspects and the concept of language reduction. It introduced the property of a language and discussed Rice's theorem, which states that any non-trivial property of the languages accepted by Turing machines is undecidable. The definition of computable functions and language reductions was provided, along with an explanation of how one language can be reduced to another. The transitivity of language reductions was also explored. A specific example, likely related to the second case, was given to illustrate these concepts. Overall, the lecture aimed to establish foundational knowledge about the decidability and relationships between different languages in theoretical computer science.

## Spis treści

- Własność języka
- Twierdzenie Rice'a
- Definicje własności języków
- Definicja redukcji
- Podsumowanie
- Definicja obliczalnej funkcji i redukcji języków
- Redukcja języków
- Przechodniość redukcji języków
- Przykład Drugiego Przypadku
- Własność języków

---

## Własność języka

Własność językowa to pewna cecha, którą może lub nie może posiadać język. Na przykład, jeśli mówimy o języku $L$, możemy zapytać, czy istnieje słowo $x$ takie, że maszyna Turinga $M$ osiąga stan $q$ na wejściu $x$. Ta cecha jest opisana przez język $L_1$:

$$
L_1 = \{ \langle M, q \rangle \mid \text{istnieje napis } x \text{ taki, że } M(x) \text{ osiąga stan } q \}
$$

### Przykłady języków nierozstrzygalnych

1. **Język $L_1$** - Usuwanie martwego kodu:
   - Zapytanie, czy istnieje napis $x$ takie, że maszyna Turinga $M$ osiąga stan $q$ na wejściu $x$.
   
2. **Język $L_2$** - Czy program zawsze kończy działanie:
   - Zapytanie, czy język akceptowany przez maszynę Turinga $M$ jest równy alfabetowi $\Sigma^*$ (czyli czy $M$ akceptuje wszystkie możliwe wypowiedzi).
   
3. **Język $L_3$** - Automatyczna weryfikacja poprawności:
   - Zapytanie, czy języki akceptowane przez dwa różne maszyny Turinga są równe.

### Intuicyjna interpretacja

- Język $L_1$ sprawdza, czy istnieje słowo, które prowadzi do danego stanu. Jest to problem trudny do rozwiązywania automatycznie.
- Język $L_2$ sprawdza, czy maszyna Turinga akceptuje wszystkie możliwe wypowiedzi. Jest to problem podobny do problemu stopu i jest nierozstrzygalny.
- Język $L_3$ sprawdza, czy dwa różne maszyny Turinga akceptują te same języki. Jest to również problem nierozstrzygalny.

## Twierdzenie Rice'a

Twierdzenie Rice'a stwierdza, że dowolna nietrywialna własność języka akceptowanego przez maszynę Turinga jest nierozstrzygalna. Tzn., jeśli własność językowa $L \subseteq RE$, a jednocześnie $L \neq \emptyset$ i $L \neq RE$, to język $B_L = \{ \langle M \rangle \mid L(M) \in L \}$ jest nierozstrzygalny.

### Przykład dowodu

Dowód polega na redukcji problemu stopu (nierzozstrzygalnego) do problemu określającego język o danym własności. Na przykład:

1. **Definicja maszyny Turinga N**:
   - Maszyna N akceptuje opis maszyny M, jeśli M ma własność L.

2. **Redukcja H do BL**:
   - Definiujemy funkcję redukcji f: $f(\langle M \rangle) = \langle N \rangle$.
   - Maszyna N działa tak, że dla wejścia y:
     - Jeśli M(x) akceptuje, sprawdź, czy M(y) akceptuje.
       - Jeśli tak, akceptuj.
       - Jeśli nie, odrzuć.

3. **Poprawność redukcji**:
   - Jeśli M(x) akceptuje, a M(y) akceptuje, to N(y) akceptuje.
   - Jeśli M(x) akceptuje, ale M(y) odrzuca, to N(y) odrzuca.
   - Jeśli M(x) nie akceptuje, to N(y) odrzuca.

4. **Twierdzenie**:
   - Ponieważ problem stopu (H) jest nierozstrzygalny i redukuje się do problemu określającego język o danym własności, ten problem musi być również nierozstrzygalny.

## Definicje własności języków

W kontekście wykładu omówiliśmy trzy kluczowe definicje własności języków:

- **$L_1 = \{ \langle M, q \rangle \mid \text{istnieje napis } x \text{ taki, że } M(x) \text{ osiąga stan } q \}$** - zbiór opisów maszyn Turinga $M$, które osiągają stan $q$ na pewnym wejściu $x$. Oznaczono to jako "usuwanie małego kodu".
- **$L_2 = \{ \langle M \rangle \mid L(M) = \Sigma^* \}$** - zbiór opisów maszyn Turinga $M$, które akceptują wszystkie słowa. Oznaczono to jako "czy program zakończy się korektywnie".
- **$L_3 = \{ \langle N_1, N_2 \rangle \mid L(N_1) = L(N_2) \}$** - zbiór par opisów maszyn Turinga $(N_1, N_2)$, dla których obie maszyny akceptują dokładnie te same słowa. Oznaczono to jako "automatyczna cenzylkacja poprawności".

## Twierdzenie Rice'a

Twierdzenie Rice'a stwierdza, że jeśli własność językowa $L$ jest nietrywialna (tzn., $L \neq \emptyset$ i $L \neq RE$), to język $B_L = \{ \langle M \rangle \mid L(M) \in L \}$ jest nierozstrzygalny.

### Definicja nietrywialnej własności języka

Nietrywialną własnością języka nazywamy taką, która nie obejmuje całego zbioru języków regularnych ($\Sigma^*$) ani pustego zbioru języków ($\emptyset$).

### Dowód nierozstrzygalności

Dowód twierdzenia Rice'a polega na redukcji problemu stopu (H) do problemu określającego język o danym własności. Problem stopu ($H$) jest nierozstrzygalny, a zatem także problem określający język o danym własności musi być nierozstrzygalny.

## Definicja redukcji

Definiujemy redukcję języka A do języka B jako istnienie obliczalnej funkcji f, takiej że:

- $x \in A$ wtedy i tylko wtedy, gdy $f(x) \in B$.

### Przykład

W kontekście filmów karate, możemy rozważyć, że język A to "filmy karate", a język B to "filmy karate z karatekiem Danieliem LaRusso". Redukcja znaczy, że dla każdego filmu karate, jeśli w nim występuje Daniel LaRusso, to ten film należy do języka B.

## Podsumowanie

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Dowód polega na redukcji problemu stopu do problemu określającego język o danym własności.

## Definicja obliczalnej funkcji i redukcji języków

Definiujemy obliczalną funkcję jako funkcję $f: \Sigma^* \rightarrow \Sigma^*$, która dla każdego napisu $x \in \Sigma^*$ może być przetworzona przez maszynę Turinga $M$, która kończy obliczenia w konfiguracji $q_y f(x)$.

### Definicja redukcji języków

Mówimy, że język $A$ redukuje się do języka $B$ (oznaczamy to jako $A \leq_m B$), jeśli istnieje obliczalna funkcja $f$, taka że:
$$ \forall x \in \Sigma^* [x \in A \Longleftrightarrow f(x) \in B] $$

### Interpretacja redukcji

Redukcja języka $A$ do języka $B$ oznacza, że każdy napis z języka $A$ można przekształcić na odpowiedni napis z języka $B$ za pomocą funkcji $f$. Jeśli napis nie należy do języka $A$, to jego obraz pod działaniem funkcji $f$ również nie należy do języka $B$, i odwrotnie. Redukcja menu one jest tolerancjalna – może mapować różne napisy z języka $A$ na ten sam napis z języka $B$, a także może mapować różne napisy z języka $B$ na ten sam napis z języka $A$.

### Przykład redukcji

Pokażemy redukcję języka $A$ (ogół maszyn Turinga uruchomionych z pustym wejściem akceptujących) do języka $B$ (ogół wszystkich maszyn Turinga). Definiujemy funkcję $f$ taką, że dla każdego opisu maszyny Turinga $M$:
- Jeśli $M$ akceptuje puste wejście, to $f(M) = M$.
- Jeśli $M$ odrzuca lub nie akceptuje puste wejście, to $f(M)$ to opis innej maszyny Turinga.

W ten sposób każda maszyna Turinga, która akceptuje puste wejście, zostaje przekształcona w opis tej samej maszyny, a maszyny, które odrzucają lub nie akceptują puste wejście, są mapowane na inne maszyny. Redukcja ta pokazuje, że język $A$ jest trudniejszy niż język $B$, ponieważ istnieje obliczalna funkcja, która mapuje napisy z języka $A$ na odpowiednie napisy z języka $B$.

### Podsumowanie

Redukcja języków jest narzędziem używanym do porównywania trudności rozwiązywania problemów. Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne, a redukcje pozwalamy na transfer informacji między różnymi językami, aby ocenić ich relację wzajemną.

## Redukcja języków

Redukcja języków jest narzędziem służącym do porównywania trudności rozwiązywania problemów przez maszyny Turinga. W kontekście twierdzenia Rice'a, redukcja pokazuje relację wzajemną między językami, umożliwiając ocenę ich nierozstrzygalności.

### Definicja redukcji

Redukcja języków $A$ do języka $B$, oznaczana jako $A \leq_m B$, polega na znalezieniu obliczalnej funkcji $f$ takiej, że:
- Jeśli $x \in A$, to $f(x) \in B$
- Jeśli $x \notin A$, to $f(x) \notin B$

### Przykład redukcji

Niech:
- $A = \{ \langle M \rangle \mid M \text{ uruchomiona z pustym wejściem akceptuje} \}$
- $B = \{ \langle N \rangle \mid L(N) = \Sigma^* \}$

Pokażemy, że $A \leq_m B$. Definiujemy funkcję $f: A \to B$:
$$ f(\langle M \rangle) = \langle N \rangle $$
gdzie:
- Maszyna $N(x)$ działa według następującego algorytmu:
  - Zmaszuje taśmę wejściową.
  - Wykonuje obliczenia tak jak maszyna $M$.
  - Jeśli $M$ akceptuje, to $N$ akceptuje. Jeśli $M$ odrzuca, to $N$ odrzuca.

#### Dowód poprawności redukcji

1. **Jeśli $\langle M \rangle \in A$:**
   - Maszyna $M$ akceptuje puste wejście.
   - Nasza nowa maszyna $N$ po zmaszowaniu wejścia wykonuje te same operacje co $M$.
   - Ponieważ $M$ akceptuje, $N$ również akceptuje.
   - Stąd $L(f(\langle M \rangle)) = L(N) = \Sigma^*$, czyli $\langle N \rangle \in B$.

2. **Jeśli $\langle M \rangle \notin A$:**
   - Maszyna $M$ nie akceptuje pustego wejścia.
   - Nasza nowa maszyna $N$ po zmaszowaniu wejścia wykonuje te same operacje co $M$.
   - Ponieważ $M$ odrzuca, $N$ również odrzuca.
   - Stąd $L(f(\langle M \rangle)) = L(N) = \emptyset$, czyli $\langle N \rangle \notin B$.

### Przykładowy dowód redukcji

Zdefiniowaliśmy funkcję redukcji:
$$ f: A \to B $$
gdzie:
- $f(\langle M \rangle) = \langle N \rangle$
  - Maszyna $N(x)$ działa według następującego algorytmu:
    - Zmaszuje taśmę wejściową.
    - Wykonuje obliczenia tak jak maszyna $M$.
    - Jeśli $M$ akceptuje, to $N$ akceptuje. Jeśli $M$ odrzuca, to $N$ odrzuca.

Dla każdego słowa $x$:
- Jeśli $M$ akceptuje epsilon, to $N$ akceptuje wszystkie słowa ($\Sigma^*$).
- Jeśli $M$ nie akceptuje epsilon, to $N$ odrzuca wszystkie słowa ($\emptyset$).

Stąd pokazaliśmy, że $A \leq_m B$. Redukcja jest poprawna, ponieważ zachodzi relacja wzajemna między językami $A$ i $B$.

### Przechodniość redukcji

Redukcje języków są przechodnie. Jeśli mamy języki $A$, $B$, i $C$, oraz:
$$ A \leq_m B $$
$$ B \leq_m C $$

To z tego wynika, że:
$$ A \leq_m C $$

Dowód:
- Niech $f_{AB}$ będzie funkcją redukcji z $A$ do $B$.
- Niech $f_{BC}$ będzie funkcją redukcji z $B$ do $C$.
- Definiujemy funkcję $f_{AC} = f_{BC} \circ f_{AB}$ (skompozycja funkcji), która jest redukcją z $A$ do $C$.

W ten sposób pokazaliśmy, że redukcje języków są przechodnie.

## Przechodniość redukcji języków

### Definicja i Dowód

Przechodniość redukcji języków jest kluczowym pojęciem w teorii obliczeń. Jeśli mamy języki $A$, $B$, i $C$, oraz:
- $A \leq_m B$
- $B \leq_m C$

To z tego wynika, że:
- $A \leq_m C$

**Dowód:**
1. Niech $f_{AB}$ będzie funkcją redukcji z $A$ do $B$.
2. Niech $f_{BC}$ będzie funkcją redukcji z $B$ do $C$.
3. Definiujemy funkcję $f_{AC} = f_{BC} \circ f_{AB}$ (skompozycja funkcji), która jest redukcją z $A$ do $C$.

Z definicji redukcji:
$$ x \in A \Leftrightarrow f_{AB}(x) \in B \Leftrightarrow f_{BC}(f_{AB}(x)) \in C $$

Stąd pokazaliśmy, że $A \leq_m C$. Redukcje są przechodnie, co oznacza, że zachowują relację wzajemną między językami.

### Przykład

Niech maszyna Turinga $M$ akceptuje język $A$ wtedy i tylko wtedy, gdy $M$ akceptuje wszystkie słowa. Chcemy pokazać, że jeśli $A \leq_m B$, a $B$ jest rozstrzygalny, to $A$ również jest rozstrzygalne.

1. **Definicja funkcji redukcji:**
   - Niech $f_{AB}$ będzie funkcją redukcji z $A$ do $B$.
2. **Definicja maszyny rozstrzygającej $M_A$:**
   - Maszyna $M_A(x)$ oblicza $f_{AB}(x)$ i sprawdza, czy $M_B(f_{AB}(x))$ akceptuje.
     - Jeśli tak, to $M_A(x)$ akceptuje.
     - Jeśli nie, to $M_A(x)$ odrzuca.

Z definicji:
$$ x \in A \Leftrightarrow f_{AB}(x) \in B $$

Gdy $B$ jest rozstrzygalny, maszyna $M_B$ może rozstrzygnąć, czy $f_{AB}(x)$ należy do $B$. Stąd maszyna $M_A$ jest również rozstrzygająca dla języka $A$.

### Twierdzenie

- **Twierdzenie:** Jeśli $A \leq_m B$ oraz $B \notin R$, to $A \notin R$.

**Dowód:**
1. Jeśli język $A$ jest nierozstrzygalny ($A \notin R$), to istnieje funkcja redukcji $f_{AB}$ z $A$ do $B$.
2. Gdyby język $B$ był rozstrzygalny ($B \in R$), to istniałaby maszyna rozstrzygająca $M_B$, która mogłaby rozstrzygnąć wszystkie pytania dotyczące języka $A$, co powstanie sprzeczność, ponieważ $A$ jest nierozstrzygalny.

Stąd wynika, że jeśli $A$ nie jest rozstrzygalny, to ani $B$ nie może być rozstrzygalne.

### Przykład Redukcji

Niech $L(M) = \{ w \mid M(w) \text{ akceptuje z pustym wejściem} \}$. Chcemy pokazać, że ten język jest nierozstrzygalny.

1. **Definicja maszyny Turinga $N$:**
   - Maszyna $N$ akceptuje opis maszyny $M$, jeśli $M$ akceptuje z pustym wejściem.
2. **Redukcja:**
   - Jeśli $M$ akceptuje z pustym wejściem, to $N$ akceptuje.
   - Jeśli $M$ odrzuca lub nie akceptuje z pustym wejściem, to $N$ odrzuca.

Z definicji:
$$ x \in L \Leftrightarrow N(x) $$

Stąd pokazaliśmy, że $L \leq_m B$, gdzie $B$ jest językiem, który akceptuje wszystkie słowa. Ponieważ $B$ jest rozstrzygalny, a $L$ jest nierozstrzygalny, wynika, że redukcje zachowują relację wzajemną między językami.

## Twierdzenie Rice'a

Twierdzenie Rice'a stwierdza, że jeśli mamy własność języka $\mathcal{L}$, która zawiera się w rozstrzygalnych języków ($\mathcal{L} \subseteq \text{RE}$), a ta własność nie jest trywialna (tzn. istnieje język, który ma tę własność, i istnieje język, który ją nie ma), to język określony przez tę własność ($B_{\mathcal{L}}$) jest nierozstrzygalny.

### Definicja Własności Języka

- **Własność języka** ($\mathcal{L}$): Jest to zbiór języków, które spełniają pewną cechę.
- **RE**: Zbiór języków, których akceptujące maszyny Turinga są ograniczone tylko przez czas, ale nie mają ograniczeń na pamięć.

### Twierdzenie Rice'a

Jeśli:
- $\mathcal{L} \neq \emptyset$ (istnieje język, który ma tę własność)
- $\mathcal{L} \neq \text{RE}$ (istnieje język, który nie ma tej własności)

To:
$$ B_{\mathcal{L}} = \{ \langle M \rangle \mid L(M) \in \mathcal{L} \} \notin \text{R} $$

### Dowód

1. **Zakładamy**, że mamy własność języka $\mathcal{L}$, która spełnia powyższe warunki: $\mathcal{L} \neq \emptyset$ i $\mathcal{L} \neq \text{RE}$.

2. **Definiujemy funkcję redukcji** $f$:
   - Dla każdego paru opisu maszyny $\langle M, x \rangle$ z języka H (który akceptuje wejście $x$), tworzymy maszynę N.
   - Maszyna N działa tak, że dla wejścia y:
     - Wykonuje obliczenia na wejściu $mx$.
     - Jeśli $mx$ akceptuje, to N akceptuje.
     - Jeśli $mx$ odrzuca, to N odrzuca.

3. **Poprawność redukcji**:
   - Jeśli $mx$ akceptuje, a $my$ akceptuje, to N(y) akceptuje.
   - Jeśli $mx$ akceptuje, ale $my$ odrzuca, to N(y) odrzuca.
   - Jeśli $mx$ nie akceptuje, to N(y) odrzuca.

4. **Twierdzenie**:
   - Ponieważ język H jest nierozstrzygalny i redukuje się do $B_{\mathcal{L}}$, wynika, że $B_{\mathcal{L}}$ musi być również nierozstrzygalny.

### Przykład Redukcji

Niech $L(M) = \{ w \mid M(w) \text{ akceptuje z pustym wejściem} \}$. Chcemy pokazać, że ten język jest nierozstrzygalny.

1. **Definiujemy maszynę Turinga N**:
   - Maszyna N akceptuje opis maszyny M, jeśli M akceptuje z pustym wejściem.

2. **Redukcja**:
   - Dla każdego opisu maszyny M tworzymy maszynę N, która dla wejścia y:
     - Wykonuje obliczenia na wejściu $my$.
     - Jeśli M akceptuje z pustym wejściem, N akceptuje.
     - Jeśli M nie akceptuje z pustym wejściem, N odrzuca.

3. **Poprawność redukcji**:
   - Jeśli M akceptuje z pustym wejściem, a N(y) akceptuje, to N(y) akceptuje.
   - Jeśli M akceptuje z pustym wejściem, ale N(y) odrzuca, to N(y) odrzuca.
   - Jeśli M nie akceptuje z pustym wejściem, to N(y) odrzuca.

Stąd pokazaliśmy, że język L jest nierozstrzygalny, ponieważ redukuje się do języka B, który jest rozstrzygalny.

### Podsumowanie

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Dowód polega na redukcji problemu stopu (nierzozstrzygalnego) do problemu określającego język o danym własności.

## Twierdzenie Rice'a

### Definicja Ułamka Języka
- **Ułamek języka** ($\mathcal{L}$), gdzie $\mathcal{L} \subseteq RE$ (zbiór języków rekurencyjnie enumerable).
- Jeśli $\mathcal{L} \neq \emptyset$ i $\mathcal{L} \neq RE$, to język z RE nie ma ułamka $\mathcal{L}$.

### Twierdzenie
- Jeśli język ma ułamki $\mathcal{L}$:
  - $\mathcal{L} \neq \emptyset$
  - $\mathcal{L} \neq RE$

- Zatem:
  $$ B_{\mathcal{L}} = \{ \langle M \rangle \mid L(M) \in \mathcal{L} \} \notin R $$

### Dowód

1. **Zakładamy**, że język ma ułamki $\mathcal{L}$:
   - $\mathcal{L} \neq \emptyset$
   - $\mathcal{L} \neq RE$

2. **Nie każdy język z RE ma ułamki $\mathcal{L}$**, w szczególności język pusty nie ma ułamków $\mathcal{L}$.

3. **Pamiętamy**, że problem stopu ($H$) jest nierozstrzygalny:
   $$ H = \{ \langle n, x \rangle \mid M(x) \text{ akceptuje} \} \notin R $$

4. **Pokazujemy**, że $H$ jest many-one reducible do $B_{\mathcal{L}}$:
   - Tworzymy redukcję z $H$ do $B_{\mathcal{L}}$:
     $$ f(\langle M, x \rangle) = \langle N \rangle $$
   - gdzie:
     $$ N(y): $$
     - if $M(x)$ akceptuje:
       - if $M_L(y)$ akceptuje
         - accept
       - reject

5. **Jeśli** $M(x)$ akceptuje, to:
   - $\langle M, x \rangle \in H$
   - L(N) = L(M_L) = L'
   - $\langle N \rangle \in B_{\mathcal{L}}$

6. **Jeśli** $M(x)$ nie akceptuje, to:
   - L(N) = ∅
   - $\langle N \rangle \notin B_{\mathcal{L}}$

### Podsumowanie Poprawności Redukcji
- Redukcja jest obliczalna.
- Na podstawie paradygmu $\langle M, x \rangle$ można zbudować maszynę Turinga $N$, która zachowuje się w taki sposób, że:
  - Jeśli $M(x)$ akceptuje, to $N$ również akceptuje.
  - Jeśli $M(x)$ odrzuca, to $N$ również odrzuca.

- Dlatego redukcja jest poprawna i twierdzenie Rice'a zostaje udowodnione.

## Przykład Drugiego Przypadku

- Jeśli język pusty ma własność $\mathcal{L}$:
  - Stworzymy nową własność polegającą na nieposiadaniu własności $\mathcal{L}$.
  - Definiujemy $\mathcal{L}' = RE \setminus \mathcal{L}$.

- Wówczas:
  - Język z RE nie ma ułamków $\mathcal{L}'$.
  - Pokazujemy, że problem stopu jest many-one reducible do problemu określającego język o własności $\mathcal{L}'$.

## Własność języków

Własność języka to zbiór języków, które spełniają określone warunki. Na przykład, własność L może obejmować języki, które zawierają słowo "hello". Formalnie, jeśli L ⊆ RE (L jest podzbiorem języków regularnych), a L ≠ ∅ i L ≠ RE, to B_L = {⟨M⟩ | L(M) ∈ L} ∉ R, czyli B_L nie jest rozstrzygalny.

### Przykład: Własność L'

Rozważmy własność L', gdzie L' = RE \ L. Jeśli L ≠ ∅ i L ≠ RE, to B_{L'} = {⟨M⟩ | L(M) ∉ L} ∉ R. Zatem B_{L'} również nie jest rozstrzygalny.

#### Dowód

1. **Zakładamy**: Język z RE ma ułamki L.
2. **Redukcja H do B_{L'}**:
   - Definiujemy funkcję redukcji f: f(⟨M, x⟩) = ⟨N⟩, gdzie N(y):
     - if M(x) akceptuje:
       - if M_{L'}(y) akceptuje:
         - accept
       - reject
3. **Poprawność redukcji**:
   - Jeśli M(x) akceptuje, a M_{L'}(y) akceptuje, to N(y) akceptuje.
   - Jeśli M(x) akceptuje, ale M_{L'}(y) odrzuca, to N(y) odrzuca.
   - Jeśli M(x) nie akceptuje, to N(y) odrzuca.
4. **Twierdzenie**:
   - Ponieważ H (problem stopu) jest nierozstrzygalny i redukuje się do B_{L'}, B_{L'} musi być również nierozstrzygalne.

### Własność Języków Puste i Cały Alfabet

Rozważmy dwa specjalne przypadki:

1. **Język pusty**: Jeśli język pusty ma własność L, to BL' = {⟨M⟩ | L(M) ∉ L} ≠ ∅, ponieważ język pusty nie może mieć ułamków L.
2. **Cały alfabet**: Jeśli język zawiera wszystkie słowa, to BL' = {⟨M⟩ | L(M) ∉ L} = ∅, ponieważ język z RE nie może zawierać wszystkich słów.

### Klasa RE i coRE

- **Klasa RE**: Zbiór języków regularnych.
- **coRE**: Zbiór dopełnień języków z RE, czyli coRE = {L | L ∈ RE}.
  $$ \text{coRE} = \{ \overline{L} \mid L \in \text{RE} \} $$

### Trudniejsze Języki

Definiujemy, że język A jest trudniejszy od B jeśli A ≤ₘ B (A redukuje się do B), ale nieprawda, że B redukuje się do A. Redukcja formalnie opisuje relację "trudności" między językami.

#### Twierdzenie

- Jeśli A ≤ₘ B oraz B ∈ RE, to A ∈ RE.
  - Dowód:
    - f - funkcja redukująca A do B
    - M_B - maszyna rozstrzygająca o B
    - Definiujemy M_A(x):
      - y = f(x)
      - if M_B(y) akceptuje:
        - accept
      - if M_B(y) odrzuca:
        - reject
    - M_A rozstrzyga o A.

### Podsumowanie

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Redukcja języków pozwala na formalną definicję trudności języka. Klasa coRE zawiera języki, których dopełnienia należą do RE.

## Twierdzenie Rice'a

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Podstawowe elementy twierdzenia to:

- **L - własność języka**, gdzie $L \subseteq RE$.
- Jeśli $L \neq \emptyset$ i $L \neq RE$, to:
  $$ B_L = \{ \langle M \rangle \mid L(M) \in L \} \notin R $$

### Redukcje Języków

Redukcja języków pozwala na formalną definicję trudności języka. Przykłady redukcji:

1. **Redukcja H do BL** (problem stopu do problemu określającego język o danym własności):
   - Definiujemy funkcję redukcji f: $f(\langle M \rangle) = \langle N \rangle$.
   - Maszyna N działa tak, że dla wejścia y:
     - Jeśli M(x) akceptuje, sprawdź, czy M(y) akceptuje.
       - Jeśli tak, akceptuj.
       - Jeśli nie, odrzuć.

2. **Redukcja języków A do B**:
   - Język A jest trudniejszy od B jeśli $A \leq_m B$ i nie prawda, że $B \leq_m A$.

### Klasa coRE

Klasa coRE zawiera języki, których dopełnienia należą do RE. Definicje klasy:

- **RE**: Klasa języków rozstrzygalnych.
- **coRE**: Klasa języków, których dopełnienia są w RE.

### Twierdzenie Redukcyjne

Twierdzenie redukcyjne stwierdza, że:

- Jeśli A ≤ₘ B oraz B ∈ RE, to A ∈ RE.

### Dowód Redukcyjny

Dowód polega na redukcji problemu stopu (nierzozstrzygalnego) do problemu określającego język o danym własności. Przykład redukcji:

- Maszyna N akceptuje opis maszyny M, jeśli M ma własność L.
  - Definiujemy M_A(x):
    - y = f(x)
    - if M_B(y) akceptuje:
      - accept
    - if M_B(y) odrzuca:
      - reject

### Języki RE-zupełne i KORE-zupełne

Języki RE-zupełne to najtrudniejsze języki w klasie RE, a KORE-zupełne to najtrudniejsze języki w klasie coRE. Twierdzenia dotyczące tych języków:

- Każdy język z RE redukuje się do każdego z języków RE-zupełnych.
- Każdy język z KORE redukuje się do wszystkich języków KORE-zupełnych.

### Ułamki Języków

Definicja ułamków języków:

- **Ułamki języków**, $\mathcal{L} \subseteq RE$.
- Jeśli $\mathcal{L} \neq \emptyset$ i $\mathcal{L} \neq RE$, to:
  $$ B_{\mathcal{L}} = \{ \langle M \rangle \mid L(M) \in \mathcal{L} \} \notin R $$

Dowód:

- Jeśli język ma ułamki $\mathcal{L}$:
  - Zakładamy że $\mathcal{L} \neq \emptyset$, $\mathcal{L} \neq RE$.
  - Jeśli język z RE ma ułamki $\mathcal{L}$ w sprzeczności, to:
    $$ H = \{ \langle n, x \rangle \mid M(x) \text{ akceptuje} \} \notin R $$
  - Pokazujemy, że:
    $$ H \leq_m B_{\mathcal{L}} $$
  - Trwamy redukcji z H do $B_{\mathcal{L}}$:
    $$ f(\langle M, x \rangle) = \langle N \rangle $$
    gdzie:
    - $N(y)$:
      - Jeśli $M(x)$ akceptuje:
        - Jeśli $M_{\mathcal{L}}(y)$ akceptuje
          - Akceptuj
        - Odrzuć

### Przykłady Języków A i B

Przykłady języków A i B:

- **A**: Zbiór maszyn M takich, że epsilon należy do L(M).
  - Definiujemy A jako: $A = \{ \langle M \rangle \mid \varepsilon \in L(M) \}$
- **B**: Zbiór maszyn M takich, że L(M) jest równa sigma gwiazdka.
  - Definiujemy B jako: $B = \{ \langle M \rangle \mid L(M) = \Sigma^* \}$

### Redukcja A do B

Język A redukuje się do języka B, ponieważ A jest trudniejszy od B. To oznacza, że dla każdego x z σ*, istnieje taka liczba kroków, że M(ε) akceptuje w k krokach.

### Pytania i Odpowiedzi

1. **Pytanie**: Czy język A jest trudniejszy od B jeśli A ≤ₘ B?
   - **Odpowiedź**: Tak, język A jest trudniejszy od B jeśli A redukuje się do B i nieprawda, że B redukuje się do A.

2. **Pytanie**: Kiedy będzie kolokwium?
   - **Odpowiedź**: Kolokwium zostanie zorganizowane dopiero po przeprowadzeniu wszystkich ćwiczeń. Najwcześniej to może nastąpić w grudniu.

3. **Pytanie**: Jakie są kolejne czwiczenia?
   - **Odpowiedź**: Grupa pierwsza ma już trzecie ćwiczenie za sobą, a druga będzie miało je w niedalekiej przyszłości. Trzecia grupa dostanie czwarte ćwiczenie, a ostatnia będzie miała je najwcześniej w grudniu.
