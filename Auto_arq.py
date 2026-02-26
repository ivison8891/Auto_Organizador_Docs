
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox


# Função que organiza arquivos
def organizar_arquivos():
    pasta = caminho_var.get()

    if not pasta:
        messagebox.showwarning("Aviso", "Selecione uma pasta primeiro!")
        return

    caminho = Path(pasta)

    tipos_arquivos = {
        "COREL": [".vdr"],
        "DWG": [".dwg"],
        "PDF": [".pdf"],
        "Imagens": [".png", ".jpg", ".jpeg", ".gif",".tif",".webp"],
        "Planilhas": [".xls", ".xlsx", ".csv"],
        "Documentos": [".doc", ".docx", ".txt",".pptx"],
        "Vídeos": [".mp4", ".mkv", ".avi"],
        "Compactados": [".zip", ".rar"],
        "Musicas": [".mp3",".wma",".aac / .m4a","(.wav"],
        "APPs": [".exe"]
    }

    resultado_texto.delete(1.0, tk.END)

    for arquivo in caminho.iterdir():
        if arquivo.is_file():
            extensao = arquivo.suffix.lower()

            for pasta_nome, extensoes in tipos_arquivos.items():
                if extensao in extensoes:
                    pasta_destino = caminho / pasta_nome
                    pasta_destino.mkdir(exist_ok=True)

                    destino = pasta_destino / arquivo.name
                    shutil.move(str(arquivo), str(destino))

                    resultado_texto.insert(tk.END, f"Movido: {arquivo.name} → {pasta_nome}\n")
                    break

    messagebox.showinfo("Sucesso", "Organização concluída!")


# Função para escolher pasta
def selecionar_pasta():
    pasta = filedialog.askdirectory()
    caminho_var.set(pasta)


# Criando janela
janela = tk.Tk()
janela.title("Organizador de Arquivos.ivi")
janela.geometry("400x200")

caminho_var = tk.StringVar()

# Botão selecionar pasta
botao_selecionar = tk.Button(janela, text="Selecionar Pasta", command=selecionar_pasta)
botao_selecionar.pack(pady=10)

# Campo mostrando pasta escolhida
entrada_pasta = tk.Entry(janela, textvariable=caminho_var, width=70)
entrada_pasta.pack(pady=5)

# Botão organizar
botao_organizar = tk.Button(janela, text="Organizar Arquivos", command=organizar_arquivos)
botao_organizar.pack(pady=10)

# Área de resultado
resultado_texto = tk.Text(janela, height=10)
resultado_texto.pack(pady=10)

janela.mainloop()