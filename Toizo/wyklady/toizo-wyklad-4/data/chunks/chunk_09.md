## Twierdzenie Rice'a

Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne. Podstawowe elementy twierdzenia to:

- **L - własność języka**, gdzie $L \subseteq RE$.
- Jeśli $L \neq \emptyset$ i $L \neq RE$, to:
  $$ B_L = \{ \langle M \rangle \mid L(M) \in L \} \notin R $$

### Redukcje Języków

Redukcja języków pozwala na formalną definicję trudności języka. Przykłady redukcji:

1. **Redukcja H do BL** (problem stopu do problemu określającego język o danym własności):
   - Definiujemy funkcję redukcji f: $f(\langle M \rangle) = \langle N \rangle$.
   - Maszyna N działa tak, że dla wejścia y:
     - Jeśli M(x) akceptuje, sprawdź, czy M(y) akceptuje.
       - Jeśli tak, akceptuj.
       - Jeśli nie, odrzuć.

2. **Redukcja języków A do B**:
   - Język A jest trudniejszy od B jeśli $A \leq_m B$ i nie prawda, że $B \leq_m A$.

### Klasa coRE

Klasa coRE zawiera języki, których dopełnienia należą do RE. Definicje klasy:

- **RE**: Klasa języków rozstrzygalnych.
- **coRE**: Klasa języków, których dopełnienia są w RE.

### Twierdzenie Redukcyjne

Twierdzenie redukcyjne stwierdza, że:

- Jeśli A ≤ₘ B oraz B ∈ RE, to A ∈ RE.

### Dowód Redukcyjny

Dowód polega na redukcji problemu stopu (nierzozstrzygalnego) do problemu określającego język o danym własności. Przykład redukcji:

- Maszyna N akceptuje opis maszyny M, jeśli M ma własność L.
  - Definiujemy M_A(x):
    - y = f(x)
    - if M_B(y) akceptuje:
      - accept
    - if M_B(y) odrzuca:
      - reject

### Języki RE-zupełne i KORE-zupełne

Języki RE-zupełne to najtrudniejsze języki w klasie RE, a KORE-zupełne to najtrudniejsze języki w klasie coRE. Twierdzenia dotyczące tych języków:

- Każdy język z RE redukuje się do każdego z języków RE-zupełnych.
- Każdy język z KORE redukuje się do wszystkich języków KORE-zupełnych.

### Ułamki Języków

Definicja ułamków języków:

- **Ułamki języków**, $\mathcal{L} \subseteq RE$.
- Jeśli $\mathcal{L} \neq \emptyset$ i $\mathcal{L} \neq RE$, to:
  $$ B_{\mathcal{L}} = \{ \langle M \rangle \mid L(M) \in \mathcal{L} \} \notin R $$

Dowód:

- Jeśli język ma ułamki $\mathcal{L}$:
  - Zakładamy że $\mathcal{L} \neq \emptyset$, $\mathcal{L} \neq RE$.
  - Jeśli język z RE ma ułamki $\mathcal{L}$ w sprzeczności, to:
    $$ H = \{ \langle n, x \rangle \mid M(x) \text{ akceptuje} \} \notin R $$
  - Pokazujemy, że:
    $$ H \leq_m B_{\mathcal{L}} $$
  - Trwamy redukcji z H do $B_{\mathcal{L}}$:
    $$ f(\langle M, x \rangle) = \langle N \rangle $$
    gdzie:
    - $N(y)$:
      - Jeśli $M(x)$ akceptuje:
        - Jeśli $M_{\mathcal{L}}(y)$ akceptuje
          - Akceptuj
        - Odrzuć

### Przykłady Języków A i B

Przykłady języków A i B:

- **A**: Zbiór maszyn M takich, że epsilon należy do L(M).
  - Definiujemy A jako: $A = \{ \langle M \rangle \mid \varepsilon \in L(M) \}$
- **B**: Zbiór maszyn M takich, że L(M) jest równa sigma gwiazdka.
  - Definiujemy B jako: $B = \{ \langle M \rangle \mid L(M) = \Sigma^* \}$

### Redukcja A do B

Język A redukuje się do języka B, ponieważ A jest trudniejszy od B. To oznacza, że dla każdego x z σ*, istnieje taka liczba kroków, że M(ε) akceptuje w k krokach.

### Pytania i Odpowiedzi

1. **Pytanie**: Czy język A jest trudniejszy od B jeśli A ≤ₘ B?
   - **Odpowiedź**: Tak, język A jest trudniejszy od B jeśli A redukuje się do B i nieprawda, że B redukuje się do A.

2. **Pytanie**: Kiedy będzie kolokwium?
   - **Odpowiedź**: Kolokwium zostanie zorganizowane dopiero po przeprowadzeniu wszystkich ćwiczeń. Najwcześniej to może nastąpić w grudniu.

3. **Pytanie**: Jakie są kolejne czwiczenia?
   - **Odpowiedź**: Grupa pierwsza ma już trzecie ćwiczenie za sobą, a druga będzie miało je w niedalekiej przyszłości. Trzecia grupa dostanie czwarte ćwiczenie, a ostatnia będzie miała je najwcześniej w grudniu.