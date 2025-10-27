# atualizado dia 27/10/2025
# Raquel Pantojo de Souza Bachour  

import tkinter as tk
from tkinter import messagebox, scrolledtext
import math

# ---------- Funções auxiliares ----------
def modinv(a, m):
    """Calcula o inverso modular."""
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    return x1 + m0 if x1 < 0 else x1


def eh_primo(num):
    """Verifica se um número é primo."""
    if num < 2:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

# ---------- Função de Criptografia ----------
def criptografar():
    try:
        modo = var_modo.get()

        # ---------- Definição de P e Q ----------
        if modo == "manual":
            p = int(entry_p.get())
            q = int(entry_q.get())

            # (a) P e Q devem ser números positivos e diferentes
            if p <= 1 or q <= 1:
                messagebox.showerror("Erro", "P e Q devem ser maiores que 1.")
                return
            if p == q:
                messagebox.showerror("Erro", "P e Q devem ser diferentes.")
                return

            # (b) P e Q devem ser números primos
            if not (eh_primo(p) and eh_primo(q)):
                messagebox.showerror("Erro", "P e Q devem ser números primos.")
                return
            # --- Garante que P > Q apenas para consistência ---
            if p < q:
                p, q = q, p  # troca para manter p > q
        else:
            p = 10007
            q = 10909

        # ---------- Cálculo de N e Z ----------
        n = p * q
        z = (p - 1) * (q - 1)

        # ---------- Validação de E ----------
        try:
            e = int(entry_e.get())
        except ValueError:
            messagebox.showerror("Erro", "E deve ser um número inteiro.")
            return

        # (a) E deve ser positivo
        if e <= 1:
            messagebox.showerror("Erro", "E deve ser inteiro maior que 1.")
            return

                # 2) E normalmente deve ser menor que z (phi(n)); garante-se 1 < e < z
        if not (1 < e < z):
            messagebox.showerror("Erro", f"E deve ser maior que 1 e menor que φ(n) = {z}.")
            return

        # E deve ser coprimo com z
        if math.gcd(e, z) != 1:
            messagebox.showerror("Erro", f"E ({e}) não é coprimo com φ(n) ({z}). Escolha outro E.")
            return
        
        # E deve ser coprimo com z
        if math.gcd(e, z) != 1:
            messagebox.showerror("Erro", f"E ({e}) não é coprimo com z ({z}).")
            return

        # ----------  Cálculo da chave privada ----------
        d = modinv(e, z)

        # ----------  Mensagem ----------
        msg = entry_msg.get()
        if not msg:
            messagebox.showerror("Erro", "Digite uma mensagem.")
            return

        # ----------  Criptografia ----------
        msg_ascii = [ord(char) for char in msg]
        texto_criptografado = [pow(ascii_val, e, n) for ascii_val in msg_ascii]

        # ----------  Exibir resultados ----------
        label_encrypted_message.config(text=f"Mensagem Criptografada: {texto_criptografado}")
        text_detalhes.delete(1.0, tk.END)
        for char, ascii_val, cripto in zip(msg, msg_ascii, texto_criptografado):
            text_detalhes.insert(tk.END, f"Caractere: {char} | ASCII: {ascii_val} | Criptografado: {cripto}\n")

        # ----------  Atualiza painel lateral ----------
        text_lateral.delete(1.0, tk.END)
        text_lateral.insert(tk.END, f"P: {p}\nQ: {q}\n\n")
        text_lateral.insert(tk.END, f"N = {n}\nZ = {z}\n\n")
        text_lateral.insert(tk.END, f"Chave Pública (e, n): ({e}, {n})\n")
        text_lateral.insert(tk.END, f"Chave Privada (d, n): ({d}, {n})\n\n")

        # ---------- Guarda dados para descriptografia ----------
        global dados_rsa
        dados_rsa = {"texto_cifrado": texto_criptografado, "n": n}

        entry_d_priv.delete(0, tk.END)
        entry_n_priv.delete(0, tk.END)
        entry_d_priv.insert(0, str(d))
        entry_n_priv.insert(0, str(n))

        messagebox.showinfo("Sucesso", "Mensagem criptografada! Agora insira a chave privada para descriptografar.")

    except ValueError:
        messagebox.showerror("Erro", "Insira números inteiros válidos para P, Q e E.")



# ---------- Função de Descriptografia ----------
def descriptografar():
    try:
        if not dados_rsa:
            messagebox.showerror("Erro", "Nenhuma mensagem criptografada ainda.")
            return

        texto_cifrado = dados_rsa["texto_cifrado"]
        n = int(entry_n_priv.get())
        d = int(entry_d_priv.get())

        texto_descriptografado_numeros = [pow(c, d, n) for c in texto_cifrado]
        texto_descriptografado = ''.join(chr(num) for num in texto_descriptografado_numeros)

        
        
        text_detalhes.insert(tk.END, f"\n--- DESCRIPTOGRAFIA ---\nTexto descriptografado: {texto_descriptografado}\n")
        messagebox.showinfo("Descriptografia concluída", f"Texto descriptografado: {texto_descriptografado}")

    except ValueError:
        messagebox.showerror("Erro", "Digite valores válidos para D e N.")

