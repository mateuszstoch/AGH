## Definicja Maszyny Turinga

Maszyna Turinga jest abstrakcyjnym modelem obliczeń, który opisuje proces obliczeń za pomocą konfiguracji taśmy, głowicy piszącej i stanów. Formalnie definiuje się ją jako osiemkową krotkę:

$$ M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_N, \square) $$

gdzie:
- $\Sigma$ – alfabet wejściowy (blank nie należy do $\Sigma$)
- $\Gamma$ – alfabet roboczy (blank należy do $\Gamma$), $\Sigma \subset \Gamma$
- $Q$ – skończony zbiór stanów
- $\delta: Q \times \Gamma \rightarrow Q \times \Gamma \times \{L, R\}$ – funkcja przejść
- $q_s \in Q$ – stan początkowy
- $q_y \in Q$ – stan akceptacji
- $q_N \in Q$ – stan odrzucenia
- $\square$ – symbol pusty

Konfiguracja maszyny Turinga to napis postaci $\alpha q \beta$, gdzie $\alpha, \beta \in \Gamma^*$.

## Kodowanie Obiektów

Kodowanie obiektów jest kluczowe dla formalnego opisu problemów decyzyjnych. Definicje kodowania dla różnych typów obiektów są następujące:

- **Liczby naturalne**: Jeśli $x = 3$, to $\langle x \rangle = 11$.
- **Pary liczb**: Jeśli $x = 3$ i $y = 2$, to $\langle x, y \rangle = 11 \# 10$.
- **Grafy**: Graf G kodowany jako $\langle G \rangle = \text{macierz sąsiedztwa}$.

Problem decyzyjny dla języka L definiuje pytanie, czy dany napis należy do języka L.

## Maszyna Turinga w Praktyce

Maszyna Turinga ma pewne kluczowe cechy:
- Ma kartkę papieru (taśmę) nieskończoną w jednym kierunku.
- Mieści się na kartce oznaczenia stanów i symbole.
- W każdym momencie wie, jakie są jej obecne oznaczenia (stany i symbole).

Konfiguracja maszyny Turinga to snapshot jej działania, czyli stan maszyny oraz symboli na taśmie. Funkcja przejść $\delta$ określa, co maszyna robi na podstawie bieżącego stanu i znaku na taśmie: zmienia znak, przechodzi do innego stanu i przesuwa głowicę w lewo lub prawo.

## Problem Decyzyjny

Problem decyzyjny dla języka L definiuje pytanie:

**Problem**: $\Pi_L$

Dane: $x \in \Sigma^*$

Pytanie: Czy $x \in L$?

Każdy język L definiuje problem decyzyjny, a każdy sensowny problem decyzyjny definiuje język.

## Maszyna Turinga jako Model Obliczeń

Maszyna Turinga jest abstrakcyjnym modelowaniem obliczeń, który pozwala formalnie opisać i analizować problemy. Kluczowe cechy maszyny Turinga to:
- Taśma nieskończona
- Głowica pisząca-czytająca
- Stan obecny

Funkcja przejść $\delta$ opisuje, jak maszyna reaguje na bieżący symbol i stan, zmieniając symbol, przenosząc głowicę i zmieniając stan.

## Złożoność Kołmogorowa

Złożoność kołmogorowa to złożoność konkretnych napisów, gdzie trzeba bardzo precyzyjnie kodować wszystko. W praktyce komputery stosują konwencje, takie jak 64-bitowe liczby, co ogranicza złożoność do maneglowania tą konwencją. Procesy obliczeń w modelu maszyny Turinga nie mają takich ukrytych stałych, co pozwala na bardziej generalne podejście.

## Formalna Definicja Maszyny Turinga

Formalnie definiujemy maszynę Turinga jako:

$$ M = (Q, \Sigma, \Gamma, \delta, q_s, q_y, q_N) $$

gdzie:
- $Q$ – skończony zbiór stanów
- $\Sigma$ – alfabet wejściowy
- $\Gamma$ – alfabet roboczy
- $\delta: Q \times \Gamma \rightarrow Q \times \Gamma \times \{L, R\}$ – funkcja przejść
- $q_s \in Q$ – stan początkowy
- $q_y \in Q$ – stan akceptacji
- $q_N \in Q$ – stan odrzucenia

Konfiguracja maszyny Turinga to napis postaci $\alpha q \beta$, gdzie $\alpha, \beta \in \Gamma^*$.