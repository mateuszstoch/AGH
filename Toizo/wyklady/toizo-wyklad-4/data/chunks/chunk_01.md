## Własność języka

Własność językowa to pewna cecha, którą może lub nie może posiadać język. Na przykład, jeśli mówimy o języku $L$, możemy zapytać, czy istnieje słowo $x$ takie, że maszyna Turinga $M$ osiąga stan $q$ na wejściu $x$. Ta cecha jest opisana przez język $L_1$:

$$
L_1 = \{ \langle M, q \rangle \mid \text{istnieje napis } x \text{ taki, że } M(x) \text{ osiąga stan } q \}
$$

### Przykłady języków nierozstrzygalnych

1. **Język $L_1$** - Usuwanie martwego kodu:
   - Zapytanie, czy istnieje napis $x$ takie, że maszyna Turinga $M$ osiąga stan $q$ na wejściu $x$.
   
2. **Język $L_2$** - Czy program zawsze kończy działanie:
   - Zapytanie, czy język akceptowany przez maszynę Turinga $M$ jest równy alfabetowi $\Sigma^*$ (czyli czy $M$ akceptuje wszystkie możliwe wypowiedzi).
   
3. **Język $L_3$** - Automatyczna weryfikacja poprawności:
   - Zapytanie, czy języki akceptowane przez dwa różne maszyny Turinga są równe.

### Intuicyjna interpretacja

- Język $L_1$ sprawdza, czy istnieje słowo, które prowadzi do danego stanu. Jest to problem trudny do rozwiązywania automatycznie.
- Język $L_2$ sprawdza, czy maszyna Turinga akceptuje wszystkie możliwe wypowiedzi. Jest to problem podobny do problemu stopu i jest nierozstrzygalny.
- Język $L_3$ sprawdza, czy dwa różne maszyny Turinga akceptują te same języki. Jest to również problem nierozstrzygalny.

## Twierdzenie Rice'a

Twierdzenie Rice'a stwierdza, że dowolna nietrywialna własność języka akceptowanego przez maszynę Turinga jest nierozstrzygalna. Tzn., jeśli własność językowa $L \subseteq RE$, a jednocześnie $L \neq \emptyset$ i $L \neq RE$, to język $B_L = \{ \langle M \rangle \mid L(M) \in L \}$ jest nierozstrzygalny.

### Przykład dowodu

Dowód polega na redukcji problemu stopu (nierzozstrzygalnego) do problemu określającego język o danym własności. Na przykład:

1. **Definicja maszyny Turinga N**:
   - Maszyna N akceptuje opis maszyny M, jeśli M ma własność L.

2. **Redukcja H do BL**:
   - Definiujemy funkcję redukcji f: $f(\langle M \rangle) = \langle N \rangle$.
   - Maszyna N działa tak, że dla wejścia y:
     - Jeśli M(x) akceptuje, sprawdź, czy M(y) akceptuje.
       - Jeśli tak, akceptuj.
       - Jeśli nie, odrzuć.

3. **Poprawność redukcji**:
   - Jeśli M(x) akceptuje, a M(y) akceptuje, to N(y) akceptuje.
   - Jeśli M(x) akceptuje, ale M(y) odrzuca, to N(y) odrzuca.
   - Jeśli M(x) nie akceptuje, to N(y) odrzuca.

4. **Twierdzenie**:
   - Ponieważ problem stopu (H) jest nierozstrzygalny i redukuje się do problemu określającego język o danym własności, ten problem musi być również nierozstrzygalny.