def alternar_modo():
    if var_modo.get() == "manual":
        frame_pq.pack(pady=5)
    else:
        frame_pq.pack_forget()

# ---------- Interface ----------
root = tk.Tk()
root.title("🔐 RSA - Criptografia de Mensagens")
root.geometry("1200x600")
root.configure(bg="#ECEFF1")

dados_rsa = {} 

# Frames principais
frame_principal = tk.Frame(root, bg="white")
frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

# Frame das colunas lado a lado
frame_colunas = tk.Frame(frame_principal, bg="white")
frame_colunas.pack(fill="both", expand=True)

# Coluna 1 - Criptografia
frame_cripto = tk.Frame(frame_colunas, bg="white")
frame_cripto.pack(side="left", fill="both", expand=True, padx=10)

# Coluna 2 - Descriptografia
frame_descripto = tk.Frame(frame_colunas, bg="#f7f7f7")
frame_descripto.pack(side="right", fill="both", expand=True, padx=10)

# ---------- Coluna Esquerda: Criptografia ----------
tk.Label(frame_cripto, text="🔒 Criptografia", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

var_modo = tk.StringVar(value="auto")
tk.Label(frame_cripto, text="Modo de operação:", bg="#FFFFFF", fg="#060312").pack()
tk.Radiobutton(frame_cripto, text="Automático (p=10007, q=10909)", variable=var_modo, value="auto", command=alternar_modo, bg="white").pack(anchor="w")
tk.Radiobutton(frame_cripto, text="Manual (inserir p e q)", variable=var_modo, value="manual", command=alternar_modo, bg="white").pack(anchor="w")

frame_pq = tk.Frame(frame_cripto, bg="white")
tk.Label(frame_pq, text="P:", bg="white").pack()
entry_p = tk.Entry(frame_pq, width=20, bd=2, relief="solid")
entry_p.pack(pady=3)
tk.Label(frame_pq, text="Q:", bg="white").pack()
entry_q = tk.Entry(frame_pq, width=20, bd=2, relief="solid")
entry_q.pack(pady=3)

tk.Label(frame_cripto, text="Mensagem:", bg="white").pack(pady=5)
entry_msg = tk.Entry(frame_cripto, width=40, bd=2, relief="solid")
entry_msg.pack(pady=5)

tk.Label(frame_cripto, text="E :", bg="white").pack()
entry_e = tk.Entry(frame_cripto, width=20, bd=2, relief="solid")
entry_e.pack(pady=5)

tk.Button(frame_cripto, text="🔒 Criptografar", bg="black", fg="white", font=("Arial", 11, "bold"), command=criptografar).pack(pady=10)

# ---------- Coluna Direita: Descriptografia ----------
tk.Label(frame_descripto, text="🔓 Descriptografia", font=("Arial", 16, "bold"), bg="#f7f7f7").pack(pady=10)

tk.Label(frame_descripto, text="D (chave privada):", bg="#f7f7f7").pack()
entry_d_priv = tk.Entry(frame_descripto, width=40, bd=2, relief="solid")
entry_d_priv.pack(pady=3)

tk.Label(frame_descripto, text="N:", bg="#f7f7f7").pack()
entry_n_priv = tk.Entry(frame_descripto, width=40, bd=2, relief="solid")
entry_n_priv.pack(pady=3)

tk.Button(frame_descripto, text="Descriptografar", bg="black", fg="white", font=("Arial", 11, "bold"), command=descriptografar).pack(pady=10)

label_encrypted_message = tk.Label(frame_descripto, text="Mensagem Criptografada:", bg="#f7f7f7", font=("Arial", 10, "bold"))

# ---------- Área de resultados abaixo ----------
tk.Label(frame_principal, text=" 📋  Detalhes do Processo", bg="white", font=("Arial", 13, "bold")).pack(pady=10)
text_detalhes = scrolledtext.ScrolledText(frame_principal, width=120, height=10, wrap=tk.WORD, bd=2, relief="solid")
text_detalhes.pack(pady=5)

tk.Label(frame_principal, text=" 🔑 Resumo de Chaves", bg="white", font=("Arial", 13, "bold")).pack(pady=10)
text_lateral = scrolledtext.ScrolledText(frame_principal, width=120, height=8, wrap=tk.WORD, bd=2, relief="solid")
text_lateral.pack(pady=5)

# Inicialização
alternar_modo()
root.mainloop()
