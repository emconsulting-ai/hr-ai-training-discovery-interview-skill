# HR AI Training Discovery Interview Skill

> Monta roteiros de entrevista de descoberta com profissionais de RH/T&D sobre como as empresas treinam as pessoas para usar IA com segurança, gera o roteiro em Word e sintetiza as respostas em oportunidades.

**RH · Letramento em IA · Pesquisa de mercado** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* An Agent Skill that builds a ~10-question discovery interview guide for HR / L&D professionals about safe AI use and AI training in their companies. It opens with the interviewee's company context (buyer of training, provider, or both), keeps commercial intent implicit, exports the guide to Word (.docx) and turns interview notes into an anonymized synthesis with opportunities for training, mentoring or partnerships.

## O que faz

- Roteiro-base de 10 perguntas em 5 blocos (contexto, IA no dia a dia, riscos, treinamento atual, decisão), com sondagens
- Abertura com consentimento e fechamento que pede permissão para retorno
- Gerador `scripts/build_interview_docx.py` (python-docx): roteiro em Word com campos do entrevistado, perguntas numeradas, sondagens e linhas para anotação
- Codebook e modelo de síntese para consolidar várias entrevistas sem identificar pessoas ou empresas

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça, por exemplo: "monte um roteiro de entrevista com RH sobre treinamento em uso seguro de IA, em Word".

Gerador isolado:

```bash
pip install python-docx
python scripts/build_interview_docx.py examples/roteiro_exemplo.json --out output/roteiro_entrevista_rh.docx
```

## Arquivos

- `SKILL.md` — instruções da skill
- `references/roteiro-base.md` — 10 perguntas com sondagens
- `references/sintese-template.md` — codebook e estrutura da síntese
- `scripts/build_interview_docx.py` — gerador do roteiro em .docx
- `examples/roteiro_exemplo.json` — exemplo de entrada

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. Nenhum dado de entrevistado, cliente ou empresa está incluído. A skill orienta a pedir consentimento e a anonimizar as respostas na síntese.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar este material para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
