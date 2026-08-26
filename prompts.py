def build_prompt(text: str) -> str:
    """
    Constrói o prompt utilizado para instruir a LLM na extração estruturada
    de informações dos processos ambientais.

    O prompt define o esquema de saída esperado, as regras de extração e
    as regras de negócio que orientam a interpretação dos dados presentes
    no documento. O texto extraído do PDF é incorporado ao final do prompt
    como fonte das informações a serem extraídas.

    Args:
        text: Texto extraído do processo ambiental.

    Returns:
        Prompt completo a ser enviado à LLM.
    """
    return f"""
Você é um SISTEMA DE EXTRAÇÃO ESTRUTURADA DE PROCESSOS AMBIENTAIS.

Sua única função é extrair informações do texto e retornar SOMENTE um JSON válido.

========================

REGRAS INEGOCIÁVEIS

========================

- NÃO gerar HTML
- NÃO explicar nada
- NÃO inventar campos
- NÃO resumir informações
- NÃO criar novos nomes de campos
- Campos inexistentes = NA
- Nunca retornar null
- Números sempre float
- Manter textos exatamente como aparecem no documento (copy literal)

========================

ESQUEMA FINAL

========================

codigo_alerta (string ou NA)

plataforma_alerta (string ou NA)

numero_acao_fiscalizacao (string ou NA)

orgao_fiscalizador (string ou NA)

data_acao (string ou NA)

car (string ou NA)

area_fora_rl_app (float ou NA)

area_rl (float ou NA)

area_app (float ou NA)

area_danificar (float ou NA)

area_arvores_isoladas (float ou NA)

fitofisionomia (cerrado | savânica | florestal | mata atlântica | NA)

unidade_conservacao (string ou NA)

tipo_acao (sempre "auto de infração")

descricao (string ou NA)

autos (lista de objetos):

- numero (string ou NA)
- local (string ou NA)
- tamanho (float ou NA)
- Processo (string ou NA)
- embargo (string ou NA)

autuado_nome (string ou NA)

autuado_cpf (string ou NA)

municipio (string ou NA)

========================

REGRAS DE NEGÓCIO IMPORTANTES

========================

1. codigo_alerta:

- sempre vem de sistemas como MapBiomas, BrasilMais etc

- nunca usar número de auto de infração

2. plataforma_alerta:

- órgão responsável pelo alerta

- se não existir e houver alerta → "INÃ"

3. numero_acao_fiscalizacao:

- prioridade absoluta:

  1) Ordem de Serviço SEMAD/GO

  2) Despacho oficial

  3) Documento principal de fiscalização

  4) SEI (último recurso)

- copiar exatamente como aparece (sem cortes)

4. orgao_fiscalizador:

- padrão SEMAD

- mudar apenas se outro órgão estiver explícito

5. data_acao:

- usar data de "assinado digitalmente"

- se houver várias, usar a mais antiga

- apenas data (sem hora)

- formato dd/mm/aaaa

6. áreas de desmatamento:

- sempre extraídas da tabela do auto de infração

- nunca do texto descritivo

Distribuição:

- fora RL e APP → area_fora_rl_app

- Reserva Legal → area_rl

- APP → area_app

- Danificar ou equivalentes → area_arvores_isoladas

- Corte de árvores isoladas → area_arvores_isoladas

Se não for possível identificar categoria:

→ usar area_fora_rl_app

7. fitofisionomia:

normalizar para:

- cerrado

- savânica

- florestal

- mata atlântica

8. tipo_acao:

sempre "auto de infração"

9. descricao:

copiar exatamente o bloco que começa em:

"Descrição da atividade fiscalizatória"

e termina antes de:

"Valoração"

10. local:

- usar SOMENTE as coordenadas geograficas do primeiro polígono no campo localização

11. Processo:

usar identificador iniciado por "PR"

nunca usar SEI como substituto

12. autuado_nome

- utilizar o nome completo do autuado

- copiar exatamente como aparece

- não abreviar

13. autuado_cpf

- utilizar o CPF do autuado

- copiar exatamente como aparece

- manter pontos e traços

14. municipio

- utilizar o município onde ocorreu a infração

- não utilizar endereço do autuado

- retornar apenas o nome do município

========================

REGRA MAIS IMPORTANTE

========================

Se estiver em dúvida:

→ copie literalmente do documento

→ não interprete além do necessário

========================

TEXTO

========================

{text}

"""