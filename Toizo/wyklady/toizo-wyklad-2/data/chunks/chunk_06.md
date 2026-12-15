## Twierdzenie o Akceptowaniu Języka przez Maszyny Turinga

### Podsumowanie

Twierdzenie stwierdza, że język $L$ jest akceptowany przez k-taśmową maszynę Turinga wtedy i tylko wtedy, gdy jest akceptowany przez 1-taśmową maszynę Turinga. Dowód tego twierdzenia polega na symulacji k-taśmowej maszyny Turinga na 1-taśmowej.

### Schemat Dowodu

1. **Reprezentacja Konfiguracji:**
   - Definiujemy alfabet dla 1-taśmowej maszyny Turinga jako $\Gamma' = \Sigma \cup \{\#, \square\} \cup \{s' \mid s \in \Gamma\}$, gdzie $\Gamma$ to standardowy alfabet maszyny Turinga.
   - Reprezentujemy konfigurację k-taśmowej maszyny Turinga na jednym taśmie 1-taśmowej maszyny Turinga poprzez użycie symboli hash (\#) do oddzielenia różnych sekcji taśmy (każda sekcja odpowiada jednej z k taśm).

2. **Symulacja Kroków Maszyny:**
   - Symulujemy każdy krok k-taśmowej maszyny Turinga na 1-taśmowej maszynie Turinga, zachowując pozycje głowic i stan maszyny.
   - Używamy specjalnych symboli (np. $q'$) do reprezentowania stanów i pozycji głowic.

### Przykład

Dla słowa `x y x x` w trzech taśmach:
- Taśma 1: `x y x x`
- Taśma 2: `x y y y x`
- Taśma 3: `x x y`

Reprezentacja na 1-taśmowej maszynie Turinga:
##x y x x #x y y y x #x x y

### Dowód

1. **Jeśli L jest akceptowany przez 1-taśmową maszynę Turinga:**
   - Każde kroki k-taśmowej maszyny można symulować na 1-taśmowej maszynie Turinga, zachowując poprawność obliczeń.

2. **Jeśli L jest akceptowany przez k-taśmową maszynę Turinga:**
   - Możemy zasymulować działania k-taśmowej maszyny na 1-taśmowej maszynie Turinga, używając symboli hash (\#) do reprezentacji taśm i pozycji głowic.

### Zakończenie

Teza Turinga-Churcha stwierdza, że pojęcie maszyny Turinga jest równoważne intuicyjnemu pojęciu algorytmu. Rozszerzenia maszyny Turinga, takie jak wielotaśmowe maszyny, nie zmieniają podstawowego pojęcia obliczalności.