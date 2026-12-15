## Metoda diagonalizacji

### Problem Stopu

Definiujemy język $H$ jako:
$$ H = \{ \langle M, x \rangle \mid M(x) \text{ akceptuje} \} $$

Zaktadamy, że $H \in \mathbb{R}$. Konstruujemy nową maszynę Turinga $M$:

$$ M(x): $$
$$ \begin{cases}
\text{if } \langle x, x \rangle \in H: & \text{reject} \\
\text{else: accept}
\end{cases} $$

Czy $M$ akceptuje słowo $\langle M \rangle$?

- Jeśli tak, to znamy, że $\langle M, M \rangle \in H$, czyli $M$ odnosi się do swojego kodu.
- Jeśli nie, to znamy, że $\langle M, M \rangle \notin H$, czyli $M$ akceptuje swojego kodu.

Sporność! Jeśli $M(x)$ akceptuje, to $\langle M, x \rangle \notin H$; jeśli nie akceptuje, to $\langle M, x \rangle \in H$.

### Diagonalizacja

Definiujemy język:
$$ L = \left\{ \langle M \rangle \mid M \text{ nie akceptuje } \langle M \rangle \right\} $$

Ten język jest nierozstrzygalny. Przykładowa macierz maszyn Turinga:

|   | ε | 0 | 1 | 00 | 01 | 10 | 11 | 000 |
|---|---|---|---|----|----|----|----|-----|
| M1 | ε | A | R | A  | A  | A  | A  | A   |
| M2 | 0 | R | R | A  | R  | A  | A  | R   |
| M3 | 1 | R | R | A  | R  | R  | R  | A   |
| M4 | 00| A | R | A  | A  | R  | R  | R   |

Pierwsza przekątna macierzy tworzy opisy maszyn, które nie akceptują swojego kodu.

### Problem Stopu i Kolejne Rozpatrywania

Definiujemy język:
$$ H = \left\{ \langle M_{1,\times} \rangle \right\} $$
Ten język jest nierozstrzygalny i nie należy do RE (rozstrzygalnych języków).

Problem stopu jest przykładem nierozstrzygalnego języka.