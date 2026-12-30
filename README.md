# Genealogia Atlas

Kit de pesquisa genealógica orientado a agentes de IA, com foco inicial em Brasil, Polônia, Ucrânia e antiga Galícia. Não exige instalação para usar com ChatGPT, Claude, Gemini ou outro assistente capaz de ler o GitHub e pesquisar na web.

## Comece por aqui

Envie a uma IA o link deste repositório e este pedido:

> Leia o README.md, AGENTS.md, fontes/CATALOGO.md e metodos/PESQUISA.md do Genealogia Atlas. Use os métodos e fontes adequados para investigar a pessoa ou família que vou indicar. Pesquise documentos originais, compare variantes de nomes e localidades, descarte homônimos, cite links diretos e referências arquivísticas. Registre resultados negativos e bloqueios separadamente. Não invente registros nem modifique árvores sem autorização. Entregue uma tabela de evidências e próximos passos.

1. [AGENTS.md](AGENTS.md) — instruções para agentes.
2. [Método de investigação](metodos/PESQUISA.md) — estratégia, paleografia, migração e conflitos.
3. [Catálogo de fontes](fontes/CATALOGO.md) — arquivos, índices, jornais e acervos.
4. [Modelo de evidências](modelos/evidencias.csv) e [esquema JSON](modelos/evidencia.schema.json).
5. [Ferramentas opcionais](ferramentas/README.md) — normalização, consulta e triagem de registros locais.
6. [Projetos relacionados](fontes/PROJETOS.md).

## O que este projeto é (e não é)

É uma biblioteca de referência e ferramentas auxiliares, não um banco contendo todas as famílias do mundo. A IA precisa de acesso próprio à web ou ao material fornecido. Os arquivos históricos podem exigir login, autorização ou consulta manual. Nenhum acesso é concedido por este link. O código opcional pode ajudar a organizar candidatos e não pesquisa automaticamente arquivos remotos.

## Privacidade

Este repositório é público: mantenha árvores privadas, dados pessoais de vivos, documentos restritos, credenciais e resultados familiares fora do Git. Use cópias locais privadas para os dados reais. Nunca publique documentos sem autorização ou licença adequada.

## Estado

Versão inicial, 0.1: métodos, catálogo inicial, esquema de evidência e utilitário local sem dependências externas. Integrações automáticas com arquivos são uma etapa futura; não anunciamos cobertura exaustiva.
