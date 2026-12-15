## Operacje na językach

Operacje na językach są kluczowe w teorii języków formalnych. Definiujemy je jako:
- **Unia**: $L_1 \cup L_2$ – to zbiór wszystkich słów należących do albo do jednego, albo drugiego języka.
- **Intersekcja**: $L_1 \cap L_2$ – to zbiór wszystkich słów należących jednocześnie do obu języków.
- **Konkatenacja**: $L_1 \cdot L_2 = \{xy \mid x \in L_1, y \in L_2\}$ – to zbiór wszystkich konkatenacji słów z pierwszego języka ze słowami z drugiego języka.

### Przykłady Języków

Przykłady języków nad alfabetem $\Sigma = \{0, 1\}$:
- $L_1 = \{0, 010, 1111\}$
- $L_2 = \{0^n1^n \mid n \in \mathbb{N}\}$

### Potęgi Klina

Potęga klina języka jest definiowana jako:
$$ L^* = \{\varepsilon\} \cup L \cup L^2 \cup L^3 \cup \ldots $$

To oznacza, że język zawiera słowo puste oraz wszystkie możliwe konkatenacje słów z danego języka. Na przykład dla języka $L = \{a, w, awa\}$:

- $L^2 = \{aa, aw, aawa, wa, waw, wawa, awaa, awaw, awawa\}$
- $L^* = \{\varepsilon\} \cup \{a, w, awa\} \cup L^2 \cup L^3 \cup \ldots$

### Zastosowanie Operacji na Językach

Operacje te są używane do modelowania różnych problemów, takich jak testowanie pierwszości w liczbach unarnych. Język $L_3 = \{1^p \mid p \text{ jest liczbą pierwszą}\}$ służy do tego celu, ponieważ słowa z tego języka odpowiadają długościom napisów, które są liczbami pierwszymi.

## Przykład: Testowanie Pierwszości

Język $L_3$ zawiera tylko ciągi jedynek o długościach będących liczbami pierwszymi. Na przykład:
- "1" należy do $L_3$ (1 jest liczbą pierwszą)
- "1111" nie należy do $L_3$ (4 nie jest liczbą pierwszą)

Jeśli dany ciąg jedynek należy do języka $L_3$, to jego długość jest liczbą pierwszą. To pozwala formalnie opisać kwestię testowania pierwszości dla liczb unarnych.

## Podsumowanie

Operacje na językach, takie jak unia, intersekcja i konkatenacja, pozwalają nam formalnie opisywać różnorodne problemy obliczeniowe. Potęga klina ($L^*$) pozwala na uwzględnienie dowolnej liczby powtórzeń słów z danego języka. Języki, takie jak $L_3$, służyłyby do modelowania problemu testowania pierwszości w liczbach unarnych.