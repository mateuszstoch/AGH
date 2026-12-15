Zaczynamy od kontynuowania poprzedniego toku dyskusji:

### Definicja Maszyny Turinga

Definicja maszyny Turinga jest kluczową konstrukcją w teorii komputerów. Zdefiniowaliśmy ją jako osiemkową krotkę:

$$ M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_N, \square) $$

gdzie:
- $\Sigma$ – alfabet wejściowy (blank nie należy do $\Sigma$)
- $\Gamma$ – alfabet roboczy (blank należy do $\Gamma$), $\Sigma \subset \Gamma$
- $\square$ – symbol pusty
- $Q$ – skończony zbiór stanów

Konfiguracja maszyny Turinga to napis postaci $\alpha q \beta$, gdzie $\alpha, \beta \in \Gamma^*$ i długość beta jest większa lub równa 1.

### Problem Decyzyjny

Problem decyzyjny dla języka L definiuje się jako:

Problem: $\Pi_L$

Dane: $x \in \Sigma^*$

Pytanie: Czy $x \in L$?

Każdy język L definiuje problem decyzyjny, a każdy sensowny problem decyzyjny definiuje język. To pozwala nam formalnie opisać problemy, które możemy rozwiązać za pomocą maszyn Turinga.

### Maszyna Turinga w Praktyce

Maszyna Turinga ma pewne kluczowe cechy:
- Ma kartkę papieru (taśmę) nieskończoną w jednym kierunku.
- Mieści się na kartce oznaczenia stanów i symbole.
- W każdym momencie wie, jakie są jej obecne oznaczenia (stany i symbole).

Konfiguracja maszyny Turinga to snapshot jej działania, czyli stan maszyny oraz symboli na taśmie.

### Problem Factoring-Dec

Problem factoring-dec jest przykładem problemu decyzyjnego. Zadaniem jest sprawdzenie, czy dana liczba $n$ ma dzielnik pierwszy mniejszy lub równy $k$. Ten problem jest zdefiniowany jako:

Problem: Factoring-Dec
Dane: $n \in \mathbb{N}$, $k \in \mathbb{N}$
Zadanie: Czy istnieje dzielnik pierwszy $p$ tak, że $1 < p \leq k$ i $p | n$?

Tak więc, mamy formalną definicję problemu, który można rozwiązać za pomocą maszyn Turinga.

### Podsumowanie

- Maszyna Turinga umożliwia formalne opisanie procesów obliczeń.
- Problemy decyzyjne są kluczowe w teorii komputerów.
- Maszyna Turinga jest abstrakcyjnym modelowaniem obliczeń, które pozwala nam formalnie opisać i analizować problemy.

Czy masz jakieś dodatkowe pytania lub potrzebujesz bardziej szczegółowych wyjaśnień na jakąś konkretną część tematu?