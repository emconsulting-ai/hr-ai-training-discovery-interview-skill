---
name: hr-ai-training-discovery-interview
description: Monta roteiros de entrevista de descoberta (discovery) com profissionais de RH, T&D e gestão de pessoas sobre como a empresa deles treina as pessoas para usar IA com segurança (uso responsável, proteção de dados, "higiene" de prompts) e sintetiza as respostas em oportunidades. O roteiro abre pelo contexto da empresa, não revela intenção comercial e coleta informação suficiente para uma conversa posterior sobre treinamento, mentoria ou parceria. Entrega o roteiro em Word (.docx) e, após as entrevistas, uma síntese com padrões e oportunidades. Use quando o usuário pedir um roteiro de entrevista, questionário, formulário ou pesquisa com RH sobre treinamento em IA, letramento em IA ou uso seguro de IA, ou pedir para analisar as respostas dessas entrevistas.
---

# Entrevista de discovery com RH sobre treinamento em IA

Objetivo: entender, com ~10 perguntas em 20–30 minutos, **como a organização do entrevistado prepara as pessoas para usar IA com segurança**, onde estão as dores e quem decide, sem transformar a conversa em venda.

## 1. Briefing (pergunte só o que faltar)

- **Objetivo do entrevistador**: pesquisa de mercado, prospecção de treinamento/mentoria, busca de parceiros (consultorias, escolas, plataformas) ou combinação.
- **Perfil dos entrevistados**: RH generalista, T&D/universidade corporativa, People Analytics, DHO, líder de RH, consultor de RH.
- **Formato**: entrevista falada (padrão), formulário online ou ambos.
- **Duração** e **idioma**.

Sem briefing, assuma: prospecção + parceria, RH/T&D de empresas médias e grandes, entrevista falada de 25 minutos, português.

## 2. Princípios do roteiro

1. **Abrir pela empresa do entrevistado**: ramo, porte, e se a empresa **compra** treinamentos, **oferece** treinamentos/consultoria a terceiros, ou ambos. Isso define se a pessoa é cliente potencial, parceira potencial ou as duas coisas.
2. **Intenção comercial implícita**: nada de "você contrataria…". Pergunte sobre situação atual, dificuldades, quem decide, como compram e o que já tentaram.
3. **Do geral ao específico**: contexto → uso de IA hoje → riscos percebidos → treinamento atual → decisão e orçamento → abertura.
4. **Perguntas abertas**, uma ideia por pergunta, sem jargão. Termos como "sanitização" ou "higiene de dados" devem vir com explicação simples ("cuidados com o que se coloca na IA").
5. **Sondagens** (follow-ups) curtas para cada pergunta, a usar só se a resposta for vaga.
6. **Fechamento que abre a porta**: pedir permissão para enviar o resultado consolidado da pesquisa. Isso legitima o contato posterior.

O roteiro-base com 10 perguntas e sondagens está em `references/roteiro-base.md`. Adapte ao briefing; não ultrapasse 12 perguntas.

## 3. Entregável 1 — roteiro em Word

Gere o .docx a partir de um JSON (mesma estrutura de `examples/roteiro_exemplo.json`):

```bash
python scripts/build_interview_docx.py examples/roteiro_exemplo.json --out output/roteiro_entrevista_rh.docx
```

O documento traz: título, objetivo (versão para o entrevistador), instruções de condução, termo de consentimento curto, blocos com perguntas numeradas, sondagens em itálico, espaço para anotações e fechamento.

Se o formato for formulário online, converta cada pergunta aberta em uma pergunta + campo de texto e transforme 2 ou 3 delas em múltipla escolha (porte, ferramentas usadas, quem decide).

## 4. Entregável 2 — síntese das entrevistas

Quando o usuário trouxer anotações ou transcrições:

1. Anonimize: troque nomes de pessoas e empresas por "Entrevistado 1", "Empresa de varejo, ~500 pessoas".
2. Codifique cada resposta nas categorias de `references/sintese-template.md` (maturidade de uso de IA, riscos percebidos, treinamento existente, decisor, orçamento, perfil comprador/parceiro).
3. Conte frequências **em código** (não estime de cabeça) quando houver mais de 5 entrevistas.
4. Entregue: padrões principais com citações curtas, mapa de oportunidades (treinamento, mentoria, parceria, conteúdo), lista de contatos para retorno com o motivo, e lacunas que pedem novas entrevistas.

## 5. Ética e privacidade

- Peça consentimento para anotar/gravar e diga como os dados serão usados.
- Não colete dados pessoais além do necessário (cargo e porte bastam).
- Não use as respostas para fins diferentes dos informados ao entrevistado.
- Na síntese compartilhada, nunca identifique pessoa ou empresa sem autorização.
