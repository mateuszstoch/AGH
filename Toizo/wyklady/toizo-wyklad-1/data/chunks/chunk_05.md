## Problem Decyzyjny

Problem decyzyjny $\Pi$ jest zdefiniowany jako para $(D_\Pi, Y_\Pi)$, gdzie:
- $D_\Pi$ to zbiór egzemplarzy problemu,
- $Y_\Pi \subseteq D_\Pi$, a elementy tego zbioru zawierają odpowiedzi "tak".

Przykłady problemów decyzyjnych:
- **Problem Factoring**:
  - Dane: $n \in \mathbb{N}$
  - Zadanie: Znaleźć rozkład $n$ na czynniki pierwsze.
  
- **Problem Factoring-Dec**:
  - Dane: $n \in \mathbb{N}$, $k \in \mathbb{N}$
  - Pytanie: Czy $n$ posiada nieparzysty czynnik $\leq k$?

### Relacje między Problemami

Jeśli potrafimy rozwiązać problem Factoring, to również potrafimy rozwiązać problem Factoring-Dec i odwrotnie.

### Definicja Alfabetu i Słów

Alfabet $\Sigma$ to dowolny, skończony, niepusty zbiór symboli. Przykłady alfabetów:
- $\Sigma = \{0, 1\}$
- $\Sigma = \{a, b, c, ..., z\}$
- $\Sigma = \{1\}$ (alfabet unarny)

Słowo nad alfabetem $\Sigma$ jest dowolnym skończonym ciągiem symboli z tego alfabetu. Przykłady słów:
- "0101"
- "000000"
- ε (słowo puste)

Język nad alfabetem $\Sigma$ to dowolny zbiór słów nad tym alfabetem. Przykłady języków:
- $L_1 = \{0, 010, 1111\}$
- $L_2 = \{0^n1^n | n \in \mathbb{N}\}$

Operator potęgi w notacji $0^n1^n$ oznacza powtórzenie ciągu $0^n$ N-krotnie po $1^n$. Operator konkatenacji jest reprezentowany przez kropkę lub spacje między wyrazami.

W ten sposób formalnie definiujemy problem decyzyjny i podstawowe pojęcia teorii języków formalnych, które są kluczowe dla analizy złożoności obliczeniowej.