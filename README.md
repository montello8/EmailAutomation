📧 EmailAutomation

Automação de envio de emails com relatórios em Python.

Este projeto envia emails automáticos com anexos (Excel, PDF, CSV), podendo ser usado para relatórios semanais, lembretes ou notificações automáticas. Ideal para pequenas empresas ou clientes que desejam praticidade.

🚀 Funcionalidades

Envia emails para múltiplos destinatários.

Personaliza o corpo do email com o nome do destinatário.

Anexa automaticamente todos os arquivos da pasta reports/.

Pode ser facilmente integrado com agendamento automático (usando schedule).

Fácil de configurar e adaptar para diferentes tipos de relatórios.

🗂 Estrutura do Projeto
EmailAutomation/
├── reports/              # Pasta com arquivos de relatórios (Excel, PDF, CSV)
├── templates/            # Modelos de email (opcional)
├── send_email.py         # Script principal para envio de emails
├── config.py             # Configurações de email (NÃO COMMITAR NO GITHUB)
├── config_example.py     # Exemplo de configuração seguro para GitHub
├── requirements.txt      # Bibliotecas necessárias
└── README.md             # Este arquivo

⚙️ Pré-requisitos

Python 3.8 ou superior

Conta Gmail com verificação em 2 etapas ativada

Senha de App do Gmail (para autenticação segura)

📝 Configuração

Clone o repositório:

git clone https://github.com/seuusuario/EmailAutomation.git
cd EmailAutomation


Crie um ambiente virtual:

python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate


Instale as dependências:

pip install -r requirements.txt


Configure o email:

Copie o arquivo config_example.py para config.py e edite:

EMAIL = "seuemail@gmail.com"
SENHA = "sua_senha_de_app"


⚠️ Nunca envie config.py para o GitHub!

Coloque seus relatórios na pasta reports/.

🏃 Como rodar
python send_email.py


O script enviará emails para todos os destinatários configurados em send_email.py.

Você verá no terminal a confirmação de cada envio:

Email enviado para Cliente 1 (cliente1@email.com)
Email enviado para Cliente 2 (cliente2@email.com)
Todos os emails foram enviados!

📧 Personalização

Destinatários: no dicionário destinatarios do send_email.py, você pode adicionar/remover clientes.

Corpo do email: pode ser HTML ou texto simples.

Agendamento automático: usando a biblioteca schedule, você pode programar envio semanal, diário ou mensal.

📦 Dependências

yagmail
 – envio simplificado de emails.

pandas
 – manipulação de dados (opcional para relatórios).

openpyxl
 – leitura/escrita de Excel.

schedule
 – agendamento de tarefas (opcional).

Instale com:

pip install -r requirements.txt

💡 Ideias de evolução

Gerar relatórios automaticamente a partir de bancos de dados ou APIs.

Adicionar gráficos e PDFs automaticamente.

Criar interface web simples para gerenciar destinatários e relatórios.

Integrar com Google Drive ou OneDrive para pegar relatórios automaticamente.

📌 Licença

MIT License – livre para uso pessoal ou profissional.
