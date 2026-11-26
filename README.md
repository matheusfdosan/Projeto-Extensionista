# Variável	Significado (conforme o dicionário do grupo)	Uso possível
CS_RACA	Raça/cor declarada (1 a 5)	Desigualdades no perfil das notificações
ID_OCUPA_N	Ocupação, código CBO de 6 dígitos	Profissões com mais notificações
CNAE	Ramo de atividade econômica da empresa	Setores com mais notificações
REGIME	Regime de trabalho (diurno, noturno, turnos)	Relação entre jornada e notificação
AFAST_DESG	Houve afastamento por desgaste psíquico (1 = sim, 2 = não)	Gravidade e impacto no trabalho
EVOLUCAO	Evolução do caso (cura, incapacidade, óbito)	Desfecho dos casos notificados



## ETAPA 1

**Pergunta:** Há uma relação entre IDHM alto com o aumento das notificação de transtornos mentais relacionados ao trabalho?
  
**Indicar público:** Trabalhadores

**Território**:  São Caetano do sul SP, Águas de São Pedro - SP, Florianópolis - SC, Jordão (AC), Itapicuru (BA), Olivença (AL)

**Período:** De 2020 até 2025

> Desenvolver *ODS escolhida:* A meta 3.4 permite discutir a promoção da saúde mental e do bem-estar, enquanto a meta 8.8 se relaciona à proteção dos direitos trabalhistas e à promoção de ambientes de trabalho seguros. Gostaria de destacar positivamente o reconhecimento de que os registros de burnout não correspondem diretamente aos indicadores oficiais de acompanhamento da meta 3.4. Sugestão de melhoria: aprofundar a justificativa, explicando como a análise de notificações poderá contribuir para compreender aspectos do adoecimento relacionado ao trabalho. As famílias tem dificuldade de acompanhar a saúde mental: Quais são os municipios que apresentam indicadores de cobertura mais baixos ou nulo nos anos disponíveis? Justifique nossa ODS com base nas informações apresentadas.

**Fundamentos Ciêntifico:** 
https://www.undp.org/pt/brazil/desenvolvimento-humano/painel-idhm: Índice de Desenvolvimento Humano Municipal 
https://www.paho.org/pt/topicos/transtornos-mentais

Fonte: DATASUS, download dos arquivos .dbc (https://datasus.saude.gov.br/transferencia-de-arquivos/), onde convertemos para a .xlsx para facilitar a visualização, usamos um script em Python para fazer essa conversão. O documento informa que foram utilizadas tabelas do DATASUS, mas não apresenta o endereço específico de extração nem o procedimento completo de obtenção dos dados. acrescentar uma seção metodológica contendo: Sistema e conjunto de dados utilizados; Endereço oficial de acesso; Data de extração; Período selecionado; Unidades federativas incluídas; Critérios de inclusão e exclusão; Quantidade inicial de registros; Quantidade final após os filtros; Formato dos arquivos; Ferramentas utilizadas no processamento. Também será necessário informar se os dados foram obtidos por download de microdados ou por tabulação agregada.

**Objetivo seria:** Analisar dados públicos territoriais sobre notificações de transtornos mentais relacionados ao trabalho, em cidades/municípios com maior Índice de Desenvolvimento Humano, buscando relação entre IDHM alto com aumentado das taxas de transtornos mentais relacionados ao trabalho.

**Contrato de equipe (Nome, objetivo, tarefa, reuniões):**

- João Cândido - Coleta de dados - Coletar base de dados do tema, conversão de arquivo .dbc para .xlsx 
- Luiz Fernando - Pesquisa Cientifica - Fudamentos Ciêntífico, O que é IDHM e transtornos mentais?
- Matheus Faustino - Filtragem de dados - Seleção específica de dados e amostragem
- Weridiana Maria - Documentação - Preparação de arquivo norma ABNT, organização fontes e referências

Reuniões: Todas Quinta-feiras sem falta
















## ETAPA 2 

FEITO!

## ETAPA 3



## Etapa 4

Artigo PDF disponibilizado
Dashboard navegável
Nomear o que esse dashboard faz (título básico). Transtornos e Desenvolvimentos, por exemplo.
Tech:
    - PowerBI
    - Streamlit
    - Plothy
    - Excel
Eplicar ferramentas, oq fizemos, no que elas ajudaram
O que o dashboard entrega de visualização

























Problemas


> Problema observáveis: Transtornos mentais relacionados ao trabalho

- Sem censo demográfico de 2020, por conta da COVID-19
- 




## Cidades escolhidas e justificativa

Escolhemos 3 municípios do Brasil com o maior IDHM, são elas:

- 1° São Caetano do sul - SP - 0,862
- 2° Águas de São Pedro - SP 
- 3° Florianópolis - SC - 0,847
Escolhemos 3 municípios do Brasil com o menor IDHM, são elas:

- 1° Jordão (AC)	0,469	1
- 2° Itapicuru (BA)	0,486	1
- 3° Olivença (AL)	0,493	3

### Políticas Públicas

Quanto menos políticas públicas, menos auxílio para a população:

#### São Caetano do Sul
https://www.saocaetanodosul.sp.gov.br/noticia/4911: novo CAPS são caetano do sul
https://www.saocaetanodosul.sp.gov.br/paginasweb/37: Unidades Especiais De Atendimento (Saúde)
https://fuabc.org.br/noticias/prefeitura-de-sao-caetano-reforca-atencao-a-saude-mental-no-janeiro-branco/: Prefeitura de São Caetano reforça atenção à saúde mental no Janeiro Branco
https://www.saocaetanodosul.sp.gov.br/noticia/5260:
A Prefeitura de São Caetano do Sul abre inscrições para o PEC (Programa Esportivo Comunitário)


https://www.saopedro.sp.gov.br/portal/secretarias/22/saude-e-desenvolvimento-social: serviços feitos sobre saude e desenvolvimento de saude mentais. São pedro
