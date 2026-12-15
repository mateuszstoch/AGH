## Konwersja Wejść

### Maszyna Symulowana
Maszyna symulowana ma wejście przedstawione na taśmie, gdzie symboly wejściowe są rozdzielone tylko przez spacje:
$$ \begin{array}{|c|}
\hline
x_1 \, x_2 \, x_3 \, \ldots \, x_n \\
\hline
\end{array} $$

### Maszyna Symulująca
Maszyna symulująca musi zapisywać ten sam wejście na swojej taśmie, ale z dodatkowymi znakami hash (`#`) oddzielającymi różne części konfiguracji. Na przykład, dla wejścia `x1 x2 ... xn` konwersja wygląda następująco:
$$
\# \, x_1 \, x_2 \, x_3 \, \ldots \, x_n \, \# \, \cdot' \, \#
$$
Gdzie `#` oznacza granice wejścia i `·'` jest symbolikiem używanym do reprezentowania stanu maszyny.

### Problem!
Podczas symulacji kroku, jeśli maszyna symulowana trafi na `#`, to musimy zarejestrować wszystkie pola od tego `#` do końca taśmy. To oznacza, że musimy przepisać wszystkie symbole po `#` na taśmie symulatora.

## Zakończenie

Konwersja wejść jest kluczowa w symulacji wielotaśmowej maszyny Turinga przez jednostronną maszynę Turinga. Dzięki temu możemy przechowywać i symulować zachowanie oryginalnej maszyny na jednej taśmie, co ułatwia porównanie i dowodzenie równoważności obu typów maszyn.