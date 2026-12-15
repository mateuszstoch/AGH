To wygląda na rozmowę o twierdzeniu Rice'a i jego dowodzie. Zgodnie z tym co zostało omówione, można podsumować następujące punkty:

### Twierdzenie Rice'a

- **L - własność języka**, $L \subseteq RE$
- Jeśli $L \neq \emptyset$ i $L \neq RE$ to
  $$ B_L = \{ \langle M \rangle \mid L(M) \in L \} \notin R $$

### Dowód

1. **Zakładamy**: Istnieje własność językowa $L$, która spełnia warunki:
   - $L \neq \emptyset$
   - $L \neq RE$

2. **Definicja maszyny Turinga N**:
   - Maszyna N akceptuje opis maszyny M, jeśli M ma własność L.
   
3. **Redukcja H do BL**:
   - Definiujemy funkcję redukcji f: $f(\langle M \rangle) = \langle N \rangle$.
   - Maszyna N działa tak, że dla wejścia y:
     - Jeśli M(x) akceptuje, sprawdź, czy M(y) akceptuje.
       - Jeśli tak, akceptuj.
       - Jeśli nie, odrzuć.

4. **Poprawność redukcji**:
   - Jeśli M(x) akceptuje, a M(y) akceptuje, to N(y) akceptuje.
   - Jeśli M(x) akceptuje, ale M(y) odrzuca, to N(y) odrzuca.
   - Jeśli M(x) nie akceptuje, to N(y) odrzuca.

5. **Twierdzenie**:
   - Ponieważ H (problem stopu) jest nierozstrzygalny i redukuje się do BL, BL musi być również nierozstrzygalne.

### Pytania i Odpowiedzi

1. **Pytanie**: Czy język A jest trudniejszy od B jeśli A ≤m B?
   - **Odpowiedź**: Tak, język A jest trudniejszy od B jeśli A redukuje się do B i nieprawda, że B redukuje się do A. To znaczy, że A wymaga bardziej skomplikowanych obliczeń niż B.

2. **Pytanie**: Kiedy będzie kolokwium?
   - **Odpowiedź**: Kolokwium zostanie zorganizowane dopiero po tym, jak wszystkie grupy przeprowadzą wszystkie ćwiczenia. Najwcześniej to może nastąpić w grudniu.

3. **Pytanie**: Jakie są kolejne czwiczenia?
   - **Odpowiedź**: Grupa pierwsza ma już trzecie ćwiczenie za sobą, a druga będzie miało je w niedalekiej przyszłości. Trzecia grupa dostanie czwarte ćwiczenie, a ostatnia będzie miała je najwcześniej w grudniu.

### Podsumowanie

- Twierdzenie Rice'a pokazuje, że wielu problemów dotyczące własności języków Turinga są nierozstrzygalne.
- Dowód polega na redukcji problemu stopu (nierzozstrzygalnego) do problemu określającego język o danym własności.
- Kolokwium zostanie zorganizowane po przeprowadzeniu wszystkich ćwiczeń