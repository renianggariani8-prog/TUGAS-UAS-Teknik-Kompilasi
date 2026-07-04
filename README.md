# Proyek Akhir Kompilasi

## Nama

Reni Anggariani

## Mata Kuliah

Kompilasi

## Konstruksi yang Dipilih

Percabangan (If-Else)

## Bahasa Pemrograman

Python

## Tahapan

- Analisis Leksikal
- Analisis Sintaksis
- Analisis Semantik
- Three Address Code

---

# Contoh Source Code

```c
if (x > 5) {
    y = 1;
}
else {
    y = 0;
}
```

---

# Pattern (BNF)

```bnf
<if_stmt> ::= "if" "(" <condition> ")" "{" <statement> "}" "else" "{" <statement> "}"

<condition> ::= <identifier> <operator> <number>

<statement> ::= <identifier> "=" <number>

<identifier> ::= letter(letter|digit)*

<operator> ::= ">" | "<" | ">=" | "<=" | "==" | "!="

<number> ::= digit+
```

### Penjelasan

- `<if_stmt>` merupakan aturan utama untuk percabangan `if-else`.
- `<condition>` menyatakan kondisi yang akan diperiksa.
- `<statement>` merupakan perintah yang dijalankan pada blok `if` atau `else`.
- `<identifier>` adalah nama variabel, misalnya `x` atau `y`.
- `<operator>` adalah operator perbandingan seperti `>`, `<`, `==`, dan lainnya.
- `<number>` adalah nilai numerik yang digunakan dalam kondisi atau penugasan.
