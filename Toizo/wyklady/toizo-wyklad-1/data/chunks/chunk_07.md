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