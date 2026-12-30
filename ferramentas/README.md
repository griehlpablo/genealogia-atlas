# Ferramentas locais opcionais

Não precisa instalar para usar o repositório como referência para uma IA. Se já tiver Python 3, pode executar o utilitário sem dependências, sem credenciais e sem conexão de rede. Ele só lê os dados que você fornece e imprime JSON.

1. Baixe o diretório ferramentas.
2. Abra o terminal nessa pasta.
3. Gere sugestões de consultas, por exemplo:

    python atlas.py consultas --nome "Jan Kowalski" --variante "Joannes Kowalski" --local "Lviv" --ano 1900

4. Compare candidatos em um CSV com colunas nome,pai,mae,conjuge,local,ano (opcionalmente adicione fonte, url e outras colunas):

    python atlas.py triagem exemplo.csv --nome "Jan Kowalski" --pai "Piotr" --ano 1820

A ordenação usa concordâncias textuais e divergências; não é probabilidade, não é uma confirmação de identidade, não faz OCR, não abre os links e não baixa documentos. Revise o original. O ano usa tolerância de dois anos apenas como critério exploratório. As variantes de nomes devem ser informadas pelo pesquisador. Não publique CSVs reais: guarde-os fora do repositório.

Testes: python -m unittest -v test_atlas.py
