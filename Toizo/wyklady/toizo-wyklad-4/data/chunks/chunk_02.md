## Definicje własności języków

W kontekście wykładu omówiliśmy trzy kluczowe definicje własności języków:

- **$L_1 = \{ \langle M, q \rangle \mid \text{istnieje napis } x \text{ taki, że } M(x) \text{ osiąga stan } q \}$** - zbiór opisów maszyn Turinga $M$, które osiągają stan $q$ na pewnym wejściu $x$. Oznaczono to jako "usuwanie małego kodu".
- **$L_2 = \{ \langle M \rangle \mid L(M) = \Sigma^* \}$** - zbiór opisów maszyn Turinga $M$, które akceptują wszystkie słowa. Oznaczono to jako "czy program zakończy się korektywnie".
- **$L_3 = \{ \langle N_1, N_2 \rangle \mid L(N_1) = L(N_2) \}$** - zbiór par opisów maszyn Turinga $(N_1, N_2)$, dla których obie maszyny akceptują dokładnie te same słowa. Oznaczono to jako "automatyczna cenzylkacja poprawności".

## Twierdzenie Rice'a

Twierdzenie Rice'a stwierdza, że jeśli własność językowa $L$ jest nietrywialna (tzn., $L \neq \emptyset$ i $L \neq RE$), to język $B_L = \{ \langle M \rangle \mid L(M) \in L \}$ jest nierozstrzygalny.

### Definicja nietrywialnej własności języka

Nietrywialną własnością języka nazywamy taką, która nie obejmuje całego zbioru języków regularnych ($\Sigma^*$) ani pustego zbioru języków ($\emptyset$).

### Dowód nierozstrzygalności

Dowód twierdzenia Rice'a polega na redukcji problemu stopu (H) do problemu określającego język o danym własności. Problem stopu ($H$) jest nierozstrzygalny, a zatem także problem określający język o danym własności musi być nierozstrzygalny.

## Definicja redukcji

Definiujemy redukcję języka A do języka B jako istnienie obliczalnej funkcji f, takiej że:

- $x \in A$ wtedy i tylko wtedy, gdy $f(x) \in B$.

### Przykład

W kontekście filmów karate, możemy rozważyć, że język A to "filmy karate", a język B to "filmy karate z karatekiem Danieliem LaRusso". Redukcja znaczy, że dla każdego filmu karate, jeśli w nim występuje Daniel LaRusso, to ten film należy do języka B.

## Podsumowanie

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Dowód polega na redukcji problemu stopu do problemu określającego język o danym własności.