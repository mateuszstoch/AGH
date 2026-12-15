### Problem stopu

$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

"Tw. o rekurwacji"

Istnieje maszyna Turinga $M$, która uruchomiona z pustym wejściem wypisuje $\langle M \rangle$

"Dowód"
Wypisz poniżej dwa razy, drugi raz w cudzysłowie.

---

1. Zakładamy nie uprost, że $H \in \mathbb{R}$.
2. Konstruujemy nową maszynę $M$:
   - $M(x):$
     - if $\langle M, x \rangle \in H$:

---

1. Zakładamy nie uprost, że $H \in \mathbb{R}$.
2. Konstruujemy nową maszynę $M$:
   - $M(x):$
     - if $\langle M, x \rangle \in H$:

---

### Wyjaśnienie:

1. **Zakładamy nie uprost, że $H \in \mathbb{R}$**: 
   - To oznacza, że zakładamy, że język $H$ jest rozstrzygalny, czyli istnieje maszyna Turinga, która może rozstrzygnąć, czy dowolna para $\langle M, x \rangle$ należy do języka $H$.

2. **Konstruujemy nową maszynę $M$**:
   - Maszyna $M$ ma zadanie wypisać swój własny kod $\langle M \rangle$, jeśli ona sama akceptuje wejście $x = \langle M \rangle$. Jeśli nie akceptuje, to nie powinien wypisywać swojego kodu.

3. **Dowód**:
   - Jeśli maszyna $M$ akceptuje wejście $\langle M, x \rangle$, to musi być taka, że jej kod $\langle M \rangle$ należy do języka $H$.
   - Jeśli maszyna $M$ odmawia wejścia $\langle M, x \rangle$, to jej kod $\langle M \rangle$ nie należy do języka $H$.

4. **Sprzeczność**:
   - Jeśli maszyna $M$ akceptuje swojego kodu $\langle M \rangle$, to jej kod powinien należeć do języka $H$, co jest prawdą.
   - Jeśli maszyna $M$ odmawia swojego kodu $\langle M \rangle$, to jej kod powinien nie należeć do języka $H$, co jest prawdą.

5. **Konkluzja**:
   - Sprzeczność wynika z tego, że język $H$ nie może być rozstrzygalny, bo jego rozstrzyganie prowadzi do sprzeczności.

---

### Podsumowanie:

- Zakładamy, że język $H$ jest rozstrzygalny.
- Konstruujemy maszynę Turinga $M$, która wypisuje swój własny kod, jeśli ona sama akceptuje wejście.
- To prowadzi do sprzeczności, co dowodzi, że język $H$ nie jest rozstrzygalny.