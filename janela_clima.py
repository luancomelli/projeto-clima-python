import requests
import tkinter as tk
from tkinter import messagebox
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("api_key")

if not api_key:
    messagebox.showerror("Erro Crítico", "A api_key não foi encontrada. Verifique seu arquivo .env")
    exit()


def obter_clima(cidade):
    
    link_api = 'http://api.weatherapi.com/v1/current.json'
    parameters = {
        'key': api_key,
        'q': cidade,
        'lang': 'pt'
    }

    try:
        resposta = requests.get(link_api, params=parameters)

        if resposta.status_code == 200:
            dados = resposta.json()
            temperatura = dados['current']['temp_c']
            descr = dados['current']['condition']['text']
            return f"Clima em {cidade.title()}:\n{temperatura}°C, {descr}"
        else:
            erro_msg = resposta.json().get('error', {}).get('message', 'Erro desconhecido.')
            return f"Erro ao buscar clima: {erro_msg}"

    except requests.exceptions.RequestException as e:
        return f"Erro de conexão: {e}"

def ao_clicar_no_botao():
    cidade = entrada_cidade.get()
    if not cidade:
        messagebox.showwarning("Aviso", "Por favor, digite o nome de uma cidade.")
        return

    label_resultado.config(text=f"Buscando clima para {cidade}...")
    resultado_clima = obter_clima(cidade)
    label_resultado.config(text=resultado_clima)


janela = tk.Tk()
janela.title("Previsão do Tempo")
janela.geometry("400x250")

label_instrucao = tk.Label(janela, text="Digite o nome da cidade:", font=("Arial", 14))
label_instrucao.pack(pady=10)

entrada_cidade = tk.Entry(janela, font=("Arial", 12), width=30)
entrada_cidade.pack(pady=5)

botao_buscar = tk.Button(janela, text="Buscar Clima", font=("Arial", 12), command=ao_clicar_no_botao)
botao_buscar.pack(pady=10)

label_resultado = tk.Label(janela, text="", font=("Arial", 14), justify=tk.LEFT)
label_resultado.pack(pady=20)

janela.mainloop()

