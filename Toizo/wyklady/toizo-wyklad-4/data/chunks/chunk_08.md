## Własność języków

Własność języka to zbiór języków, które spełniają określone warunki. Na przykład, własność L może obejmować języki, które zawierają słowo "hello". Formalnie, jeśli L ⊆ RE (L jest podzbiorem języków regularnych), a L ≠ ∅ i L ≠ RE, to B_L = {⟨M⟩ | L(M) ∈ L} ∉ R, czyli B_L nie jest rozstrzygalny.

### Przykład: Własność L'

Rozważmy własność L', gdzie L' = RE \ L. Jeśli L ≠ ∅ i L ≠ RE, to B_{L'} = {⟨M⟩ | L(M) ∉ L} ∉ R. Zatem B_{L'} również nie jest rozstrzygalny.

#### Dowód

1. **Zakładamy**: Język z RE ma ułamki L.
2. **Redukcja H do B_{L'}**:
   - Definiujemy funkcję redukcji f: f(⟨M, x⟩) = ⟨N⟩, gdzie N(y):
     - if M(x) akceptuje:
       - if M_{L'}(y) akceptuje:
         - accept
       - reject
3. **Poprawność redukcji**:
   - Jeśli M(x) akceptuje, a M_{L'}(y) akceptuje, to N(y) akceptuje.
   - Jeśli M(x) akceptuje, ale M_{L'}(y) odrzuca, to N(y) odrzuca.
   - Jeśli M(x) nie akceptuje, to N(y) odrzuca.
4. **Twierdzenie**:
   - Ponieważ H (problem stopu) jest nierozstrzygalny i redukuje się do B_{L'}, B_{L'} musi być również nierozstrzygalne.

### Własność Języków Puste i Cały Alfabet

Rozważmy dwa specjalne przypadki:

1. **Język pusty**: Jeśli język pusty ma własność L, to BL' = {⟨M⟩ | L(M) ∉ L} ≠ ∅, ponieważ język pusty nie może mieć ułamków L.
2. **Cały alfabet**: Jeśli język zawiera wszystkie słowa, to BL' = {⟨M⟩ | L(M) ∉ L} = ∅, ponieważ język z RE nie może zawierać wszystkich słów.

### Klasa RE i coRE

- **Klasa RE**: Zbiór języków regularnych.
- **coRE**: Zbiór dopełnień języków z RE, czyli coRE = {L | L ∈ RE}.
  $$ \text{coRE} = \{ \overline{L} \mid L \in \text{RE} \} $$

### Trudniejsze Języki

Definiujemy, że język A jest trudniejszy od B jeśli A ≤ₘ B (A redukuje się do B), ale nieprawda, że B redukuje się do A. Redukcja formalnie opisuje relację "trudności" między językami.

#### Twierdzenie

- Jeśli A ≤ₘ B oraz B ∈ RE, to A ∈ RE.
  - Dowód:
    - f - funkcja redukująca A do B
    - M_B - maszyna rozstrzygająca o B
    - Definiujemy M_A(x):
      - y = f(x)
      - if M_B(y) akceptuje:
        - accept
      - if M_B(y) odrzuca:
        - reject
    - M_A rozstrzyga o A.

### Podsumowanie

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Redukcja języków pozwala na formalną definicję trudności języka. Klasa coRE zawiera języki, których dopełnienia należą do RE.