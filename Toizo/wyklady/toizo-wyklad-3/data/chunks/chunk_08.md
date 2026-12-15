## Problem stopu

### Definicja języka
Język $H$ opisany jest wzorem:
$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \}. $$

To oznacza, że dla pary $\langle M, x \rangle$, where $M$ is a Turing machine and $x$ is an input string, $\langle M, x \rangle$ belongs to the language $H$ if and only if $M$ accepts $x$. 

### Twierdzenie o rekurwacji
Twierdzenie o rekurwacji stwierdza, że istnieje maszyna Turinga $M$, która uruchomiona z pustym wejściem wypisuje swój własny kod $\langle M \rangle$.

### Dowód nierozstrzygalności problemu stopu
#### Zakładanie nie uprost
Zakładamy, że język $H$ jest rozstrzygalny (czyli $H \in R$).

#### Konstrukcja maszyny $M$
Konstruujemy nową maszynę $M$:

$$ M(x): $$
if $\langle M, x \rangle \in H:$
    reject
else:
    accept

#### Sporność
- Jeśli $M$ akceptuje $\langle M, x \rangle$, to $\langle M, x \rangle \notin H$.
- Jeśli $M$ odmawia $\langle M, x \rangle$, to $\langle M, x \rangle \in H$.

Te dwa przypadki prowadzą do sprzeczności, co dowodzi, że język $H$ nie może być rozstrzygalny.

### Wyjaśnienie
- Problem stopu polega na decydujecie, czy dla danej maszyny Turinga i wejścia, ta maszyna zakończy działanie. 
- Twierdzenie o rekurwacji pozwala nam stworzyć maszynę, która wypisuje swój własny kod, a następnie korzystając z tego, konstruujemy maszynę $M$, która wykorzystuje założenie, że język $H$ jest rozstrzygalny, aby prowadzić do sprzeczności.
- Sformalizowane twierdzenie o rekurwacji mówi, że każdą maszynę Turinga można zmodyfikować tak, aby wypisała utarty opis (klodowanie) i umieściła go na swoim wejściu.

### Podsumowanie
- Zakładamy, że język $H$ jest rozstrzygalny.
- Konstruujemy maszynę $M$, która akceptuje lub odmawia słowa $\langle M, x \rangle$ w zależności od tego, czy $\langle M, x \rangle$ należy do języka $H$.
- Sporność wynika z tego, że jeśli $M$ akceptuje $\langle M, x \rangle$, to $\langle M, x \rangle \notin H$, a jeśli odmawia, to $\langle M, x \rangle \in H$. Oba przypadki prowadzą do sprzeczności, co dowodzi, że język $H$ nie jest rozstrzygalny.