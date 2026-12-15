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