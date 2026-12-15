## Reprezentacja konfiguracji maszyny symulowanej

### Maszyna Symulowana i Symulująca

Maszyna symulowana $M = (\Gamma, \Sigma, Q, \delta, q_s, q_y, q_n, \square)$ ma kilka taśm, które są reprezentowane jako sekcje tekstu na jednej taśmie maszyny symulującej. Ta sama konfiguracja jest opisana za pomocą symboli hash (\#), które oddzielają różne sekcje. Symboly prim ($s'$) reprezentują stan głowicy na danej taśmie.

### Schemat Dowodu

1. **Reprezentacja Konfiguracji**:
   - Konfigurację maszyny symulowanej reprezentujemy na taśmie symulującej używając symboli hash (\#) do oddzielenia sekcji.
   - Dla każdego symbolu na taśmie symulowanej istnieje jego wersja z primem (np., jeśli na symulowanej taśmie jest "x", to na symulującej będzie "x'").

2. **Wykonanie Pojedynczego Kroku**:
   - Przesuwamy głowicę od pierwszego do ostatniego hasza, zapamiętując symbola podglądanego przez symulowaną maszynę.
   - Utrzymanie głowicy od ostatniego hasza do pierwszego, wykonując takie same ruchy, jak symulowana maszyna.

3. **Problem Rozmiaru Taśmy**:
   - Podczas symulowania kroku maszyny symulowanej może się pojawić sytuacja, gdy trzeba przesunąć zawartość taśmy w prawo po trafieniu na hash. W takim przypadku, musimy rozszerzyć taśmę dodając nowe pola po hash.

### Przykład

Na przykład, jeśli maszyna symulowana ma konfigurację `xyxx #xyyyx #xxyyyx`, to na taśmie symulującej będzie wyglądało tak:

##xyx
xyx
##xyyyx
##xxyyyx
##xxyx
##xy
## 

Głowica przechodzi od pierwszego do ostatniego hasza, rejestrując stan głowic na każdej sekcji.

### Problem Miejscowości

- Jeśli podczas symulacji kroku maszyna symulowana próbuje przesunąć głowicę po hash, to musimy rozszerzyć taśmę, przesuwając zawartość w prawo.
- To jest problem, ponieważ może spowodować brak miejsca na taśmie symulującej.

### Zakończenie

Przez tą procedurę możemy symulować działania wielotaśmowej maszyny Turinga na jednej taśmie. Krok po kroku reprezentujemy stan maszyny symulowanej i wykonujemy odpowiednie operacje, co pokazuje równoważność obu typów maszyn Turinga.