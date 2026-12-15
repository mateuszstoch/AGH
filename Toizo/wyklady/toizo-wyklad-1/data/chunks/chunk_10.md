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