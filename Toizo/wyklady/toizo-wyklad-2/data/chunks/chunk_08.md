## Maszyna Turinga

Maszyna Turinga (MT) to model obliczeniowy, który składa się z:
- Alfabetu simuluowanego ($\Gamma$)
- Alfabetu wejścia ($\Sigma$)
- Stosunku stanów ($Q$)
- Funkcji przejścia ($\delta$)
- Stanu początkowego ($q_s$)
- Stanów akceptujących ($q_y$, $q_N$)
- Symbolu blanka ($\square$)

## Maszyna Symulująca

Maszyna symulująca (M') jest konstrukcją, która reprezentuje działania wielotaśmowej maszyny Turinga na jednej taśmie. Jej definicja obejmuje:
- Alfabet simuluowanego ($\Gamma'$), który zawiera dodatkowe symbole, takie jak hash (\#) i sztuczne blanki z primem.
- Stosunek stanów ($Q'$)
- Funkcja przejścia ($\delta'$)
- Stan początkowy ($q_s$)
- Stan akceptujący ($q_y$)
- Stan nieakceptujący ($q_n$)
- Symbol blanka ($\square$)

## Schemat Dowodu

### Krok 1: Reprezentacja Konfiguracji
Konfigurację wielotaśmowej maszyny Turinga reprezentujemy na jednej taśmie za pomocą symboli hash (\#). Na przykład, wejście `xyx` jest przetłumaczone na `#xyx#`.

### Krok 2: Wykonanie Pojedynczego Kroku
- Przesuwamy głowice od pierwszego do ostatniego hash, zapamiętując podglądane przez symulowaną maszynę symbole.
- Utrzymanie głowicy od ostatniego hash do pierwszego, wykonując takie same ruchy głowicy, jakie wykonuje maszyna symulowana.

### Problem!
Podczas symulacji kroku maszyna może spotkać sytuację, gdy brakuje miejsca na taśmie. Jeśli wykonując krok w prawo trafiemy na hash, musimy rozszerzyć taśmę, przesuwając zawartość w prawo.

### Krok 3: Konwersja Wejść
Przed rozpoczęciem obliczeń, maszyna symulowana ma słowo wejściowe na swojej pierwszej taśmie. Maszyna symulująca powinna zapisywać konfigurację w formacie, który zawiera symbol hash na początku i resztę wejścia po nim. Na przykład, dla wejścia `x1 x2 ... xn` konwersja jest następująca:
## x1 x2 ... xn # # ...

## Zakończenie

Każdy krok schematu dowodu jest niezbędny, aby pokazać równoważność wielotaśmowej maszyny Turinga i jednostronowej maszyny Turinga. Po przejściu przez wszystkie kroki, maszyna symulująca akceptuje lub odrzuca słowo, co odpowiada zachowaniu oryginalnej maszyny Turinga.