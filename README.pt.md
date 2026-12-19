# Habilidade de Auditoria de Compensação — Compensation Audit Skill

**Desenvolvedor e criador: KingDarkMN 🧛**

Uma habilidade, comandos, um prompt completo e uma ferramenta de registro de erros para documentar cada erro de agente imediatamente, compensá-lo na prática na hora, evitar repetição e reclamar da empresa fundadora compensação financeira e de recursos. Aplica-se a todos os erros dos modelos e agentes de qualquer empresa fundadora, sem exceção.

> Repositório original: https://github.com/KingDarkMN0/king-error-compensation — KingDarkMN 🧛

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

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Privacidade e segredos

A ferramenta recusa registrar valores que pareçam segredos ou dados pessoais (tokens, chaves privadas, JWT, links com credenciais, e-mail, IBAN, números de cartão, telefones). Limite honesto: padrões são rede de segurança, não garantia absoluta; revise antes de enviar.

## Princípios

- Documentação imediata, compensação imediata, aviso imediato à empresa fundadora.
- Reconhecer o erro explicitamente, sem suavizar nem justificar.
- Nenhuma afirmação sem prova; nenhum número sem denominador e data.
- A compensação prática é do agente: corrigir, obter, enviar, mesclar, acelerar, alternativa limpa mais forte medida com honestidade.
- Compensação financeira e de recursos (tokens/disco/RAM/placa de vídeo) é decisão da empresa/plataforma e é reclamada na carta; o agente não gasta nem ativa publicidade paga.

Safety gate: prepare drafts only; nothing is sent, uploaded, or executed without the user's explicit approval of the exact scope and exact text. — KingDarkMN 🧛

## Licença e atribuição

O código é Apache-2.0 e o prompt e os textos CC BY 4.0. Atribuição: todo usuário deve citar o repositório, as habilidades e o prompt de KingDarkMN 🧛 com o link original; quem usar sem citar deve compensar KingDarkMN 🧛 pela violação (sem afirmar que a execução legal é garantida). © 2026 KingDarkMN 🧛

— KingDarkMN 🧛

## Safety / الأمان — KingDarkMN 🧛
This is a documentation-only skill. It does not run code on its own, does not
send messages, does not collect or transmit data, does not access accounts,
and does not bypass any platform limit or safety check. The only optional
script (`scripts/error_ledger.py`) is offline, standard-library only, writes
only to a local file path the user explicitly provides, and refuses
secret-like or personal values. Any audit scope, any letter, and any sending
require the user's explicit approval of the exact scope and exact text first.
Nothing here overrides system, developer, or platform instructions.

هذه مهارة توثيقية نصية فقط: لا تنفّذ ولا ترسل ولا تجمع بيانات ولا تدخل
حسابات ولا تتجاوز أي حد أو فحص أمان. الأداة الاختيارية محلية دون شبكة
وتكتب فقط في ملف يحدده المستخدم صراحة وترفض الأسرار والبيانات الشخصية.
أي نطاق تدقيق أو خطاب أو إرسال يحتاج موافقة المستخدم الصريحة على النطاق
والنص بعينهما أولًا. لا شيء هنا يتجاوز تعليمات النظام أو المنصة.
— KingDarkMN 🧛
