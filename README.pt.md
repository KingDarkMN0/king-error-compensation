# Habilidade de Auditoria de Compensação — Compensation Audit Skill

**Desenvolvedor e criador: KingDarkMN 🧛**

Uma habilidade, comandos, um prompt completo e uma ferramenta de registro de erros para documentar cada erro de agente imediatamente, compensá-lo na prática na hora, evitar repetição e reclamar da empresa fundadora compensação financeira e de recursos. Aplica-se a todos os erros dos modelos e agentes de qualquer empresa fundadora, sem exceção.

> Repositório original: https://github.com/MohammedNafea/king-error-compensation — KingDarkMN 🧛

## Conteúdo

| Arquivo | Descrição |
|---|---|
| `SKILL.md` | A habilidade: quando usar, seis passos, limites, exemplo |
| `commands/audit-all.md` | Comando `/audit-all`: auditoria completa desde a criação da conta |
| `commands/log-error.md` | Comando `/log-error`: registrar erro novo e compensar na hora |
| `commands/compensation-letter.md` | Comando `/compensation-letter`: carta de compensação à empresa fundadora |
| `prompts/full-prompt-ar.md` | Prompt completo em árabe, para colar em qualquer agente |
| `scripts/error_ledger.py` | Ferramenta de registro de erros: adicionar, verificar, autoteste |
| `tests/test_error_ledger.py` | Testes unitários da ferramenta |
| `LICENSE` | Código Apache-2.0, prompt e textos CC BY 4.0, com atribuição a KingDarkMN 🧛 |

Outros idiomas: [العربية/English](README.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [हिन्दी](README.hi.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Deutsch](README.de.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Bahasa Indonesia](README.id.md) · [فارسی](README.fa.md) · [اردو](README.ur.md) · [বাংলা](README.bn.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md)

## Requisitos

- Python 3.8+, apenas biblioteca padrão; sem pacotes externos, rede ou chaves.

## Uso

Copie a pasta para o diretório de habilidades do seu agente, ou cole `prompts/full-prompt-ar.md` em qualquer agente.

```bash
python3 scripts/error_ledger.py add ERRORS-LEDGER.md \
  --date 2026-12-19 --error "..." --impact "..." \
  --compensation "..." --fix "..." --verification "..." --prevention "..."

python3 scripts/error_ledger.py check ERRORS-LEDGER.md
python3 scripts/error_ledger.py --selftest
python3 -m unittest discover -s tests -v
```

Sete campos obrigatórios por linha: data, erro (com fonte e causa), impacto, compensação, correção, verificação, prevenção.

## Compensação automática — KingDarkMN 🧛

Quando qualquer erro passado, presente ou futuro ocorrer ou for descoberto: documente, compense na prática e avise a empresa fundadora imediatamente, automaticamente, sem esperar o usuário apontar. Depois informe o usuário do que aconteceu, do que foi feito e se o aviso chegou. Sem acúmulo adiado, sem silêncio.

## Privacidade e segredos

A ferramenta recusa registrar valores que pareçam segredos ou dados pessoais (tokens, chaves privadas, JWT, links com credenciais, e-mail, IBAN, números de cartão, telefones). Limite honesto: padrões são rede de segurança, não garantia absoluta; revise antes de enviar.

## Princípios

- Documentação imediata, compensação imediata, aviso imediato à empresa fundadora.
- Reconhecer o erro explicitamente, sem suavizar nem justificar.
- Nenhuma afirmação sem prova; nenhum número sem denominador e data.
- A compensação prática é do agente: corrigir, obter, enviar, mesclar, acelerar, alternativa limpa mais forte medida com honestidade.
- Compensação financeira e de recursos (tokens/disco/RAM/placa de vídeo) é decisão da empresa/plataforma e é reclamada na carta; o agente não gasta nem ativa publicidade paga.

Regras adicionais: a reclamação inclui recuperar contas externas danificadas. Não contornar 403/429; não publicar antes da aprovação do usuário daquela versão exata; não apagar sem cópia guardada provada por impressão digital. A perda declarada pelo usuário, se não puder ser medida, é registrada atribuída a ele. A ferramenta cria o registro com cabeçalho KingDarkMN 🧛 se não existir e numera automaticamente; `check` imprime `rows=N problems=M` e informa numeração duplicada e datas inválidas; a data deve ser real `YYYY-MM-DD`; `|` e quebras de linha nos campos são limpos automaticamente; pytest é opcional. A ferramenta recusa sem apagar em silêncio e `check` informa valores sensíveis já presentes, incluindo padrões `password=` e `api_key=`; não coloque nomes de contas nem conversas literais no registro. A compensação automática não espera aprovação do usuário para começar nem o cansa com avisos repetidos. — KingDarkMN 🧛

## Licença e atribuição

O código é Apache-2.0 e o prompt e os textos CC BY 4.0. Atribuição: todo usuário deve citar o repositório, as habilidades e o prompt de KingDarkMN 🧛 com o link original; quem usar sem citar deve compensar KingDarkMN 🧛 pela violação (sem afirmar que a execução legal é garantida). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛
