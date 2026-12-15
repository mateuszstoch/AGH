## Problem stopu

Problem stopu jest przykładem języka nierozstrzygalnego, który nie należy do klasy rozstrzygalnych języków (RE). Ten język opisuje sytuację, gdy maszyna Turinga $M$ nie akceptuje swojego własnego kodu $\langle M \rangle$. Zdefiniowany jest jako:

$$ H = \left\{ \langle M_{1,\times} \rangle \right\} $$

Ten język jest nierozstrzygalny i nie należy do RE.

### Metoda diagonalizacji

Metoda diagonalizacji jest techniką używaną do dowodu, że język jest nierozstrzygalny. W tej metodzie tworzymy macierz opisów maszyn Turinga, gdzie wiersze odpowiadają maszynom, a kolumny są kodami wejść. Przykładowa macierz maszyn Turinga wygląda następująco:

|   | ε | 0 | 1 | 00 | 01 | 10 | 11 | 000 |
|---|---|---|---|----|----|----|----|-----|
| M1 | ε | A | R | A  | A  | A  | A  | A   |
| M2 | 0 | R | R | A  | R  | A  | A  | R   |
| M3 | 1 | R | R | A  | R  | R  | R  | A   |
| M4 | 00| A | R | A  | A  | R  | R  | R   |

Przekątna macierzy tworzy opisy maszyn, które nie akceptują swojego kodu. Na przykład, M1 nie akceptuje epsilon, M2 nie akceptuje 0, itd.

Definiujemy język $L$ jako:

$$ L = \{ \langle M \rangle \mid M \text{ nie akceptuje } \langle M \rangle \} $$

A jego dopełnienie $\overline{L}$ jako:

$$ \overline{L} = \{ \langle M \rangle \mid M \text{ akceptuje } \langle M \rangle \} $$

Problem stopu jest językiem nierozstrzygalnym, ponieważ istnieje maszyna Turinga, która nie może rozstrzygnąć, czy dana maszyna Turinga zatrzyma się na swoim własnym kodzie.

### Dowód problemu stopu

Dowód problemu stopu polega na konstrukcji nowej maszyny Turinga $M$, która wypisuje swój własny kod $\langle M \rangle$, jeśli ona sama akceptuje wejście $\langle M, x \rangle$. Jeśli maszyna odmawia, to nie powinien wypisać swojego kodu. W ten sposób prowadzi do sprzeczności, co dowodzi, że język $H$ nie jest rozstrzygalny.

$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

Jeśli maszyna $M$ akceptuje $\langle M, x \rangle$, to jej kod $\langle M \rangle$ należy do języka $H$. Jeśli odmawia, to jej kod nie należy do języka $H$. Sprzeczność wynika z tego, że język $H$ nie może być rozstrzygalny, bo jego rozstrzyganie prowadzi do sprzeczności.

### Klasy języków

Znalezienie języka nierozstrzygalnego w RE pokazuje, że klasy RE i KRE są różne. RE to klasa języków rozstrzygalnych, a KRE to dopełnienia języłów z RE.