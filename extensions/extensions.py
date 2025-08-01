# cs50: extensões de arquivo - .algo deve retornar algo/algo
# tipos de mídia: MIME - determina como exibir arquivos da web
# .gif .jpg .jpeg .png .pdf .txt .zip
# se terminar com qualquer outro sufixo, enviar para application/octet-stream

# https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/MIME_types/Common_types
# https://docs.python.org/3/library/stdtypes.html#string-methods

def mime(file):
    file = file.strip().lower()

    if file.endswith(".gif"):
        return "image/gif"
    elif file.endswith(".jpg") or file.endswith(".jpeg"):
        return "image/jpeg"
    elif file.endswith(".png"):
        return "image/png"
    elif file.endswith(".pdf"):
        return "application/pdf"
    elif file.endswith(".txt"):
        return "text/plain"
    elif file.endswith(".zip"):
        return "application/zip"
    else:
        return "application/octet-stream"

print(mime(input("File name: ")))
