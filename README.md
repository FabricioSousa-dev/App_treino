# 🏋️ App Treino

Organizador de treinos em Python, com interface web e versão para terminal.

## Funcionalidades

- Cadastro de usuários com cálculo de IMC
- Exercícios por dia da semana, com séries e repetições
- Edição e exclusão de exercícios
- Exclusão de usuários
- API REST em Flask e banco de dados SQLite

## Como rodar

```bash
pip install -r requirements.txt
python api.py      # interface web em http://127.0.0.1:5000
python main.py     # versão para terminal
```

## 🚧 Próximos passos

- [ ] Cadastro e login com e-mail e senha
- [ ] Armazenar as senhas com hash
- [ ] Cada usuário acessar apenas os próprios treinos
- [ ] Organizar treinos por semana e por ano
- [ ] Usar um banco que não seja local