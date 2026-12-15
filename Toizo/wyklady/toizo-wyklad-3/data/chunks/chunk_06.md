## Uniwersalna maszyna Turinga i kodowanie języków

### Uniwersalna maszyna Turinga (UMT)

Uniwersalna maszyna Turinga (UMT) jest konstrukcją kluczową w teorii obliczeń. Definiujemy ją jako:

- **M = (Σ, Γ, Q, δ, qS, qY, qN, □)**

  - **Σ** – alfabet wejścia, ustawiliśmy go jako Σ = {0, 1, #}.
  - **Γ** – alfabet roboty.
  - **Q** – zestaw stanów, uznaliśmy Q = {0, 1, 2, ..., |Q|-1}, gdzie qS = 0, qY = 1, qN = 2.
  - **δ** – funkcja przejścia.

Funkcja przejścia δ ma postać:

$$ \delta(q, a) = (q', b, m) $$

gdzie $m \in \{<, \rightarrow\}$. Kodowanie tej funkcji jest zdefiniowane jako:

$$ \langle \delta(q, a) \rangle = \# \langle q \rangle \# \langle a \rangle \# \langle q' \rangle \# \langle b \rangle \# \langle m \rangle $$

Kodowanie całego automatu UMT jest:

$$ \langle M \rangle = \langle \Gamma \rangle \# \langle Q \rangle \# \langle \delta \rangle \# $$

### Model komputera z programem i pamięcią

- Maszyn Turinga jest tyle co linia naturalna,
- Języków jest tyle co podzbiorów linii naturalnych,
- Języków jest więcej niż maszyn Turinga (prawie wszystkie języki są nieoczystygalne).

### Problem stopu

Problem stopu to pytanie, czy dana maszyna Turinga M akceptuje słowo x. Definiujemy język H stopu jako:

$$ H = \left\{ \langle n, x \rangle \mid M(x) \text{ akceptuje} \right\} $$

### Twierdzenie o rekursji

Twierdzenie o rekursji mówi, że istnieje maszyna Turinga M, która uruchomiona z pustym wejściem wypisuje swój własny kod. Na przykład, jeśli M jest maszyną Turinga, to M powinno wypisać kod $\langle M \rangle$ gdy uruchamiany z pustym wejściem.

### Podsumowanie

Zakładając, że język H jest rozstrzygalny, konstruujemy maszynę M, która wypisze swój kod, jeśli ona sama akceptuje wejście. To prowadzi do sprzeczności, co dowodzi, że język H nie jest rozstrzygalny.