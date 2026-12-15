## Formalna Definicja Maszyny Turinga

Maszyna Turinga jest abstrakcyjnym modelowaniem obliczeń zdefiniowanym jako osiemkowa krotka:

$$ M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_N, \square) $$

gdzie:
- $\Sigma$ – alfabet wejściowy (blank nie należy do $\Sigma$)
- $\Gamma$ – alfabet roboczy (blank należy do $\Gamma$, $\Sigma \subset \Gamma$)
- $Q$ – skończony zbiór stanów
- $\delta: (\Gamma \times Q) \rightarrow (\Gamma \times Q \times \{L, R\})$ – funkcja przejść
- $q_s \in Q$ – stan początkowy
- $q_y \in Q$ – stan akceptacji
- $q_N \in Q$ – stan odrzucenia
- $\square$ – symbol pusty

Konfiguracja maszyny Turinga to napis postaci $\alpha q \beta$, gdzie $\alpha, \beta \in \Gamma^*$ oraz długość beta jest większa lub równa 1.

## Konfiguracja Maszyny Turinga

Konfiguracja maszyny Turinga jest zdefiniowana jako dowolny napis postaci:

$$ \alpha q \beta $$

gdzie:
- $\alpha, \beta \in \Gamma^*$
- $|\beta| \geq 1$
- $q \in Q$

Ta konfiguracja reprezentuje stan obliczenia, w którym na taśmie przed głowicą znajduje się napis $\alpha$, głowica patrzy na pierwszy symbol beta, a jednocześnie jesteśmy w stanie $q$. Czyli konfiguracja daje nam snapshot wykonania maszyny Turinga.

## Problem Decyzyjny i Maszyna Turinga

Problem decyzyjny dla języka L definiuje się jako:

Problem: $\Pi_L$

Dane: $x \in \Sigma^*$

Pytanie: Czy $x \in L$?

Każdy język L definiuje problem decyzyjny, a każdy sensowny problem decyzyjny definiuje język. To pozwala nam formalnie opisać problemy, które możemy rozwiązać za pomocą maszyn Turinga.

## Przykład: Problem Factoring-Dec

Problem factoring-dec jest przykładem problemu decyzyjnego. Zadaniem jest sprawdzenie, czy dana liczba $n$ ma dzielnik pierwszy mniejszy lub równy $k$. Formalna definicja tego problemu to:

Problem: Factoring-Dec
Dane: $n \in \mathbb{N}$, $k \in \mathbb{N}$
Zadanie: Czy istnieje dzielnik pierwszy $p$, takie że $1 < p \leq k$ i $p | n$?

## Maszyna Turinga w Praktyce

Maszyna Turinga ma pewne kluczowe cechy:
- Ma kartkę papieru (taśmę) nieskończoną w jednym kierunku.
- Mieści się na kartce oznaczenia stanów i symbole.
- W każdym momencie wie, jakie są jej obecne oznaczenia (stany i symbole).

Konfiguracja maszyny Turinga to snapshot jej działania, czyli stan maszyny oraz symboli na taśmie.

## Podsumowanie

- Maszyna Turinga umożliwia formalne opisanie procesów obliczeń.
- Problemy decyzyjne są kluczowe w teorii komputerów.
- Maszyna Turinga jest abstrakcyjnym modelowaniem obliczeń, które pozwala nam formalnie opisać i analizować problemy.