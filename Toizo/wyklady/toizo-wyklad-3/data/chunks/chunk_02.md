### Maszyna Turinga z dwukartą (enumerator)

**Definicja**: Maszyna Turinga z dwukartą (enumerator) to typ maszyny Turinga, który:
- Ma dwie taśmy: taśma roboczą i taśmę drukarki.
- Nie ma stanu akceptującego/koncowego.
- Ma dodatkowy stan $q_E$, nazywany stanem wyliczenia.
- Na drugiej taśmie można wytyczone zapisywać symbole z alfabetu $\Sigma$.
- Gdy enumerator uchodzi do stanu wyliczenia:
  - Zatrzymuje drugą taśmę (pierwsze stwo z $\Sigma^*$) zostaje "wyliczone".
  - Druga taśma jest marta, a głowica wraca na początek.

**Język wyliczany przez enumeratora**:
- Definiujemy język wyliczany przez enumeratora E jako $L(E) = \{ w \mid E(w) \text{ akceptuje} \}$.

**Klasa języków RE (rozstrzygalnych)**:
- Język L należy do klasy RE (rozstrzygalnych) wtedy i tylko wtedy, gdy istnieje wyliczający go enumerator E, taki że $L(E) = L$.

### Dowód

1. **Mamy enumeratora E. Chcemy pokazać, że $L(E) \in RE$:**
   - Definiujemy maszynę Turinga M taką, że:
     ```plaintext
     M(x):
     for y ∈ E():
         if x = y: accept
         reject
     ```

2. **Mamy $L \in RE$ i nukamy enumeratora E:**
   - Tworzymy pętlę for k od 1 do ∞:
     ```plaintext
     for k = 1 to ∞:
         for x ∈ Σ^≤k:
             if M(x): enumerate x
     ```

3. **Dowodzenie w obie strony:**
   - Jeśli $L(E) \in RE$, to istnieje enumerator E taki, że $L(E) = L$.
   - Jeśli istnieje enumerator E, to język L należy do klasy RE.

4. **Zakładamy, że mamy enumerator E. Chcemy pokazać, że $L(E) \in RE$:**
   - Definiujemy maszynę Turinga M taką, że:
     ```plaintext
     M(x):
     for y ∈ E():
         if x = y: accept
         reject
     ```
   - Ta maszyna akceptuje słowo x, jeśli x jest wyliczone przez E.

5. **Mamy L ∈ RE i nukamy enumeratora E:**
   - Tworzymy pętlę for k od 1 do ∞, przeglądając wszystkie słowa do długości k:
     ```plaintext
     for k = 1 to ∞:
         for x ∈ Σ^≤k:
             if M(x): enumerate x
     ```

### Przykład

- Maszyna Turinga M symuluje działanie enumeratora E.
- Symulacja zaczyna się od najkrótszych słów (długość 1), a następnie przechodzi do dłuższych.
- Jeśli M(x) akceptuje w k-krokach, to x jest "wyliczone" przez E.

### Podsumowanie

- Maszyna Turinga z dwukartą (enumerator) pozwala na wyliczenie języka nieograniczonego.
- Język L należy do klasy RE wtedy i tylko wtedy, gdy istnieje enumerator E taki, że $L(E) = L$.
- Dowód polega na konstrukcji maszyny Turinga M, która symuluje działanie enumeratora E.