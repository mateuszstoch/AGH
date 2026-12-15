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