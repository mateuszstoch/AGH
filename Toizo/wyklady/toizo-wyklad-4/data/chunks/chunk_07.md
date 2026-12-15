## Twierdzenie Rice'a

### Definicja Ułamka Języka
- **Ułamek języka** ($\mathcal{L}$), gdzie $\mathcal{L} \subseteq RE$ (zbiór języków rekurencyjnie enumerable).
- Jeśli $\mathcal{L} \neq \emptyset$ i $\mathcal{L} \neq RE$, to język z RE nie ma ułamka $\mathcal{L}$.

### Twierdzenie
- Jeśli język ma ułamki $\mathcal{L}$:
  - $\mathcal{L} \neq \emptyset$
  - $\mathcal{L} \neq RE$

- Zatem:
  $$ B_{\mathcal{L}} = \{ \langle M \rangle \mid L(M) \in \mathcal{L} \} \notin R $$

### Dowód

1. **Zakładamy**, że język ma ułamki $\mathcal{L}$:
   - $\mathcal{L} \neq \emptyset$
   - $\mathcal{L} \neq RE$

2. **Nie każdy język z RE ma ułamki $\mathcal{L}$**, w szczególności język pusty nie ma ułamków $\mathcal{L}$.

3. **Pamiętamy**, że problem stopu ($H$) jest nierozstrzygalny:
   $$ H = \{ \langle n, x \rangle \mid M(x) \text{ akceptuje} \} \notin R $$

4. **Pokazujemy**, że $H$ jest many-one reducible do $B_{\mathcal{L}}$:
   - Tworzymy redukcję z $H$ do $B_{\mathcal{L}}$:
     $$ f(\langle M, x \rangle) = \langle N \rangle $$
   - gdzie:
     $$ N(y): $$
     - if $M(x)$ akceptuje:
       - if $M_L(y)$ akceptuje
         - accept
       - reject

5. **Jeśli** $M(x)$ akceptuje, to:
   - $\langle M, x \rangle \in H$
   - L(N) = L(M_L) = L'
   - $\langle N \rangle \in B_{\mathcal{L}}$

6. **Jeśli** $M(x)$ nie akceptuje, to:
   - L(N) = ∅
   - $\langle N \rangle \notin B_{\mathcal{L}}$

### Podsumowanie Poprawności Redukcji
- Redukcja jest obliczalna.
- Na podstawie paradygmu $\langle M, x \rangle$ można zbudować maszynę Turinga $N$, która zachowuje się w taki sposób, że:
  - Jeśli $M(x)$ akceptuje, to $N$ również akceptuje.
  - Jeśli $M(x)$ odrzuca, to $N$ również odrzuca.

- Dlatego redukcja jest poprawna i twierdzenie Rice'a zostaje udowodnione.

## Przykład Drugiego Przypadku

- Jeśli język pusty ma własność $\mathcal{L}$:
  - Stworzymy nową własność polegającą na nieposiadaniu własności $\mathcal{L}$.
  - Definiujemy $\mathcal{L}' = RE \setminus \mathcal{L}$.

- Wówczas:
  - Język z RE nie ma ułamków $\mathcal{L}'$.
  - Pokazujemy, że problem stopu jest many-one reducible do problemu określającego język o własności $\mathcal{L}'$.