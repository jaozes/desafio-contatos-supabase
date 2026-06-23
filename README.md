# Desafio de Estágio - Python

Lê contatos do **Supabase** e envia mensagens personalizadas via **Z-API** (WhatsApp).

---

## Setup do Supabase

No painel do Supabase, crie a tabela `contatos` com o seguinte SQL:

```sql
create table contatos (
  id       serial primary key,
  nome     text not null,
  telefone text not null
);

-- Insira até 3 contatos de teste
insert into contatos (nome, telefone) values
  ('João',  '5511999990001'),
  ('Maria', '5511999990002'),
  ('Pedro', '5511999990003');
```

> O telefone deve estar no formato internacional sem `+` (ex.: `5511999990001`).

---

## Variáveis de ambiente

Copie `.env.example` para `.env` e preencha:

```bash
cp .env.example .env
```

| Variável           | Onde encontrar                                      |
|--------------------|-----------------------------------------------------|
| `SUPABASE_URL`     | Supabase → Project Settings → API → Project URL     |
| `SUPABASE_KEY`     | Supabase → Project Settings → API → anon public key |
| `ZAPI_INSTANCE`    | Z-API → painel da instância                         |
| `ZAPI_TOKEN`       | Z-API → painel da instância                         |
| `ZAPI_CLIENT_TOKEN`| Z-API → Security → Client-Token                     |

---

## Como rodar

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/b2bflow-desafio.git
cd b2bflow-desafio

# 2. Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
cp .env.example .env
# edite o .env com suas credenciais

# 5. Execute
python main.py
```

**Saída esperada:**
```
2026-06-20 10:00:00 [INFO] Iniciando envio de mensagens...
2026-06-20 10:00:01 [INFO] 3 contato(s) encontrado(s) no banco.
2026-06-20 10:00:02 [INFO] ✅ Mensagem enviada para João (5511999990001)
2026-06-20 10:00:03 [INFO] ✅ Mensagem enviada para Maria (5511999990002)
2026-06-20 10:00:04 [INFO] ✅ Mensagem enviada para Pedro (5511999990003)
2026-06-20 10:00:04 [INFO] Concluído — 3 enviado(s), 0 falha(s).
```

---

## Tecnologias

- Python 3.11+
- [Supabase Python SDK](https://github.com/supabase/supabase-py)
- [Z-API](https://z-api.io)
- `python-dotenv` · `requests`
