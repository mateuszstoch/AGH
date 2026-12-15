## Definicja obliczalnej funkcji i redukcji języków

Definiujemy obliczalną funkcję jako funkcję $f: \Sigma^* \rightarrow \Sigma^*$, która dla każdego napisu $x \in \Sigma^*$ może być przetworzona przez maszynę Turinga $M$, która kończy obliczenia w konfiguracji $q_y f(x)$.

### Definicja redukcji języków

Mówimy, że język $A$ redukuje się do języka $B$ (oznaczamy to jako $A \leq_m B$), jeśli istnieje obliczalna funkcja $f$, taka że:
$$ \forall x \in \Sigma^* [x \in A \Longleftrightarrow f(x) \in B] $$

### Interpretacja redukcji

Redukcja języka $A$ do języka $B$ oznacza, że każdy napis z języka $A$ można przekształcić na odpowiedni napis z języka $B$ za pomocą funkcji $f$. Jeśli napis nie należy do języka $A$, to jego obraz pod działaniem funkcji $f$ również nie należy do języka $B$, i odwrotnie. Redukcja menu one jest tolerancjalna – może mapować różne napisy z języka $A$ na ten sam napis z języka $B$, a także może mapować różne napisy z języka $B$ na ten sam napis z języka $A$.

### Przykład redukcji

Pokażemy redukcję języka $A$ (ogół maszyn Turinga uruchomionych z pustym wejściem akceptujących) do języka $B$ (ogół wszystkich maszyn Turinga). Definiujemy funkcję $f$ taką, że dla każdego opisu maszyny Turinga $M$:
- Jeśli $M$ akceptuje puste wejście, to $f(M) = M$.
- Jeśli $M$ odrzuca lub nie akceptuje puste wejście, to $f(M)$ to opis innej maszyny Turinga.

W ten sposób każda maszyna Turinga, która akceptuje puste wejście, zostaje przekształcona w opis tej samej maszyny, a maszyny, które odrzucają lub nie akceptują puste wejście, są mapowane na inne maszyny. Redukcja ta pokazuje, że język $A$ jest trudniejszy niż język $B$, ponieważ istnieje obliczalna funkcja, która mapuje napisy z języka $A$ na odpowiednie napisy z języka $B$.

### Podsumowanie

Redukcja języków jest narzędziem używanym do porównywania trudności rozwiązywania problemów. Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne, a redukcje pozwalamy na transfer informacji między różnymi językami, aby ocenić ich relację wzajemną.