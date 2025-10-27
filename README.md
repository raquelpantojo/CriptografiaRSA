# 🔐 Criptografia RSA com Interface Gráfica (Tkinter)

**Atualizado em:** 27/10/2025  
**Autora:** Raquel Pantojo de Souza Bachour  

---

## 📘 Descrição do Projeto
Este projeto implementa o algoritmo **RSA (Rivest–Shamir–Adleman)** — um dos métodos mais conhecidos de **criptografia assimétrica** — utilizando **Python** e uma interface construída com **Tkinter**.

A aplicação permite **inserir manualmente os valores de P, Q e E**, realizar a **criptografia de uma mensagem de texto** e, em seguida, **descriptografá-la** visualmente.  
Além de mostrar o resultado final, o programa exibe **detalhes passo a passo** do processo de criptografia, as **chaves geradas** e os **valores intermediários** calculados.

---

## 🧠 Conceito Teórico — Algoritmo RSA

O RSA é baseado em operações matemáticas envolvendo números primos e a dificuldade de fatorar números grandes.  
O processo básico é o seguinte:

1. Escolhe-se dois números primos distintos `P` e `Q`.  
2. Calcula-se:
   - `n = P * Q`
   - `φ(n) = (P - 1) * (Q - 1)`
3. Escolhe-se um número `E` tal que:
   - `1 < E < φ(n)`
   - `mdc(E, φ(n)) = 1`
4. Calcula-se o **inverso modular de E**, denominado `D`, que satisfaz:
(E * D) ≡ 1 (mod φ(n))

markdown
Copiar código
5. As chaves são:
- **Chave pública:** (E, N)
- **Chave privada:** (D, N)

A criptografia e descriptografia seguem as fórmulas:
C = M^E mod N # Cifra
M = C^D mod N # Decifra

yaml
Copiar código

---

## 💻 Funcionalidades do Programa

- Permite **modo automático** (valores fixos de P e Q) ou **modo manual** (valores inseridos pelo usuário).  
- Calcula automaticamente:
  - `n`, `φ(n)`, chave pública e chave privada.
- Verifica se:
  - P e Q são primos.
  - E é coprimo com φ(n).
- Exibe resultados:
  - Mensagem criptografada (lista de inteiros)
  - Detalhes de cada caractere (ASCII e valor cifrado)
  - Resumo das chaves
- Interface visual simples e funcional, feita com **Tkinter**.

---

## 🧩 Estrutura do Código

| Parte | Função |
|-------|--------|
| `eh_primo(num)` | Verifica se um número é primo. |
| `modinv(a, m)` | Calcula o inverso modular (para obter D). |
| `criptografar()` | Realiza o processo de criptografia e exibe os resultados. |
| `descriptografar()` | Reverte a criptografia usando D e N. |
| `alternar_modo()` | Alterna entre modo automático e manual. |
| Interface Tkinter | Cria campos de entrada, botões, rótulos e áreas de texto roláveis. |

---

## ⚙️ Como Executar

### ✅ Pré-requisitos
- Python 3 instalado.  
- Tkinter (já incluso na instalação padrão do Python).

## Na interface:  
Escolha modo automático ou manual.

Digite os valores de P, Q e E.

Insira uma mensagem no campo de texto.


## 👩‍💻 Autoria

Raquel Pantojo de Souza Bachour
Desenvolvido como trabalho da disciplina de Segurança da Informação - FATEC Ribeirão Preto

