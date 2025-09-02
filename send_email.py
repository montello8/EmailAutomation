import yagmail
import os
from config import EMAIL, SENHA


yag = yagmail.SMTP(EMAIL, SENHA)


destinatarios = {
    "cliente1@email.com": "Cliente 1",
    "cliente2@email.com": "Cliente 2"
}


assunto = "Relatório Semanal"


caminho_relatorios = "reports/"


anexos = [os.path.join(caminho_relatorios, f) for f in os.listdir(caminho_relatorios)]


def enviar_emails():
    for email, nome in destinatarios.items():
        corpo = f"""
        Olá {nome},

        Segue em anexo o relatório semanal.

        Atenciosamente,
        Equipe XYZ
        """
        yag.send(to=email, subject=assunto, contents=corpo, attachments=anexos)
        print(f"Email enviado para {nome} ({email})")


if __name__ == "__main__":
    enviar_emails()
    print("Todos os emails foram enviados!")
