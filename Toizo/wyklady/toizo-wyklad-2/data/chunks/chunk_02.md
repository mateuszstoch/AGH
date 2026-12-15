## Definicja maszyny Turinga i relacji między konfiguracjami

### Maszyna Turinga (MT)
Maszyna Turinga jest formalnym modelem obliczeń opisanym jako:
$$ M = (\Sigma, \Gamma, Q, \delta, q_S, q_Y, q_N, \square) $$
gdzie:
- $\Sigma$ - alfabet wejściowy ($\square \notin \Sigma$)
- $\Gamma$ - alfabet roboczy ($\square \in \Gamma$), $\Sigma \subseteq \Gamma$
- $Q$ - skończony zbiór stanów ($q_S, q_Y, q_N \in Q$)
- $\delta: (\Gamma \times Q) \rightarrow (\Gamma \times Q \times \{\leftarrow, \rightarrow\})$ - funkcja przejścia
- $q_S$ - stan statyczny
- $q_Y$ - stan akceptujący
- $q_N$ - stan odrzucający
- $\square$ - symbol pusty

### Konfiguracja maszyny Turinga
Konfiguracja maszyny Turinga to napis postaci:
$$ \alpha q \beta \quad \text{gdzie} \quad \alpha, \beta \in \Gamma^* $$
- $|\beta| \geq 1$
- $q \in Q$

Uwaga: Jeśli za $\beta$ jest niekończenie wiele symboli $\square$, to konfiguracja ma postać:
$$ \alpha q \downarrow \square $$

### Relacja między konfiguracjami
Definiujemy relację $t_M$ między konfiguracjami $M$ w następujący sposób:

Jeśli $\delta(v, q) = (c, q', \leftarrow)$ to
$$ \alpha q \beta \stackrel{t_M}{\longrightarrow} \alpha q' \alpha c \beta $$

Jeśli $\delta(v, q) = (c, q', \rightarrow)$ to
$$ \alpha q \beta \stackrel{t_M}{\longrightarrow} \alpha c q' \beta \square $$

Jeśli $\delta(v, q) = (c, q', \leftarrow)$ to
$$ \varepsilon q \beta \stackrel{t_M}{\longrightarrow} \varepsilon q' c \beta \square $$

### Akceptowanie słowa przez maszynę Turinga
Maszyna Turinga $M$ akceptuje słowo $x \in \Sigma^*$ jeśli:
$$ q_S x \stackrel{t_M^*}{\longrightarrow} q_Y \beta \quad \text{lub} \quad q_S x \stackrel{t_M^*}{\longrightarrow} q_N \beta $$
gdzie $q_Y$ jest stanem akceptującym, a $q_N$ - odrzucającym.

### Definicja relacji $t_M^*$
Definiujemy relację $t_M^*$ między konfiguracjami jako ciąg kroków:
$$ \alpha_0 q_0 \beta_0, \alpha_1 q_1 \beta_1, \ldots, \alpha_t q_t \beta_t $$
także:
- $\alpha_0 q_0 \beta_0 = \alpha q \beta$
- $\alpha_t q_t \beta_t = x q' y$
- dla $i \in \{1, \ldots, t\}$: $\alpha_{i-1} q_{i-1} \beta_i \stackrel{t_M}{\longrightarrow} \alpha_i q_i \beta_i$

### Ignorowanie błędu
Ignorowanie błędu oznacza, że maszyna może przeskoczyć pewne sytuacje bez wpływu na dalsze obliczenia. Ciche ignorowanie "utrudnienia dotyczącego haku możliwego kroku" to sposób, w jaki ta funkcjonalność jest zaimplementowana w definicji relacji $t_M$.

## Zakończenie

Dzięki tej definicji możemy dokładnie opisać, jak maszyna Turinga wykonuje obliczenia i akceptuje słowa.