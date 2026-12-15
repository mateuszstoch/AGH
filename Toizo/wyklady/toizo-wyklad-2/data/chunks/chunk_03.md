## Definicja Maszyny Turinga

Maszyna Turinga $M$ jest opisana jako:
$$ M = (\Sigma, \Gamma, Q, \delta, q_S, q_Y, q_N, \square) $$
gdzie:
- $\Sigma$ – alfabet wejściowy (symbol pusty $\square \notin \Sigma$)
- $\Gamma$ – alfabet roboczy (symbol pusty $\square \in \Gamma$), $\Sigma \subseteq \Gamma$
- $\square$ – symbol pusty
- $Q$ – skończony zbiór stanów ($q_S, q_Y, q_N \in Q$)
- $q_S$ – stan statyczny
- $q_Y$ – stan akceptujący
- $q_N$ – stan odrzucający
- $\delta: \left( \Gamma \times Q \right) \rightarrow \left( \Gamma \times Q \times \{ \leftarrow, \rightarrow \} \right)$ – funkcja przejścia

Konfiguracja maszyny Turinga to napis postaci:
$$ \alpha q \beta $$
gdzie:
- $\alpha, \beta \in \Gamma^*$
- $|\beta| \geq 1$
- $q \in Q$

(czytamy jako, że za $\beta$ jest nieskończony ciąg symboli $\square$)

## Definicja Akceptowania Języka przez Maszynę Turinga

Maszyna Turinga $M$ akceptuje język $L \subseteq \Sigma^*$, jeśli dla każdego słowa $x \in L$:
$$ q_S \stackrel{M}{\rightarrow}^* q_Y \beta \quad (\text{kiedy } \alpha \in \Gamma^*, \beta \in \Gamma^+). $$

Jest to zdefiniowane jako:
- Każde słowo z języka musi być zaakceptowane.
- Słowa spoza języka mogą być odrzucone wprost lub przez działanie w nieskończoność.

Definicje notacji:
- $RE = \{L \subseteq \Sigma^* \mid \exists \text{TM } M [L(M) = L]\}$
- $R = \{L \subseteq \Sigma^* \mid \exists \text{TM } M [M \text{ rozstrzyga o języku } L]\}$

Klasa RE zawiera języki, które są rekurncyjnie przeliczalne (akceptowane przez maszynę Turinga).
Klasa R zawiera języki, które są rekurncyjne (rozstrzygane przez maszynę Turinga).

## Definicja Rozstrzygania Języka przez Maszynę Turinga

Maszyna Turinga $M$ rozstrzyga o języku $L \subseteq \Sigma^*$, jeśli:
1. Akceptuje każde słowo z języka.
2. Odrzuca każde słowo spoza języka.

Zdefiniowana jest jako:
$$ M \text{ rozstrzyga o języku } L \subseteq \Sigma^* $$

Notacja:
- $M -$ maszyna Turinga
- $L(M) -$ język akceptowany przez maszynę $M$

Definicje notacji:
- $RE = \{L \subseteq \Sigma^* \mid (\exists M) [L(M) = L]\}$
- $R = \{L \subseteq \Sigma^* \mid (\exists M) [M \text{ rozstrzyga o języku } L]\}$

## Podsumowanie

Definicje akceptowania i rozstrzygania języków przez maszyny Turinga są kluczowe w teorii obliczeń. Klasa RE zawiera języki rekurncyjnie przeliczalne, a klasa R – rekurncyjne języki.