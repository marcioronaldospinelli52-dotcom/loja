# FORÇA — loja fitness em Django, sem banco de dados

Projeto demonstrativo de e-commerce para **roupas e equipamentos esportivos**. Não inclui venda de anabolizantes ou outras substâncias controladas.

## Requisitos
- Python 3.10+
- pip

## Instalação
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
pip install -r requirements.txt
python manage.py check
python manage.py runserver
```
Abra http://127.0.0.1:8000/

Não execute `migrate`: o projeto não usa banco de dados. O catálogo fica em `store/catalog.py`; o carrinho fica em cookie de sessão assinado pelo Django. Assim, o carrinho pode ser perdido se o usuário limpar cookies ou trocar de navegador.

## Configurar pedidos por WhatsApp
Defina a variável de ambiente `WHATSAPP_NUMBER` com DDI + DDD + número, somente dígitos. Exemplo fictício: `5511999999999`.
- PowerShell: `$env:WHATSAPP_NUMBER="5511999999999"`
- Linux/macOS: `export WHATSAPP_NUMBER="5511999999999"`

Reinicie o servidor. O checkout monta uma mensagem com o resumo do carrinho e abre o WhatsApp. Não há cobrança online, cálculo de frete ou gestão de estoque.

## Personalização
- Produtos e preços: `store/catalog.py`
- Aparência: `static/css/style.css`
- Páginas: `templates/store/`
- Rotas e lógica: `config/urls.py` e `store/views.py`

## Antes de publicar
1. Configure `SECRET_KEY` forte e `DEBUG=False`.
2. Informe seu domínio em `ALLOWED_HOSTS`.
3. Configure HTTPS e cookies seguros no ambiente de produção.
4. Adicione política de privacidade, termos, dados da empresa, regras de troca/devolução e informações de entrega.
5. Integre um gateway de pagamento e uma solução de estoque se precisar de checkout automático.
6. Faça revisão de segurança e testes. Este projeto é um ponto de partida, não uma plataforma de produção auditada.
