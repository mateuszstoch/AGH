## Definicja relacji między konfiguracjami maszyny Turinga

### Relacja $\mathbf{1}_M$

Definiujemy relację $\mathbf{1}_M$ między konfiguracjami maszyny Turinga $M = (\Sigma, \Gamma, Q, \delta, q_s, q_y, q_N, \square)$ w następujący sposób:

Jeśli funkcja przejścia $\delta(l, q) = (c, q', \leftarrow)$, to:
$$ \alpha q l \beta \mathbf{1}_M \alpha q' a c \beta $$

To oznacza, że jeśli maszyna znajduje się w stanie $q$ i widzi symbol $l$, a następnie wykonuje krok w lewo, zapisując symbol $c$ i przechodząc do stanu $q'$, to konfiguracja $\alpha q l \beta$ jest w relacji $\mathbf{1}_M$ z konfiguracją $\alpha q' a c \beta$.

### Relacja $\overline{t_M}$

Analogicznie definiujemy relację $\overline{t_M}$:

Jeśli $\delta(l, q) = (c, q', \rightarrow)$, to:
$$ \alpha q l \beta \overline{t_M} \alpha c q' \beta $$

To oznacza, że jeśli maszyna znajduje się w stanie $q$ i widzi symbol $l$, a następnie wykonuje krok w prawo, zapisując symbol $c$ i przechodząc do stanu $q'$, to konfiguracja $\alpha q l \beta$ jest w relacji $\overline{t_M}$ z konfiguracją $\alpha c q' \beta$.

### Ciche Ignorowanie Błędu

W przypadku braku możliwości wykonania kroku (np. próbka ruchu w lewo z pustego miejsca), definicja relacji jest następująca:

- Jeśli $\delta(l, q) = (c, q', \leftarrow)$ i nie ma symbolu po lewej stronie, to konfiguracja $\alpha q l \beta$ jest w relacji $\mathbf{1}_M$ z konfiguracją $\alpha q' \beta$.
- Analogicznie dla kroku w prawo.

To oznacza, że jeśli maszyna próbuje przesunąć głowicę w lewo z pustego miejsca, to ta operacja jest ignorowana, a maszyna pozostaje na tym samym miejscu, ale przechodzi do innego stanu.

### Przykład Konfiguracji

Konfiguracja maszyny Turinga może być przedstawiona jako:
$$ \alpha q \beta $$
gdzie:
- $\alpha$ - ciąg symboli przed głowicą
- $q$ - bieżący stan maszyny
- $\beta$ - ciąg symboli za głowicą (nieskończony ciąg $\square$)

Przykładowa konfiguracja:
1 0 1 1 ∞ 0 1 1

Gdzie:
- $\alpha = 1 0 1 1$
- $q$ - stan maszyny
- $\beta = ∞ 0 1 1$

### Wyjaśnienie Kroków Maszyny Turinga

Każdy krok maszyny Turinga opisuje się przez trójkę: symbol na którym stoi głowica, bieżący stan i ruch (w lewo lub w prawo). Na przykład:
- $(B, Q, \leftarrow)$ oznacza, że maszyna znajduje się w stanie $Q$ i widzi symbol $B$, a następnie przesuwa się w lewo.
- $(C, Q', \rightarrow)$ oznacza, że maszyna znajduje się w stanie $Q'$ i widzi symbol $C$, a następnie przesuwa się w prawo.

Relacje $\mathbf{1}_M$ i $\overline{t_M}$ formalnie opisują te kroki.