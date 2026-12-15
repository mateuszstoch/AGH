### Problem stopu

Problem stopu to pytanie, czy dana maszyna Turinga $M$ akceptuje słowo $x$. Definiujemy język $H$ stopu jako:

$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

### Twierdzenie o rekursji

Twierdzenie o rekursji mówi, że istnieje maszyna Turinga $M$, która uruchomiona z pustym wejściem wypisuje swój własny kod źródłowy. Na przykład, jeśli $M$ jest maszyną Turinga, to powinno ono wypisać kod $\langle M \rangle$ gdy uruchamiany z pustym wejściem.

#### Intuicja i Generalizacja

Intuicją za tym twierdzeniem jest możliwość tworzenia programów, które mogą wypisać swój własny kod źródłowy. Każda maszyna Turinga może być zmodyfikowana tak, aby wypisywać swoją treść na swoim wejściu. To znaczy, że można stworzyć maszynę Turinga, która wypisze swój opis (kodowanie) na swoim wejściu.

#### Dowód Niezrozstrzygalności Problemu Stopu

Zakładamy nie uprost, że język $H$ jest rozstrzygalny, czyli istnieje maszyna Turinga, która może rozstrzygnąć, czy dowolna para $\langle M, x \rangle$ należy do języka $H$.

Konstruujemy nową maszynę $M$:

M(x):
if ⟨M, x⟩ ∈ H:
    reject
else:
    accept

Jeśli maszyna $M$ akceptuje słowo $x$, to oznacza, że $\langle M, x \rangle \in H$. Ale z drugiej strony, jeśli maszyna $M$ odmawia słowa $x$, to oznacza, że $\langle M, x \rangle \notin H$. Oba przypadki prowadzą do sprzeczności, co dowodzi, że język $H$ nie jest rozstrzygalny.