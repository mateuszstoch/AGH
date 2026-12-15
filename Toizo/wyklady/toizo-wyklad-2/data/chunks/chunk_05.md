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