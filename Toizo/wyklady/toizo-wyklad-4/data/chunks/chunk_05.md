## Przechodniość redukcji języków

### Definicja i Dowód

Przechodniość redukcji języków jest kluczowym pojęciem w teorii obliczeń. Jeśli mamy języki $A$, $B$, i $C$, oraz:
- $A \leq_m B$
- $B \leq_m C$

To z tego wynika, że:
- $A \leq_m C$

**Dowód:**
1. Niech $f_{AB}$ będzie funkcją redukcji z $A$ do $B$.
2. Niech $f_{BC}$ będzie funkcją redukcji z $B$ do $C$.
3. Definiujemy funkcję $f_{AC} = f_{BC} \circ f_{AB}$ (skompozycja funkcji), która jest redukcją z $A$ do $C$.

Z definicji redukcji:
$$ x \in A \Leftrightarrow f_{AB}(x) \in B \Leftrightarrow f_{BC}(f_{AB}(x)) \in C $$

Stąd pokazaliśmy, że $A \leq_m C$. Redukcje są przechodnie, co oznacza, że zachowują relację wzajemną między językami.

### Przykład

Niech maszyna Turinga $M$ akceptuje język $A$ wtedy i tylko wtedy, gdy $M$ akceptuje wszystkie słowa. Chcemy pokazać, że jeśli $A \leq_m B$, a $B$ jest rozstrzygalny, to $A$ również jest rozstrzygalne.

1. **Definicja funkcji redukcji:**
   - Niech $f_{AB}$ będzie funkcją redukcji z $A$ do $B$.
2. **Definicja maszyny rozstrzygającej $M_A$:**
   - Maszyna $M_A(x)$ oblicza $f_{AB}(x)$ i sprawdza, czy $M_B(f_{AB}(x))$ akceptuje.
     - Jeśli tak, to $M_A(x)$ akceptuje.
     - Jeśli nie, to $M_A(x)$ odrzuca.

Z definicji:
$$ x \in A \Leftrightarrow f_{AB}(x) \in B $$

Gdy $B$ jest rozstrzygalny, maszyna $M_B$ może rozstrzygnąć, czy $f_{AB}(x)$ należy do $B$. Stąd maszyna $M_A$ jest również rozstrzygająca dla języka $A$.

### Twierdzenie

- **Twierdzenie:** Jeśli $A \leq_m B$ oraz $B \notin R$, to $A \notin R$.

**Dowód:**
1. Jeśli język $A$ jest nierozstrzygalny ($A \notin R$), to istnieje funkcja redukcji $f_{AB}$ z $A$ do $B$.
2. Gdyby język $B$ był rozstrzygalny ($B \in R$), to istniałaby maszyna rozstrzygająca $M_B$, która mogłaby rozstrzygnąć wszystkie pytania dotyczące języka $A$, co powstanie sprzeczność, ponieważ $A$ jest nierozstrzygalny.

Stąd wynika, że jeśli $A$ nie jest rozstrzygalny, to ani $B$ nie może być rozstrzygalne.

### Przykład Redukcji

Niech $L(M) = \{ w \mid M(w) \text{ akceptuje z pustym wejściem} \}$. Chcemy pokazać, że ten język jest nierozstrzygalny.

1. **Definicja maszyny Turinga $N$:**
   - Maszyna $N$ akceptuje opis maszyny $M$, jeśli $M$ akceptuje z pustym wejściem.
2. **Redukcja:**
   - Jeśli $M$ akceptuje z pustym wejściem, to $N$ akceptuje.
   - Jeśli $M$ odrzuca lub nie akceptuje z pustym wejściem, to $N$ odrzuca.

Z definicji:
$$ x \in L \Leftrightarrow N(x) $$

Stąd pokazaliśmy, że $L \leq_m B$, gdzie $B$ jest językiem, który akceptuje wszystkie słowa. Ponieważ $B$ jest rozstrzygalny, a $L$ jest nierozstrzygalny, wynika, że redukcje zachowują relację wzajemną między językami.