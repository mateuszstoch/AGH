## Uniwersalna maszyna Turinga

Uniwersalna maszyna Turinga (UMT) to koncepcja bardzo ważna w teorii obliczeń. Zawiera ona ideę, że jedna maszyna Turinga może wykonywać zadania, które zwykle wymagają wielu różnych maszyn Turinga specjalizowanych dla konkretnych problemów. UMT umożliwia reprezentację innych maszyn Turinga jako kod, który może być przetwarzany przez samą UMT.

### Definicja UMT

UMT jest opisana jako:
$$ M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_n, \square) $$
gdzie:
- $\Sigma$ – alfabet wejściowy (np. $\{0, 1, \#\}$),
- $\Gamma$ – alfabet roboczy,
- $Q$ – zbiór stanów,
- $\delta: Q \times \Gamma \rightarrow Q \times \Gamma \times \{\leftarrow, \rightarrow\}$ – funkcja przejścia,
- $q_s$ – stan startowy,
- $q_y$ – stan akceptujący,
- $q_n$ – stan odrzucający,
- $\square$ – symbol blanka.

### Kodowanie UMT

Kodowanie UMT polega na zakodowaniu wszystkich jego elementów w postaci binarnej:

1. **Alfabet roboczy** ($\Gamma$):
   - $$ \langle \Gamma \rangle = \langle |\Gamma| \rangle = \ln(|\Gamma|) $$
2. **Zbiór stanów** ($Q$):
   - $$ \langle Q \rangle = \langle |Q| \rangle = \ln(|Q|) $$
3. **Funkcja przejścia** ($\delta$):
   - Zakodowane delta dla konkretnego stanu i symbolu:
     $$ \langle \delta(q, a) \rangle = \# \langle q \rangle \# \langle a \rangle \# \langle q' \rangle \# \langle b \rangle \# \langle m \rangle $$
     gdzie $m \in \{<, \rightarrow\}$.
4. **Cała funkcja przejścia** ($\delta$):
   - $$ \langle \delta \rangle = \# \langle \delta(0, a) \rangle \# \langle \delta(1, a) \rangle \# \ldots \# \langle \delta(|Q| - 1, a) \rangle $$
5. **Kodowanie UMT**:
   - $$ \langle M \rangle = \langle \Gamma \rangle \# \langle Q \rangle \# \langle \delta \rangle \# \# $$

### Konwencje

- Ostatni symbol jest blankiem (np. numer blanka to liczność alfabetu wejściowego).
- Symbole z $\Sigma$ są zakodowane przed symbolemi z $\Gamma$.

## Własności klasy języków rozstrzygalnych i nieograniczonych

- Język $L \in R$ utworzony jest, gdy istnieje enumerator wyliczający go w kolejności niemaksymalnej.
- Twierdzenie o równoważności klasy $R$ i $RE \cap coRE$:
  - $$ \frac{tu}{R} = RE \cap coRE $$
  - Jeśli $L, \overline{L} \in RE$, to $L \in R$.

## Podsumowanie

UMT pozwala na reprezentację innych maszyn Turinga jako kod, który może być przetwarzany przez samą UMT. Kodowanie UMT obejmuje opakowanie wszystkich jego elementów w postaci binarnej, a własności klasy języków rozstrzygalnych i nieograniczonych pokazują, że język należy do klasy $R$, jeśli istnieje enumerator wyliczający go w kolejności niemaksymalnej.