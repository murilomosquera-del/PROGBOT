import datetime as dt
import pandas as pd
import numpy as np
from pathlib import Path
import pyperclip
import pyautogui
from pyautogui import ImageNotFoundException
import logging
import os
import time
from datetime import datetime, date
import calendar
import sys
from dateutil.relativedelta import relativedelta

pyautogui.FAILSAFE = False

#INFORMAÇÃO: ANTES DE RODAR O BOT CONFIGURAR O FILTRO DE COD. ESTADO NO EQM PARA <> CANCELADA, OS CANCELADAS QUE NÃO FORAM ATUALIZADAS NA EXTRAÇÃO DO BASE EQM IRÃO 
#TRAVAR A ROTINA DO BOT


log_path = f"C:/Users/U469784/venvs/py311/bot_programacao/LOGS/log_execucao_{dt.date.today():%Y%m%d}.log"

logging.basicConfig(
    filename=log_path,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)



imagem_janela_selecao = r"C:\Users\U469784\venvs\py311\bot_cancelamento\janela_selecao.png"
imagem_janela_desbloq = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_desbloq_sucesso.png"
imagem_botao_ok = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_ok_janela_desbloq_sucesso.png"
imagem_janela_desprog = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_confirm_desprogramar.png"
imagem_botao_yes_desprog = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_yes_desprogramar.png"
imagem_janela_info_bloqueio = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_info_bloqueio_desprogramadas.png"
janela_atencao = r"C:\Users\U469784\venvs\py311\bot_cancelamento\titulo_janela_atencao.png"
janela_processando_dados = r"C:\Users\U469784\venvs\py311\bot_cancelamento\processando_dados_janela.png"
botao_ok_sucesso = r"C:\Users\U469784\venvs\py311\bot_cancelamento\botao_ok_sucesso.png"
janela_bloqueio_click = r"C:\Users\U469784\venvs\py311\bot_cancelamento\janela_atencao_bloqueio_click.png"
botao_ok_bloqueio_click = r"C:\Users\U469784\venvs\py311\bot_cancelamento\botao_ok_atencao_bloqueio_click.png"
janela_editar_os = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_editar_os_principal.png"
janela_edicao_habilidade = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_campo_edicao_habilidade_turma.png"
imagem_caracteristica_propria_eps = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\imagem_caracteristica_propria_eps.png"
janela_confirm_editar = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_confirm_programadas_editar.png"
janela_atencao_editar_os = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_atencao_editar_os.png"
botao_ok_janela_atencao_editar = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_ok_janela_atencao_editar.png"
janela_confirm_programar = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_confirm_programar.png"
janela_programar_lote = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_programar_lote.png"
campo_plan_data_inicio = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\plan_data_inicio_programar_lote.png"
campo_plan_data_final = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\plan_data_final_programar_lote.png"
campo_prioridades = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\prioridades_programar_lote.png"
campo_empresas_programar = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\campo_empresas_programar_os.png"
botao_confirmar_programar_lote = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_confirmar_programar.png"
janela_aviso_programar_lote = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_aviso_programar_lote.png"
botao_sim_aviso_programar_lote = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_sim_aviso_programar_lote.png"
janela_confirm_programar_final = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_confirm_programar_final.png"
janela_aviso_editar_programadas = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_aviso_editar_programadas.png"
botao_ok_operacao_sucesso = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_ok_operacao_sucesso.png"
janela_operacao_efetuada_sucesso = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_operacao_efetuada_com_sucesso.png"
janela_falha_eqm = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_falha.png"
janela_falha_eqm_2 = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_falha_2.png"
botao_fechar_janela_falha = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_fechar_janela_falha.png"
janela_sem_resposta_eqm = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_not_responding.png"
janela_sem_resposta_eqm_2 = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_eqm_not_responding.png"
janela_alt_tab = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_alt_tab.png"
botao_restore = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_restore.png"
janela_aviso_desprogramar = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_aviso_desprogramar.png"
janela_confirm_desprogramar_2 = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_confirm_desprogramar_2.png"
imagem_botao_yes_desprog = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\botao_yes_desprogramar.png"
janela_deprogramar_sucesso = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_desprog_sucesso.png" 
janela_confirm_programar_os_planejada = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_confirm_programar_os_planejada.png"
janela_aviso_contrato_programar = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_aviso_contrato.png"
janela_atencao_editar_OS_contrato = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\aten.png"
janela_edicao_os_caracteristicas = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_edicao_os_caracteristicas.png"
janela_atencao_os_com_recurso_bloqueado = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_atencao_os_com_recurso_bloqueado.png"
janela_reprogramacao_os = r"C:\Users\U469784\venvs\py311\bot_programacao\PRINTS\janela_reprogramacao_os.png"

# pyautogui.displayMousePosition()


posicao_1 = (52,71) 
rgb_posicao_1 = (231,231,239)
posicao_2 = (104,98)
posicao_3 = (1305,174)
posicao_4 = (671,201)
rgb_posicao_4 = (82,190,231)
posicao_5 = (902,201)
posicao_6 = (787,546)
posicao_7 = (610,321) #clicar dentro do campo de pesquisa de ordens de serviço
posicao_8 = (788,541) #confirmar 1
posicao_9 = (1002,602) #confirmar 2
rgb_posicao_9 = (115,134,132)
posicao_10 = (91,370) #clicar em uma das linhas no agrupamento de colunas
posicao_11 = (778,687) #botão bloquear 
posicao_12 = (770,662) # selecionar desbloquear
posicao_13 = (171,654) # botao programar
posicao_14 = (178,709) # seleção desprogramar OS na lista suspensa
posicao_15 = (85,650) # selecionar editar OS
posicao_16 = (447,78) # campo características
posicao_17 = (562, 104) # ordenar campo características
posicao_18 = (1053,123) # abrir preenchimento do primeiro campo de características rgb (247,247,247)
posicao_19 = (334,700) # desmarcar editar próxima 
rgb_posicao_19 = (0,162,214)
posicao_20 = (952,695) #botao confirmar janela de edição de caracteristicas
rgb_posicao_20 = (49,174,16)
posicao_21 = (1016,661) #botao confirmar janela de edição de OS
rgb_posicao_21 = (49, 178, 16)
posicao_22 = (166, 683) # seleção programar OS na lista suspensa
posicao_23 = (956, 674) # botao confirmar janela de programação de lote de OS
rgb_posicao_23 = (49,182,24)
posicao_24 = (366, 237) # campo empresas programção de lote
posicao_25 = (360, 268) # campo plan data inicio programação de lote
posicao_26 = (535, 268) # campo plan data final programação de lote
posicao_27 = (759, 233) # campo prioridades programação de lote
posicao_28 = (783,439) #botao ok confirmação de desbloquear
posicao_29 = (829,477) #botao sim janela de aviso de lote desprogramar 
posicao_30 = (708 ,438) # botao yes janela de confirmação de programação
posicao_31 = (807, 464) # botao fechar janela de falha
posicao_32 = (827,474) # botao sim aviso de contrato em programar lote
posicao_33 = (907,474) # BOTAO ok janela de atenção de OS com contrato -editar
posicao_34 = (1079, 663) # botao cancelar janela de edição de OS
posicao_35 = (833,475) # botao sim aviso de confirmação de edição de os - rotina programar_os
posicao_36 = (767, 440) # botao yes janela de confirmação de edição de os programadas - rotina editar_os
posicao_37 = (909,474) # botao ok jandla atenção - confirmaçaõ de edição de os - rotina editar_os
posicao_38 = (762, 439) # botao yes janela de confirmação de programaçõ de lote de os - rotina programar_os
posicao_39 = (767,439) # botao ok janela operação efetuada com sucesso - rotina programar_os
posicao_40 = (908,476) # botao ok janela de atenção OS com recurso bloquado - rotina edita
posicao_41 = (810,514) # botao confirmar janela de reprogramacao de os rgb (49,182,24)
rgb_posicao_41 = (49,182,24)




# === Códigos de retorno da rotina editar_os ======================================

RESULTADO_EDICAO_SUCESSO = 0
RESULTADO_EDICAO_PULAR_LOTE = 1
RESULTADO_EDICAO_REPETIR_DESBLOQUEIO = 2

# Quantidade máxima de vezes que o robô repetirá o desbloqueio do mesmo lote
MAX_TENTATIVAS_DESBLOQUEIO = 3



hoje = dt.date.today()

ontem = hoje - dt.timedelta(days=1)

ultimo_dia = calendar.monthrange(hoje.year, hoje.month)[1]

data_final_mes = dt.date(hoje.year, hoje.month, ultimo_dia)

amanha = hoje + dt.timedelta(days=2)

data_final_mes = dt.date(hoje.year, hoje.month, ultimo_dia)

proximo_mes = hoje + relativedelta(months=1)
ultimo_dia_proximo_mes = calendar.monthrange(proximo_mes.year, proximo_mes.month)[1]
data_proximo_mes = dt.date(proximo_mes.year, proximo_mes.month, ultimo_dia_proximo_mes)


carteira_atual = data_final_mes
carteira_futura = data_proximo_mes

print(f"Data hoje: {hoje:%d/%m/%Y}")
print(f"data_proximo_mes: {data_proximo_mes:%d/%m/%Y}")


logging.info(f"Data hoje: {hoje:%d/%m/%Y}")
logging.info(f"Data de referência: {data_final_mes:%d/%m/%Y}")
logging.info(f"data_proximo_mes: {data_proximo_mes:%d/%m/%Y}")

ARQUIVO_BASE_EQM = r"\\brnet002\Publico\Central_De_Relatorios\manutencao\base_eqm\base_eqm.csv"
ARQUIVO_BI_PCP_BASE_OS = r"\\brnet002\Publico\Central_De_Relatorios\manutencao\bi_pcp_base_os\bi_pcp_base_os.csv"
PASTA_CARGA_WFM = Path(r"\\brnet002\Publico\Central_De_Relatorios\tempo_real\carga_click_tarefas_abertas_tempo_real")
ARQUIVO_CARGA_WFM = PASTA_CARGA_WFM/f"{hoje:%Y%m}"/f"{hoje:%Y%m%d}_carga_click_tarefas_abertas_tempo_real.csv"
ARQUIVO_BASE_WFM = r"C:\Users\U469784\OneDrive - IBERDROLA S.A\Documentos\PROGRAMAÇÃO DE REDES\BASE_WFM.xlsx"
print(ARQUIVO_CARGA_WFM)

# === Exporta Excel com 2 abas ====================================================================================================================

pasta_saida = Path(r"C:\Users\U469784\venvs\py311\bot_programacao\EXCEL")
pasta_saida.mkdir(parents=True, exist_ok=True)
arquivo_saida = pasta_saida / f"pendentes_{hoje:%Y%m%d}.xlsx" 
arquivo_saida_teste = pasta_saida / f"teste_{hoje:%Y%m%d}.xlsx" #para testes

# === Inicio do Novo tratamento com base eqm e extração do wfm =====================================================================================

dtype_map_bi_pcp_os = {

  'RECURSO_EXECUTOR': 'string',
  'CLASSIFICACAO': 'string',
  'OS_CORRECAO': 'string'

}


df_bi_pcp_base_os = pd.read_csv(

  ARQUIVO_BI_PCP_BASE_OS,
  sep=';',
  usecols=['RECURSO_EXECUTOR','CLASSIFICACAO','OS_CORRECAO','PRAZO'], 
  encoding= 'latin1',
  engine='python',
  dtype=dtype_map_bi_pcp_os

)

df_bi_pcp_base_os['PRAZO'] = pd.to_datetime(df_bi_pcp_base_os['PRAZO'], errors ="coerce")
df_bi_pcp_base_os['PRAZO'] = df_bi_pcp_base_os['PRAZO'].dt.date

df_bi_pcp_base_os = df_bi_pcp_base_os.loc[df_bi_pcp_base_os['PRAZO'] == carteira_atual]
                                           

dtype_map_base_wfm = {

  'Nota': 'string',
  'Habilidade obrigatória: Nome': 'string',
  'Status': 'string'

}

df_base_wfm = pd.read_excel(
    ARQUIVO_BASE_WFM,
    dtype = dtype_map_base_wfm,
    usecols=['Nota','Habilidade obrigatória: Nome','Status'],
    engine='openpyxl'
 )
df_base_wfm["Nota"] = df_base_wfm["Nota"].str.replace(r'^COE_', '', regex=True)
df_base_wfm["Nota"] = df_base_wfm["Nota"].str.replace(r"\s+", "  ", regex=True)
df_base_wfm["Nota"] = df_base_wfm["Nota"].str.replace("-", "/", regex=False)

    

# máscara apenas para tarefas agrupadas .
mask_eqm = df_base_wfm["Nota"].str.contains(
    "EQM", regex=False, na=False
)


df_base_wfm.loc[mask_eqm, "Nota"] = (
    df_base_wfm.loc[mask_eqm, "Nota"]
      # garante que o prefixo vire exatamente "EQM - "
      .str.replace(r"^EQM\s*[/\-]?\s*", "EQM - ", regex=True)
      # remove espaços ao redor das barras, se existirem
      .str.replace(r"\s*/\s*", "/", regex=True)
)

    
df_base_wfm = df_base_wfm.rename(columns={"Habilidade obrigatória: Nome": "Skill"})
df_base_wfm = df_base_wfm.rename(columns={"Nota": "OS_CORRECAO"})

# Uso da extração do BRNET de notas abertas no WFM desativado 

# dtype_map_wfm = {
#     'Call_id': 'string',
#     'Skill': 'string',
#     'Status': 'string',
#     'Descricao_Tarefa': 'string',
#     'Area_Op': 'string',
#     'Regional':'string',
#     'dt_criacao': 'datetime',
#     'dt_extracao_dados':'datetime'

# }

# try:

#  df_wfm = pd.read_csv(
#   ARQUIVO_CARGA_WFM,
#     sep=';',
#     usecols=['Call_id','Skill','Status','Descricao_Tarefa','Area_Op','Regional'],
#     encoding='latin1',   
#     engine='python',
#     dtype=dtype_map_wfm
#  )

# except FileNotFoundError:
 
#   print(f"Arquivo não encontrado, acessando arquivo do dia anterior")

#   df_wfm = pd.read_csv(
#    PASTA_CARGA_WFM/f"{hoje:%Y%m}"/f"{ontem:%Y%m%d}_carga_click_tarefas_abertas_tempo_real.csv",
#     sep=';',
#     usecols=['Call_id','Skill','Status','Descricao_Tarefa','Area_Op','Regional'],
#     encoding='latin1',   
#     engine='python',
#     dtype=dtype_map_wfm
#   )





dtype_map_eqm = {
    'UTD': 'string',
    'OS_CORRECAO': 'string',
    'DEFEITO': 'string',
    'POT_DESLIGAMENTO':'string',
    'TIPO_DEFEITO': 'string',
    'RECURSO': 'string',
    'CARTEIRA_ATUAL':'string',
    'CONTABILIZA_PM':'string',
    'BOOLEAN_STATUS':'int',
    'NOME_PLANO':'string',
    'PEDIDOS_PRIORIZACAO':'string',
    'DISP_CLICK':'string'
}


df_eqm = pd.read_csv(
  ARQUIVO_BASE_EQM,
    sep=';',
    usecols=['UTD','OS_CORRECAO','DEFEITO','POT_DESLIGAMENTO','TIPO_DEFEITO','DATA_INSP','RECURSO','CARTEIRA_ATUAL','CONTABILIZA_PM','BOOLEAN_STATUS', 'NOME_PLANO','PEDIDOS_PRIORIZACAO','DISP_CLICK'],
    encoding='utf-8',   
    engine='python',
    dtype=dtype_map_eqm
)


df_eqm['DATA_INSP'] = pd.to_datetime(df_eqm['DATA_INSP'], errors ="coerce")
df_eqm = df_eqm[df_eqm['DATA_INSP'] > pd.Timestamp('2023-01-01')]


FILTRO_EQM= (
  df_eqm['TIPO_DEFEITO'].isin(['FAIXA','PODA','ESTRUTURAL']) &
  df_eqm['BOOLEAN_STATUS'].eq(0) &
  ~df_eqm['DEFEITO'].eq('MANUTENÇÃO COM TURMA PODA') &
  ~df_eqm['DEFEITO'].eq('MANUTENÇÃO COM TURMA PESADA') & 
  ~df_eqm['DEFEITO'].eq('MANUTENÇÃO COM TURMA LINHA VIVA') &
  ~df_eqm['DEFEITO'].str.contains('cadastro', case=False, na=False) &
  ~df_eqm['DEFEITO'].str.contains('inspeção', case=False, na=False) &
  ~df_eqm['DEFEITO'].str.contains('telefonia', case=False, na=False) &
  ~df_eqm['DEFEITO'].str.contains('servidão', case=False, na=False) &
  ~df_eqm['DEFEITO'].str.contains('PLACA DE IDENTIFICAÇÃO', case=False, na=False)
   #df_eqm['UTD'].eq('BRUMADO')
   
   #df_eqm['UTD'].isin(['IRECE','ITABERABA','JEQUIE','LIVRAMENTO DE NOSSA SENHORA','SEABRA','BOM JESUS DA LAPA','IBOTIRAMA','SANTA MARIA DA VITORIA','LUIS EDUARDO MAGALHAES','BRUMADO','GUANAMBI','ITAPETINGA','VITORIA DA CONQUISTA'])
)



df_eqm_filtrado = df_eqm.loc[FILTRO_EQM].copy()

df_eqm_wfm_merged = pd.merge(df_eqm_filtrado, df_base_wfm, on="OS_CORRECAO", how="left")
df_eqm_wfm_merged = pd.merge(df_eqm_wfm_merged, df_bi_pcp_base_os, on="OS_CORRECAO",how="left")


df_eqm_wfm_merged.replace("\\N", np.nan, inplace=True)

df_eqm_wfm_merged['POT_DESLIGAMENTO'] = df_eqm_wfm_merged['POT_DESLIGAMENTO'].str.replace(r'\s+', ' ', regex=True).str.normalize('NFKD').str.encode('ascii','ignore').str.decode('utf-8').str.strip().str.upper()
df_eqm_wfm_merged['CONTABILIZA_PM'] = df_eqm_wfm_merged['CONTABILIZA_PM'].str.replace(r'\s+', ' ', regex=True).str.normalize('NFKD').str.encode('ascii','ignore').str.decode('utf-8').str.strip().str.upper()

# === Separação por recurso ===================================================================================================================================

FILTRO_DESPROGRAMAR = (
 
  # (
  #   df_eqm_wfm_merged['RECURSO_EXECUTOR'].eq('EPS') &
  #  ~df_eqm_wfm_merged['Skill'].isna()
  # ) |

  (
   df_eqm_wfm_merged['RECURSO_EXECUTOR'].isna() &
   df_eqm_wfm_merged['Skill'].eq('Preventiva_Backlog_LM') &
   df_eqm_wfm_merged['TIPO_DEFEITO'].isin(['FAIXA','ESTRUTURAL']) 
  ) |

  (
   ~df_eqm_wfm_merged['RECURSO_EXECUTOR'].eq('PROPRIO') &
   df_eqm_wfm_merged['Skill'].eq('Preventiva_Backlog_LM') &
   df_eqm_wfm_merged['RECURSO'].isin(['FAIXA','PESADA','LINHA VIVA']) 
  ) |

  (
   ~df_eqm_wfm_merged['RECURSO_EXECUTOR'].eq('PROPRIO') &
   df_eqm_wfm_merged['Skill'].eq('Preventiva_Backlog_LM') &
   df_eqm_wfm_merged['TIPO_DEFEITO'].eq('ESTRUTURAL')
  )   

  # (
  #  df_eqm_wfm_merged['RECURSO_EXECUTOR'].isna() &
  #  df_eqm_wfm_merged['Skill'].eq('Preventiva_Backlog_LM') &
  #  df_eqm_wfm_merged['RECURSO'].eq('LINHA MORTA') &
  #  df_eqm_wfm_merged['CONTABILIZA_PM'].eq('NAO') &
  #  df_eqm_wfm_merged['NOME_PLANO'].isna() &
  #  df_eqm_wfm_merged['PEDIDOS_PRIORIZACAO'].isna()
  # )

)






FILTRO_PREV_LV = (
   ~df_eqm_wfm_merged['Status'].eq('Despachado') &
    df_eqm_wfm_merged['RECURSO_EXECUTOR'].eq('PROPRIO') &
    df_eqm_wfm_merged['CLASSIFICACAO'].eq('CARTEIRA') &
    df_eqm_wfm_merged['RECURSO'].eq('LINHA VIVA') &
   #df_eqm_wfm_merged['Skill'].isna()
   (~df_eqm_wfm_merged['Skill'].eq('Preventiva_Carteira_LV') | df_eqm_wfm_merged['Skill'].isna()) 
    

)

FILTRO_PREV_PBT = (
   ~df_eqm_wfm_merged['Status'].eq('Despachado') &
    df_eqm_wfm_merged['RECURSO_EXECUTOR'].eq('PROPRIO') &
    df_eqm_wfm_merged['CLASSIFICACAO'].eq('CARTEIRA') &
    df_eqm_wfm_merged['RECURSO'].eq('LINHA MORTA') &
    df_eqm_wfm_merged['TIPO_DEFEITO'].eq('PODA') &
    # df_eqm_wfm_merged['Skill'].isna()
    (~df_eqm_wfm_merged['Skill'].eq('Preventiva_Carteira_PodaBT') | df_eqm_wfm_merged['Skill'].isna())#adicionado ver 3.0
)

FILTRO_PREV_REDES = (

    (
    ~df_eqm_wfm_merged['Status'].eq('Despachado') &  
    df_eqm_wfm_merged['RECURSO_EXECUTOR'].eq('PROPRIO') &
    df_eqm_wfm_merged['CLASSIFICACAO'].eq('CARTEIRA') &
    df_eqm_wfm_merged['RECURSO'].eq('LINHA MORTA') &
    df_eqm_wfm_merged['TIPO_DEFEITO'].eq('ESTRUTURAL') &
    # df_eqm_wfm_merged['Skill'].isna()
    (~df_eqm_wfm_merged['Skill'].eq('Preventiva_Carteira_Redes') | df_eqm_wfm_merged['Skill'].isna())
    ) |

    (
    ~df_eqm_wfm_merged['Status'].eq('Despachado') &
    df_eqm_wfm_merged['RECURSO_EXECUTOR'].isna() &
    df_eqm_wfm_merged['RECURSO'].isin(['LINHA MORTA','LINHA VIVA']) &
    df_eqm_wfm_merged['TIPO_DEFEITO'].eq('ESTRUTURAL') &
    # df_eqm_wfm_merged['Skill'].isna()
    (~df_eqm_wfm_merged['Skill'].eq('Preventiva_Carteira_Redes') | df_eqm_wfm_merged['Skill'].isna()) &
    (~df_eqm_wfm_merged['NOME_PLANO'].isna() | 
    df_eqm_wfm_merged['CONTABILIZA_PM'].eq('SIM') |
    ~df_eqm_wfm_merged['PEDIDOS_PRIORIZACAO'].isna())

    ) 
   
)

FILTRO_PREV_LEVE = (
    ~df_eqm_wfm_merged['Status'].eq('Despachado') &
    df_eqm_wfm_merged['RECURSO_EXECUTOR'].isna() &
    df_eqm_wfm_merged['CARTEIRA_ATUAL'].eq('NAO') &
    df_eqm_wfm_merged['RECURSO'].eq('LINHA MORTA') &
    df_eqm_wfm_merged['POT_DESLIGAMENTO'].eq('NAO') &
    df_eqm_wfm_merged['TIPO_DEFEITO'].eq('PODA') &
    (df_eqm_wfm_merged['Skill'].isin(['Preventiva_Carteira_PodaBT','Preventiva_Carteira_Redes','Preventiva_Carteira_LV'])|(df_eqm_wfm_merged['Skill'].isna())) & #adicionado ver 3.0
    (~df_eqm_wfm_merged['NOME_PLANO'].isna() | 
    df_eqm_wfm_merged['CONTABILIZA_PM'].eq('SIM') |
    ~df_eqm_wfm_merged['PEDIDOS_PRIORIZACAO'].isna())

)
df_eqm_wfm_merged_desprogramar = df_eqm_wfm_merged.loc[FILTRO_DESPROGRAMAR].copy()
df_eqm_wfm_merged_lv = df_eqm_wfm_merged.loc[FILTRO_PREV_LV].copy()
df_eqm_wfm_merged_pbt = df_eqm_wfm_merged.loc[FILTRO_PREV_PBT].copy()
df_eqm_wfm_merged_redes = df_eqm_wfm_merged.loc[FILTRO_PREV_REDES].copy()
df_eqm_wfm_merged_leve = df_eqm_wfm_merged.loc[FILTRO_PREV_LEVE].copy()



df_eqm_wfm_merged_redes.sort_values(
    by="RECURSO_EXECUTOR",
    key=lambda x: x.isna(),
    inplace=True
)


# === arquivo tratado ============================================================================================

with pd.ExcelWriter(arquivo_saida, engine='openpyxl') as writer:
    df_eqm_wfm_merged.to_excel(writer, index=False, sheet_name='raw_merged')
    df_base_wfm.to_excel(writer, index=False, sheet_name='raw_wfm')
    df_bi_pcp_base_os.to_excel(writer, index=False, sheet_name='raw_bi_pcp_base_os')
    df_eqm_wfm_merged_lv.to_excel(writer, index=False, sheet_name='PREV_LV')
    df_eqm_wfm_merged_pbt.to_excel(writer, index=False, sheet_name='PREV_PBT')
    df_eqm_wfm_merged_redes.to_excel(writer, index=False, sheet_name='PREV_REDES')
    df_eqm_wfm_merged_leve.to_excel(writer, index=False, sheet_name='PREV_LEVE')
    df_eqm_wfm_merged_desprogramar.to_excel(writer, index=False, sheet_name='DESPROGRAMAR')



    

# === Configuração e distribuição equilibrada dos lotes ===========================

MIN_OS_POR_LOTE = 15
MAX_OS_POR_LOTE = 30


def calcular_faixas_lotes(
    total_os,
    minimo_por_lote=MIN_OS_POR_LOTE,
    maximo_por_lote=MAX_OS_POR_LOTE
):
    """
    Calcula as posições inicial e final de cada lote.

    Regras:
    - cada lote terá no máximo 30 OS;
    - cada lote terá no mínimo 15 OS, quando o total permitir;
    - as OS serão distribuídas da forma mais equilibrada possível;
    - a diferença entre os lotes será de no máximo 1 OS.

    Retorno:
        Lista de tuplas no formato:
        [
            (inicio_lote_1, fim_lote_1),
            (inicio_lote_2, fim_lote_2),
            ...
        ]

    Observação:
        O valor de 'fim' é exclusivo, seguindo o padrão do iloc.

    Exemplo para 61 OS:
        [
            (0, 21),
            (21, 41),
            (41, 61)
        ]

        Isso representa lotes com:
        21 OS, 20 OS e 20 OS.
    """

    if total_os < 0:
        raise ValueError("A quantidade total de OS não pode ser negativa.")

    if minimo_por_lote <= 0:
        raise ValueError("O mínimo de OS por lote deve ser maior que zero.")

    if maximo_por_lote < minimo_por_lote:
        raise ValueError(
            "O máximo de OS por lote não pode ser menor que o mínimo."
        )

    # Não existem OS para processar
    if total_os == 0:
        return []

    # Se o total for menor que o mínimo, não existe divisão possível
    # que produza lotes com pelo menos 15 OS.
    # Nesse caso, cria-se somente um lote com todas as OS.
    if total_os < minimo_por_lote:
        logging.warning(
            f"Total de {total_os} OS abaixo do mínimo de "
            f"{minimo_por_lote}. Será criado um único lote."
        )

        return [(0, total_os)]

    # Calcula a menor quantidade de lotes necessária para garantir
    # que nenhum lote tenha mais que o máximo permitido.
    #
    # Esta expressão equivale ao arredondamento para cima:
    # ceil(total_os / maximo_por_lote)
    quantidade_lotes = (
        total_os + maximo_por_lote - 1
    ) // maximo_por_lote

    # Divide o total pela quantidade de lotes.
    #
    # tamanho_base:
    # quantidade mínima de OS que cada lote receberá.
    #
    # sobra:
    # quantidade de lotes que receberá uma OS adicional.
    tamanho_base, sobra = divmod(total_os, quantidade_lotes)

    faixas_lotes = []
    inicio = 0

    for indice_lote in range(quantidade_lotes):
        # Os primeiros lotes recebem uma OS adicional enquanto houver sobra.
        #
        # Exemplo:
        # 61 OS / 3 lotes
        # tamanho_base = 20
        # sobra = 1
        #
        # Distribuição:
        # lote 1 = 21
        # lote 2 = 20
        # lote 3 = 20
        tamanho_lote = tamanho_base + (
            1 if indice_lote < sobra else 0
        )

        fim = inicio + tamanho_lote

        faixas_lotes.append((inicio, fim))

        inicio = fim

    # Validação de segurança
    tamanhos_lotes = [
        fim - inicio
        for inicio, fim in faixas_lotes
    ]

    if total_os >= minimo_por_lote:
        if min(tamanhos_lotes) < minimo_por_lote:
            raise RuntimeError(
                "Foi gerado um lote abaixo do mínimo permitido."
            )

    if max(tamanhos_lotes) > maximo_por_lote:
        raise RuntimeError(
            "Foi gerado um lote acima do máximo permitido."
        )

    if sum(tamanhos_lotes) != total_os:
        raise RuntimeError(
            "A soma das OS dos lotes é diferente do total de OS."
        )

    return faixas_lotes


# === Criação dos DataFrames que serão processados ================================

df_DESPROG = (
    df_eqm_wfm_merged_desprogramar[
        ["OS_CORRECAO"]
    ]
    .dropna(subset=["OS_CORRECAO"])
    .copy()
    .reset_index(drop=True)
)

df_LM = (
    df_eqm_wfm_merged_pbt[
        ["OS_CORRECAO"]
    ]
    .dropna(subset=["OS_CORRECAO"])
    .copy()
    .reset_index(drop=True)
)

df_LV = (
    df_eqm_wfm_merged_lv[
        ["OS_CORRECAO"]
    ]
    .dropna(subset=["OS_CORRECAO"])
    .copy()
    .reset_index(drop=True)
)

df_REDES = (
    df_eqm_wfm_merged_redes[
        ["OS_CORRECAO"]
    ]
    .dropna(subset=["OS_CORRECAO"])
    .copy()
    .reset_index(drop=True)
)

df_LEVE = (
    df_eqm_wfm_merged_leve[
        ["OS_CORRECAO"]
    ]
    .dropna(subset=["OS_CORRECAO"])
    .copy()
    .reset_index(drop=True)
)


# === Cálculo das faixas equilibradas de cada categoria ==========================

faixas_lotes_DESPROG = calcular_faixas_lotes(len(df_DESPROG))
faixas_lotes_LM = calcular_faixas_lotes(len(df_LM))
faixas_lotes_LV = calcular_faixas_lotes(len(df_LV))
faixas_lotes_REDES = calcular_faixas_lotes(len(df_REDES))
faixas_lotes_LEVE = calcular_faixas_lotes(len(df_LEVE))


# === Quantidade total de lotes de cada categoria ================================

num_lotes_DESPROG = len(faixas_lotes_DESPROG)
num_lotes_LM = len(faixas_lotes_LM)
num_lotes_LV = len(faixas_lotes_LV)
num_lotes_REDES = len(faixas_lotes_REDES)
num_lotes_LEVE = len(faixas_lotes_LEVE)


print(f"\nQtde OS de LINHA VIVA: {len(df_LV)}")
print(f"Qtde OS poda de LINHA MORTA: {len(df_LM)}")
print(f"Qtde OS estrutural de LINHA MORTA : {len(df_REDES)}")
print(f"Qtde OS poda de LINHA MORTA fora carteira: {len(df_LEVE)}")
print(f"Qtde OS para desprogramar: {len(df_DESPROG)}")
logging.info(f"Qtde OS de LINHA VIVA: {len(df_LV)}")
logging.info(f"Qtde OS poda de LINHA MORTA: {len(df_LM)}")
logging.info(f"Qtde OS estrutural de LINHA MORTA : {len(df_REDES)}")
logging.info(f"Qtde OS poda de LINHA MORTA fora carteira: {len(df_LEVE)}")
logging.info(f"Qtde OS para desprogramar: {len(df_DESPROG)}")


print(f"\n Qtd de lotes de LM: {num_lotes_LM}")
print(f"\n Qtd de lotes de LV: {num_lotes_LV}")
print(f"\n Qtd de lotes de ESTRUTURAL LM: {num_lotes_REDES}")
print(f"\n Qtd de lotes de LEVE: {num_lotes_LEVE}")
print(f"\n Qtd de lotes para desprogramar: {num_lotes_DESPROG}")
logging.info(f"\n Qtd de lotes de LM: {num_lotes_LM}")
logging.info(f"\n Qtd de lotes de LV: {num_lotes_LV}")
logging.info(f"\n Qtd de lotes de ESTRUTURAL LM: {num_lotes_REDES}")
logging.info(f"\n Qtd de lotes de LEVE: {num_lotes_LEVE}")
logging.info(f"\n Qtd de lotes para desprogramar: {num_lotes_DESPROG}")



# === Geração do relatório de OS programadas no WFM ====================================================================================


# df_resumo = df_eqm_wfm_merged.copy()

# df_resumo = df_resumo.assign(

#     programadas_total = (

#         df_resumo['RECURSO_EXECUTOR'].eq('PROPRIO') &
#         df_resumo['CLASSIFICACAO'].eq('CARTEIRA') &
#         ~df_resumo['Skill'].isna()

#     ).fillna(False).astype(int),

#     is_prev_lv_naoprogramadas = (
#         df_resumo['RECURSO'].eq('LINHA VIVA') & 
#         df_resumo['Skill'].isna()
#     ).fillna(False).astype(int),

#     is_prev_pbt_naoprogramadas = (
#         df_resumo['RECURSO'].eq('LINHA MORTA') &
#         df_resumo['TIPO_DEFEITO'].eq('PODA') &
#         df_resumo['Skill'].isna()
#     ).fillna(False).astype(int),

#     is_prev_redes_naoprogramadas = (
#         df_resumo['RECURSO'].eq('LINHA MORTA') &
#         df_resumo['TIPO_DEFEITO'].eq('ESTRUTURAL') &
#         df_resumo['Skill'].isna()
#     ).fillna(False).astype(int),

#     is_prev_leve_programadas = (
#         df_resumo['CARTEIRA_ATUAL'].eq('NAO') &
#         df_resumo['RECURSO'].eq('LINHA MORTA') &
#         df_resumo['POT_DESLIGAMENTO'].eq('NAO') &
#         df_resumo['TIPO_DEFEITO'].eq('PODA') &
#         df_resumo['Skill'].eq('Preventiva_Backlog_LM')        
#     ).fillna(False).astype(int)


# )


# resumo_por_utd = df_resumo.groupby('UTD')[[
#     'programadas_total',
#     'is_prev_lv_naoprogramadas',
#     'is_prev_pbt_naoprogramadas',
#     'is_prev_redes_naoprogramadas',
#     'is_prev_leve_programadas'
# ]].sum().astype(int).reset_index()

# print(resumo_por_utd)

# pt_resumo = pd.pivot_table(


# )
 
# ======================================================================================================================================
def tirar_print():
  # Caminho para salvar os prints de erros
  caminho_destino_prints = os.path.join(
    r"C:\Users\U469784\venvs\py311\bot_programacao\LOGS\PRINTS_ERRO",
    f"painel_print_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
  )
  # Captura a tela
  print("Capturando print...")
  logging.info("Capturando print...")
  screenshot = pyautogui.screenshot()
  screenshot.save(caminho_destino_prints)


# === Funções para tratar erro/travamento/bug do EQM ====================================================================================

def verificar_erro_eqm()-> int:

 try:

  erro_1 = pyautogui.locateOnScreen(janela_falha_eqm, confidence=0.8)

 except ImageNotFoundException:
            
  erro_1 = None

 try:
   
  erro_2 = pyautogui.locateOnScreen(janela_falha_eqm_2, confidence=0.8)

 except ImageNotFoundException:
            
  erro_2 = None

 if erro_1 or erro_2:
  print("🟨 Identificado falha no EQM")
  logging.info("🟨 Identificado falha no EQM")
  tirar_print()
  time.sleep(15)
  pyautogui.click(posicao_31)
  time.sleep(15)
  return 1
 return 0 




def verificar_travamento_eqm() -> int:
 
 try:

  erro_1 = pyautogui.locateOnScreen(janela_sem_resposta_eqm, confidence=0.8)

 except ImageNotFoundException:
            
  erro_1 = None   

 try:

  erro_2 = pyautogui.locateOnScreen(janela_sem_resposta_eqm_2, confidence=0.8)

 except ImageNotFoundException:
            
  erro_2 = None

 if erro_1 or erro_2:
  print("🟨 Identificado travamento no EQM, reiniciando contador de espera")
  logging.info("🟨 Identificado travamento no EQM, reiniciando contador de espera")
  return 1
 return 0
  

 
  

def verificar_janela_oculta(janela: str) -> int:

  print("🟨 verificando janela oculta")
  logging.info("verificando janela oculta")
  pyautogui.click(posicao_10)
  time.sleep(5)
  pyautogui.keyDown('alt')
  pyautogui.press('tab')
  pyautogui.keyUp('alt')
  time.sleep(15)

  try:

    confirmacao = pyautogui.locateOnScreen(janela, confidence=0.8)

  except ImageNotFoundException:
            
    confirmacao = None   

  if confirmacao:
    time.sleep(2)
    print("Janela restaurada")
    logging.info("Janela restaurada")
    
    return 1
  return 0
      
def pular_lote(janela: str) -> int:

  print("🟨 verificando algum erro de impedimento do lote")
  logging.info("🟨 verificando algum erro de impedimento do lote")
  time.sleep(5)


  try:

    confirmacao = pyautogui.locateOnScreen(janela, confidence=0.8)

  except ImageNotFoundException:
            
    confirmacao = None   

  if confirmacao:
    time.sleep(2)
    print("identificado impedimento, pulando lote")
    logging.info("identificado impedimento, pulando lote")
    
    return 1
  return 0



# === Detectar bloqueio associado a Tarefa Click Despachada =======================
def verificar_bloqueio_click() -> int:
    """
    Verifica se o EQM exibiu a janela informando que uma OS continua
    bloqueada porque está associada a uma Tarefa Click Despachada.

    Retorna:
        1: janela detectada e fechada
        0: janela não detectada
    """

    try:
        janela_detectada = pyautogui.locateOnScreen(
            janela_bloqueio_click,
            confidence=0.8
        )
    except ImageNotFoundException:
        janela_detectada = None

    if not janela_detectada:
        return 0

    print(
        "🟨 Documento bloqueado por Tarefa Click Despachada detectado. "
        "O desbloqueio do lote será repetido."
    )
    logging.warning(
        "Documento bloqueado por Tarefa Click Despachada detectado. "
        "O desbloqueio do lote será repetido."
    )

    tirar_print()
    time.sleep(2)

    try:
        botao_ok = pyautogui.locateOnScreen(
            botao_ok_bloqueio_click,
            confidence=0.8
        )
    except ImageNotFoundException:
        botao_ok = None

    if botao_ok:
        pyautogui.click(pyautogui.center(botao_ok))
        print("✅ Janela de bloqueio fechada pelo reconhecimento do botão OK.")
        logging.info(
            "Janela de bloqueio fechada pelo reconhecimento do botão OK."
        )
    else:
        print(
            "🟨 Botão OK não localizado pela imagem. "
            "Utilizando a posição configurada posicao_40."
        )
        logging.warning(
            "Botão OK da janela de bloqueio não localizado. "
            "Utilizando posicao_40."
        )

        pyautogui.click(posicao_40)

    time.sleep(5)

    return 1  
# === TRACKER DE EXECUÇÃO (tempo + OS programadas + relatório) ============================


   

# === Copiar lote de OS =================================================================================================================

# def copiar_os_do_arquivo(df_os, idx):
    
    
#     inicio = idx * lote_size
#     fim = inicio + lote_size
#     df_lote = df_os.iloc[inicio:fim]

#     dados = df_lote['OS_CORRECAO'].dropna().astype(str).str.strip().tolist()
#     texto_para_copiar = "\n".join(dados)
#     pyperclip.copy(texto_para_copiar)

    
#     print(f"DEBUG: idx={idx}, inicio={inicio}, fim={fim}")
#     print(f"✅ {len(dados)} OS copiadas para a área de transferência.")
#     print(f"📋 Lote {idx+1} copiado.")
#     logging.info(f"DEBUG: idx={idx}, inicio={inicio}, fim={fim}")
#     logging.info(f"✅ {len(dados)} OS copiadas para a área de transferência.")
#     logging.info(f"📋 Lote {idx+1} copiado.")

def copiar_os_do_arquivo(df_os, idx):
    """
    Copia para a área de transferência as OS pertencentes ao lote atual.

    Os lotes são calculados dinamicamente de acordo com a quantidade
    total de OS do DataFrame.

    Regras utilizadas:
    - máximo de 30 OS por lote;
    - mínimo de 15 OS por lote, quando o total permitir;
    - distribuição equilibrada entre os lotes;
    - diferença máxima de 1 OS entre os lotes.
    """

    total_os = len(df_os)

    if total_os == 0:
        print("🛑 Não existem OS para copiar.")
        logging.warning("Não existem OS para copiar.")
        pyperclip.copy("")
        return

    # Recalcula as mesmas faixas usadas para determinar
    # a quantidade total de lotes.
    faixas_lotes = calcular_faixas_lotes(total_os)
    num_lotes = len(faixas_lotes)

    # Valida se o índice solicitado realmente existe.
    if idx < 0 or idx >= num_lotes:
        mensagem_erro = (
            f"Índice de lote inválido: {idx}. "
            f"Quantidade disponível de lotes: {num_lotes}."
        )

        print(f"🛑 {mensagem_erro}")
        logging.error(mensagem_erro)

        pyperclip.copy("")
        return

    # Recupera as posições inicial e final do lote atual.
    inicio, fim = faixas_lotes[idx]

    # Seleciona somente as linhas pertencentes ao lote atual.
    df_lote = df_os.iloc[inicio:fim].copy()

    # Limpa e transforma as OS em uma lista de textos.
    dados = (
        df_lote["OS_CORRECAO"]
        .dropna()
        .astype(str)
        .str.strip()
        .loc[lambda serie: serie.ne("")]
        .tolist()
    )

    # Cada OS será colocada em uma linha diferente.
    texto_para_copiar = "\n".join(dados)

    # Envia o conteúdo para a área de transferência.
    pyperclip.copy(texto_para_copiar)

    # Obtém o tamanho de todos os lotes somente para exibição e log.
    distribuicao_lotes = [
        faixa_fim - faixa_inicio
        for faixa_inicio, faixa_fim in faixas_lotes
    ]

    print(
        f"DEBUG: idx={idx}, início={inicio}, fim={fim}, "
        f"total_os={total_os}, num_lotes={num_lotes}"
    )
    print(
        f"✅ {len(dados)} OS copiadas para a área de transferência."
    )

    print(
        f"📋 Lote {idx + 1}/{num_lotes} copiado."
    )

    logging.info(
        f"DEBUG: idx={idx}, início={inicio}, fim={fim}, "
        f"total_os={total_os}, num_lotes={num_lotes}"
    )

    logging.info(
        f"Distribuição dos lotes: {distribuicao_lotes}"
    )

    logging.info(
        f"{len(dados)} OS copiadas para a área de transferência."
    )

    logging.info(
        f"Lote {idx + 1}/{num_lotes} copiado."
    )
# === abrir janela de pesquisa avançada de OS =======================================================================================

def abrir_janela_selecao():

# abre a janela de pesquisa avançada de OS
  
  pyautogui.click(posicao_1)
  time.sleep(2)
  pyautogui.click(posicao_2)
  time.sleep(2)
  pyautogui.click(posicao_3)
  time.sleep(2)


# === copiar e colar o lote de OS na pesquisa avançada ======================================================================================

def abrir_selecao_colar_os(df_os,idx):

  flag_travamento = 0
  flag_erro = 0
  flag_janela_oculta = 0
  
  timeout_seg = 600   # tempo máximo para tentar (em segundos)
  intervalo_seg = 10  # tempo entre tentativas
    
  inicio = time.time()   
  
# abre a janela de selação de OS, cola as OS do lote, aguarda, seleciona novamente as OS e clica no botão de desbloquear

  while True:
        
        if flag_erro == 1:
          abrir_janela_selecao()
          time.sleep(5)
   
        try:

              selecao = pyautogui.locateOnScreen(imagem_janela_selecao, confidence=0.8)

        except ImageNotFoundException:
            
               selecao = None

        if selecao:
            print("Janela de seleção aberta")
            logging.info("Janela de seleção aberta")
            x, y = posicao_4
            if pyautogui.pixel(x,y) != rgb_posicao_4:     
                  pyautogui.click(posicao_4)
                  time.sleep(2)
          
            pyautogui.click(posicao_5)
            time.sleep(2) 
            pyautogui.click(posicao_7)
            time.sleep(2)
            copiar_os_do_arquivo(df_os,idx)
            time.sleep(2)
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(2)
            pyautogui.click(posicao_8)
            time.sleep(2)
            pyautogui.click(posicao_9)
            time.sleep(2)

            x, y = posicao_9
            while pyautogui.pixel(x,y) == rgb_posicao_9:
              print("⌛ Esperando mudança visual...")
              logging.info("⌛ Esperando mudança visual...")
              time.sleep(1)
           
            print("✅ Tela carregada!")
            logging.info("✅ Tela carregada!")

            time.sleep(2)
           

            break

        if time.time() - inicio > timeout_seg:
         
         flag_janela_oculta = verificar_janela_oculta(imagem_janela_selecao)

         if flag_janela_oculta == 0:
          print("⏱️ Tempo limite atingido. Abortando seleção")
          logging.info("⏱️ Tempo limite atingido. Abortando seleção")
          tirar_print()
          time.sleep(5)
          sys.exit()
         
        print("⌛ Aguardando janela de seleção...")
        logging.info("⌛ Aguardando janela de seleção...")
        flag_travamento = verificar_travamento_eqm()
        flag_erro = verificar_erro_eqm()
        if flag_erro or flag_travamento:
          inicio = time.time() 

        time.sleep(intervalo_seg)
        pyautogui.click(posicao_10)



# === Desbloquear o lote de OS ===


def desbloquear_os ():
    
    flag_travamento = 0
    flag_erro = 0
    flag_janela_oculta = 0

    timeout_seg = 1200   # tempo máximo para tentar (em segundos)
    intervalo_seg = 15  # tempo entre tentativas

    inicio = time.time()

    time.sleep(20)


    pyautogui.click(posicao_10)
    time.sleep(2)
    pyautogui.hotkey('ctrl','a')
    time.sleep(2)
    pyautogui.click(posicao_11)
    time.sleep(2)
    pyautogui.click(posicao_12)



    while True:
        
        if flag_erro == 1:
         
         pyautogui.click(posicao_10)
         time.sleep(2)
         pyautogui.hotkey('ctrl','a')
         time.sleep(2)
         pyautogui.click(posicao_11)
         time.sleep(2)
         pyautogui.click(posicao_12) 
         flag_erro = 0         

        try:
            confirmacao = pyautogui.locateOnScreen(imagem_janela_desbloq, confidence=0.8)

        except ImageNotFoundException:
            
            confirmacao = None
    
        if confirmacao:
            print("🟨 Registros desbloqueados com sucesso")
            logging.info("🟨 Registros desbloqueados com sucesso")
            time.sleep(1)
            pyautogui.click(posicao_28)
            time.sleep(1)
            break
        
        if time.time() - inicio > timeout_seg:
         
         flag_janela_oculta = verificar_janela_oculta(imagem_janela_desbloq)

         if flag_janela_oculta == 0:
          print("⏱️ Tempo limite atingido. Abortando seleção")
          logging.info("⏱️ Tempo limite atingido. Abortando seleção")
          tirar_print()
          time.sleep(5)
          sys.exit()
            
                           
        print("⌛ Aguardando janela de confirmação de desbloqueio...")
        logging.info("⌛ Aguardando janela de confirmação de desbloqueio...")
        flag_travamento = verificar_travamento_eqm()
        if flag_travamento:
          inicio = time.time()        
        flag_erro = verificar_erro_eqm()
        if flag_erro or flag_travamento:
          inicio = time.time()
        time.sleep(intervalo_seg)
        pyautogui.click(posicao_10)
              
                                


def desprogramar_os():
  
  timeout_seg = 1200   # tempo máximo para tentar (em segundos)
  intervalo_seg = 15  # tempo entre tentativas
  inicio = time.time()

  flag_nao_progamadas = 0
  flag_sucesso = 0
  flag_erro = 0

#=== desprogramar o lote de OS ===
  pyautogui.click(posicao_10)
  time.sleep(2)
  pyautogui.hotkey('ctrl','a')
  time.sleep(2)
  pyautogui.click(posicao_13)
  time.sleep(2)
  pyautogui.click(posicao_14)
  time.sleep(2)
  

  while True:
        
    
        try:
            confirmacao = pyautogui.locateOnScreen(imagem_janela_desprog, confidence=0.9)

        except ImageNotFoundException:
            confirmacao = None
    
        if confirmacao:
            
          print("🟨 Janela de confirmação de desprogramação detectada")
          logging.info("🟨 Janela de confirmação de desprogramação detectada")
          time.sleep(1)
          pyautogui.click(imagem_botao_yes_desprog)
          time.sleep(2)

          while True:

            try:
              confirmacao_3 = pyautogui.locateOnScreen(janela_aviso_desprogramar, confidence=0.8)
            
            except ImageNotFoundException:

              confirmacao_3 = None            

            try:

              confirmacao_2 = pyautogui.locateOnScreen(imagem_janela_info_bloqueio, confidence=0.9)

            except ImageNotFoundException:

              confirmacao_2 = None    

            if confirmacao_2:
                print("🟨 OS não programada detectada")
                logging.info("🟨 OS não programada detectada")
                time.sleep(2)
                pyautogui.click(imagem_botao_ok)
                time.sleep(5)
                flag_nao_progamadas = 1
                # pyautogui.click(posicao_10)
                # time.sleep(2)
                # pyautogui.hotkey('ctrl','a')
                # time.sleep(2)
                # pyautogui.click(posicao_15)
                break
            

            if confirmacao_3:

              print("🟨 Janela de aviso de desprogramação detectada")
              logging.info("🟨 Janela de aviso de desprogramação detectada")              
              pyautogui.click(posicao_29)
              time.sleep(2)

              while True:

                try:
                  confirmacao_4 = pyautogui.locateOnScreen(janela_confirm_desprogramar_2, confidence=0.8)

                except ImageNotFoundException:
                  confirmacao_4 = None

                if confirmacao_4:
                  print("🟨 Janela de confirmação 2 de desprogramação detectada")
                  logging.info("🟨 Janela de confirmação 2 de desprogramação detectada")
                  time.sleep(2)
                  pyautogui.click(imagem_botao_yes_desprog)
                  time.sleep(5)
                  inicio = time.time()
                  

                  while True:

                    try:
                      confirmacao_5 = pyautogui.locateOnScreen(janela_deprogramar_sucesso, confidence=0.8)

                    except ImageNotFoundException:
                      confirmacao_5 = None 

                    if confirmacao_5:
                      print("🟨 lote desprogramado com sucesso")
                      logging.info("🟨 lote desprogramado com sucesso")
                      pyautogui.click(botao_ok_sucesso)
                      time.sleep(2)
                      flag_sucesso = 1
                      break

                    if time.time() - inicio > timeout_seg:
                     print("⏱️ Tempo limite atingido. Abortando seleção")
                     logging.info("⏱️ Tempo limite atingido. Abortando seleção")
                     tirar_print()
                     time.sleep(5)
                     sys.exit()

                    print("⌛ Aguardando janela de sucesso ...")        
                    logging.info("⌛ Aguardando janela de sucesso ...")
                    flag_travamento = verificar_travamento_eqm()
                    if flag_travamento:
                      inicio = time.time()                    
                    flag_erro = verificar_erro_eqm()
                    if flag_erro:
                      break        
                    time.sleep(intervalo_seg)
                    pyautogui.click(posicao_10)



                if flag_erro:
                  inicio = time.time()
                  break             
                if flag_sucesso:
                  break                             

                print("⌛ Aguardando janela de confirmação de desprogramação 2 ...")        
                logging.info("⌛ Aguardando janela de confirmação de desprogramação 2 ...")
                flag_travamento = verificar_travamento_eqm()
                if flag_travamento:
                  inicio = time.time()
                flag_erro = verificar_erro_eqm()
                if flag_erro:
                  inicio = time.time()
                  break        
                time.sleep(intervalo_seg)
                pyautogui.click(posicao_10) 
            if flag_erro:
              inicio = time.time()
              break    
            if flag_sucesso:
              break                         

            print("⌛ Aguardando janela de confirmação de desprogramação ...")        
            logging.info("⌛ Aguardando janela de confirmação de desprogramação ...")
            flag_travamento = verificar_travamento_eqm()
            if flag_travamento:
              inicio = time.time()            
            flag_erro = verificar_erro_eqm()
            if flag_erro:
              inicio = time.time()
              break        
            time.sleep(intervalo_seg)
            pyautogui.click(posicao_10)                          
        if flag_erro:
          inicio = time.time()
          pyautogui.click(posicao_10)
          time.sleep(2)
          pyautogui.hotkey('ctrl','a')
          time.sleep(2)
          pyautogui.click(posicao_13)
          time.sleep(2)
          pyautogui.click(posicao_14)
          time.sleep(2)          

        if flag_sucesso:
          break

        if flag_nao_progamadas:
          print("OS NÃO PROGRMADAS DETECTADAS PULANDO LOTE")
          logging.info("OS NÃO PROGRMADAS DETECTADAS PULANDO LOTE")
          break            
        
        if time.time() - inicio > timeout_seg:
         print("⏱️ Tempo limite atingido. Abortando seleção")
         logging.info("⏱️ Tempo limite atingido. Abortando seleção")
         tirar_print()
         time.sleep(5)
         sys.exit()
         

        print("⌛ Aguardando janela de confirmação de desprogramação ...")
        logging.info("⌛ Aguardando janela de confirmação de desprogramação ...")
        flag_travamento = verificar_travamento_eqm()
        if flag_travamento:
          inicio = time.time()        
        flag_erro = verificar_erro_eqm()
        if flag_erro:
          pyautogui.click(posicao_10)
          time.sleep(2)
          pyautogui.hotkey('ctrl','a')
          time.sleep(2)
          pyautogui.click(posicao_13)
          time.sleep(2)
          pyautogui.click(posicao_14)
          time.sleep(2)
            

        
        time.sleep(intervalo_seg)
        pyautogui.click(posicao_10) 


# === Editar o lote de OS ===

def editar_os(label):
    
    flag_travamento = 0
    flag_erro = 0
    flag_janela_oculta = 0   


    timeout_seg = 1800   # tempo máximo para tentar (em segundos)
    intervalo_seg = 15  # tempo entre tentativas
    inicio = time.time()
    flag_confirmacao_4 = 0
    flag_confirmacao_2 = False
    flag_confirmacao_1 = False
    flag_pular_lote = 0


    pyautogui.click(posicao_10)
    time.sleep(5)
    pyautogui.hotkey('ctrl','a')
    time.sleep(2)
    pyautogui.click(posicao_15)
    time.sleep(2)



    while True:

        # Verifica se a tentativa de editar encontrou uma OS ainda bloqueada
        if verificar_bloqueio_click():
          return RESULTADO_EDICAO_REPETIR_DESBLOQUEIO
        
        if flag_erro == 1:
          pyautogui.click(posicao_10)
          time.sleep(5)
          pyautogui.hotkey('ctrl','a')
          time.sleep(2)
          pyautogui.click(posicao_15)
          time.sleep(2)
          flag_erro = 0

        try:
         confirmacao = pyautogui.locateOnScreen(janela_editar_os, confidence=0.8)

        except ImageNotFoundException:
         
         confirmacao = None

        try:
         confirmacao_2 = pyautogui.locateOnScreen(janela_confirm_editar, confidence=0.8)

        except ImageNotFoundException:
         
         confirmacao_2 = None

        if confirmacao_2 and not flag_confirmacao_2:

            print("🟨 OS programadas detectadas")
            logging.info("🟨 OS programadas detectadas")
            time.sleep(2)
            pyautogui.click(posicao_36)
            time.sleep(1)
            flag_confirmacao_2 = True

            

    
        if confirmacao and not flag_confirmacao_1:
            
          print("🟨 Janela de edição de OS detectada")
          logging.info("🟨 Janela de edição de OS detectada")
          time.sleep(15)
          pyautogui.click(posicao_16)
          time.sleep(2)
          pyautogui.click(posicao_17)
          time.sleep(2)
          pyautogui.click(posicao_18)
          time.sleep(2)

          flag_confirmacao_1 = True

          inicio = time.time()

          while True:

            try:

             confirmacao_1_2 = pyautogui.locateOnScreen(janela_edicao_habilidade, confidence=0.8)

            except ImageNotFoundException:

             confirmacao_1_2 = None

            if confirmacao_1_2:
               
               print("🟨 Janela de edição de habilidade da turma detectada")
               logging.info("🟨 Janela de edição de habilidade da turma detectada")
               time.sleep(15)

               if(label == "LM"):
                 pyautogui.write('PREV_PBT', interval=0.1)
                 time.sleep(10)
               if(label == "LV"):
                 pyautogui.write('PREV_LV', interval=0.1)
                 time.sleep(10)  
               if(label == "REDES"):
                 pyautogui.write('PREV_REDES', interval=0.1)
                 time.sleep(10)
               if(label == "LEVE"):
                 pyautogui.write('PREV_LEVE', interval=0.1)
                 time.sleep(10)
                                     
               
               
               pyautogui.hotkey('enter')
               time.sleep(5)
               pyautogui.write('1')
               time.sleep(5)
               pyautogui.hotkey('enter')
               time.sleep(5)
               pyautogui.write('NÃO')
               time.sleep(5)
               pyautogui.hotkey('enter')
               time.sleep(5)
               pyautogui.write('S')
               time.sleep(5)
               pyautogui.hotkey('enter')
               time.sleep(5)
               pyautogui.write('EQM')
               time.sleep(5)
               pyautogui.hotkey('enter')
               time.sleep(5)
               pyautogui.click(posicao_19)
               time.sleep(5)
               pyautogui.click(posicao_20)
               time.sleep(2)

               inicio = time.time()

               while True:

                 try:

                  confirmacao_3 = pyautogui.locateOnScreen(imagem_caracteristica_propria_eps, confidence=0.9)

                 except ImageNotFoundException:

                   confirmacao_3 = None

                 if confirmacao_3:

                    print("🟨 campo de caracteristica 'EQUIPE PRÓPRIA OU EPS detectado")
                    logging.info("🟨 campo de caracteristica 'EQUIPE PRÓPRIA OU EPS detectado")
                    pyautogui.click(imagem_caracteristica_propria_eps)
                    time.sleep(5)
                    pyautogui.hotkey('enter')
                    time.sleep(5)
                    pyautogui.write('S')
                    time.sleep(5)
                    pyautogui.click(posicao_19)
                    time.sleep(2)
                    pyautogui.click(posicao_20)
                    time.sleep(2)
                    pyautogui.click(posicao_21)
                    time.sleep(2)

                    inicio = time.time()

                    while True:
                     
                     try:

                      confirmacao_4 = pyautogui.locateOnScreen(janela_atencao_editar_os, confidence=0.8)

                     except ImageNotFoundException:

                      confirmacao_4 = None

                     try:
                        confirmacao_4_2 = pyautogui.locateOnScreen(janela_atencao_editar_OS_contrato, confidence=0.8)

                     except ImageNotFoundException:
                        confirmacao_4_2 = None

                     if confirmacao_4_2:

                       print("🟨 Janela de atenção de OS com contrato não vigente detectada, pulando lote")
                       logging.info("🟨 Janela de atenção de OS com contrato não vigente, pulando lote")
                       time.sleep(5)
                       pyautogui.click(posicao_33)
                       time.sleep(5)
                       pyautogui.click(posicao_34)
                       inicio = time.time()
                       return RESULTADO_EDICAO_PULAR_LOTE

                     if confirmacao_4:
                       
                       print("🟨 Janela de confirmação 4 de edição de OS detectada")
                       logging.info("🟨 Janela de confirmação 4 de edição de OS detectada")                       
                       pyautogui.click(posicao_37)
                       time.sleep(2)
                       flag_confirmacao_4 = 1
                       break
                     
                    #  if time.time() - inicio > (timeout_seg/2):
                    #    flag_janela_oculta = verificar_janela_oculta(janela_atencao_editar_os)

                     if time.time() - inicio > timeout_seg:
                       
                       flag_janela_oculta = verificar_janela_oculta(janela_atencao_editar_os)
                       
                       if flag_janela_oculta == 0:
                        print("⏱️ Tempo limite atingido. Abortando seleção")
                        logging.info("⏱️ Tempo limite atingido. Abortando seleção")
                        tirar_print()
                        sys.exit()

                   
                     
                     print("⌛ Aguardando confirmação 4 - editar OS...")
                     logging.info("⌛ Aguardando confirmação 4 - editar OS...")
                     flag_pular_lote = pular_lote(janela_atencao_os_com_recurso_bloqueado)
                     if flag_pular_lote:
                       pyautogui.click(posicao_40)
                       time.sleep(2)
                       pyautogui.click(posicao_34)
                       time.sleep(10)
                       return RESULTADO_EDICAO_PULAR_LOTE
                     flag_travamento = verificar_travamento_eqm()
                     if flag_travamento:
                        inicio = time.time() 
                     flag_erro = verificar_erro_eqm()
                     if flag_erro:
                        
                      try:
                        confirmacao_erro_janela_atual = pyautogui.locateOnScreen(janela_atencao_editar_os, confidence=0.7)

                      except ImageNotFoundException:

                        confirmacao_erro_janela_atual = None

                      if confirmacao_erro_janela_atual:

                        pyautogui.click(posicao_21)
                        time.sleep(5)
                        inicio = time.time()

                      else:

                        break

                          
                    #    inicio = time.time()
                    #    break
                     time.sleep(intervalo_seg)
                     pyautogui.click(posicao_10)

                 if flag_confirmacao_4 or flag_erro:
                    break 
                 

                 print("⌛ Aguardando detecção do campo de caracteristica 'EQUIPE PRÓPRIA OU EPS' ...")
                 logging.info("⌛ Aguardando detecção do campo de caracteristica 'EQUIPE PRÓPRIA OU EPS' ...")
                 pyautogui.scroll(-2000000000)
                 time.sleep(2)
                 pyautogui.scroll(-2000000000)
                 time.sleep(2)
                 pyautogui.scroll(-2000000000)
                 time.sleep(intervalo_seg)

                 if time.time() - inicio > timeout_seg:                   
                  print("⏱️ Tempo limite atingido. Abortando seleção")
                  logging.info("⏱️ Tempo limite atingido. Abortando seleção")
                  tirar_print()
                  sys.exit()                   
                 

            if flag_confirmacao_4 or flag_erro:
             break      

            if time.time() - inicio > timeout_seg:
         
              flag_janela_oculta = verificar_janela_oculta(janela_edicao_habilidade)
          
              if flag_janela_oculta == 0:

                print("⏱️ Tempo limite atingido. Abortando seleção")
                logging.info("⏱️ Tempo limite atingido. Abortando seleção")
                tirar_print()
                sys.exit()

            print("⌛ Aguardando detecção da janela de edição de características ...")
            logging.info("⌛ Aguardando detecção da janela de edição de características ...")
            flag_travamento = verificar_travamento_eqm()
            if flag_travamento:
              inicio = time.time() 
            flag_erro = verificar_erro_eqm()
            if flag_erro or flag_travamento:
              inicio = time.time()
              break
            time.sleep(intervalo_seg)   
            pyautogui.click(posicao_10) 



        if flag_confirmacao_4:
         break 
      
        if time.time() - inicio > timeout_seg:
         
         flag_janela_oculta = verificar_janela_oculta(janela_editar_os)
          
         if flag_janela_oculta == 0:

           print("⏱️ Tempo limite atingido. Abortando seleção")
           logging.info("⏱️ Tempo limite atingido. Abortando seleção")
           tirar_print()
           sys.exit()
         

        print("⌛ Aguardando janela de edição de OS...")
        logging.info("⌛ Aguardando janela de edição de OS...")
        flag_travamento = verificar_travamento_eqm()
        if flag_travamento:
          inicio = time.time()        
        flag_erro = verificar_erro_eqm()
        time.sleep(intervalo_seg)
        pyautogui.click(posicao_10)

    return RESULTADO_EDICAO_SUCESSO






def programar_os(idx):
    
    flag_travamento = 0
    flag_erro = 0
    flag_janela_oculta = 0 
    
    timeout_seg = 2400   # tempo máximo para tentar (em segundos)
    intervalo_seg = 25  # tempo entre tentativas
    
    inicio = time.time()

    flag_confirmacao_3 = 0
    flag_confirmacao_2 = 0
    flag_confirmacao_1 = 0
    flag_sucesso = 0




    time.sleep(20)
    pyautogui.click(posicao_10)
    time.sleep(2)
    pyautogui.hotkey('ctrl','a')
    time.sleep(2)
    pyautogui.click(posicao_13)
    time.sleep(2)
    pyautogui.click(posicao_22)
    

    while True:
        


        try:

          confirmacao_contrato = pyautogui.locateOnScreen(janela_aviso_contrato_programar, confidence=0.8)

        except ImageNotFoundException:

          confirmacao_contrato = None

        if confirmacao_contrato:

          print("🟨 Janela de aviso de OS com contrato informado detectada")
          logging.info("🟨 Janela de aviso de OS com contrato informado detectada")
          time.sleep(5)
          pyautogui.click(posicao_32)
          time.sleep(15)


        try:
         
         confirmacao = pyautogui.locateOnScreen(janela_confirm_programar, confidence=0.8)

        except ImageNotFoundException:
         
         confirmacao = None
        

        
        if confirmacao:

            print("🟨 Janela de confirmação de programação de OS detectada")
            logging.info("🟨 Janela de confirmação de programação de OS detectada")
            time.sleep(2)
            pyautogui.click(posicao_30)
            time.sleep(1)
            inicio = time.time() 
            flag_confirmacao_1 = 1
            time.sleep(10)           


            while True:
                                       
               
               try:
         
                confirmacao_1_2 = pyautogui.locateOnScreen(janela_aviso_editar_programadas, confidence=0.8)
         

               except ImageNotFoundException:
         
                confirmacao_1_2 = None
             
               
               try:
         
                confirmacao_2 = pyautogui.locateOnScreen(janela_programar_lote, confidence=0.8)

               except ImageNotFoundException:
         
                confirmacao_2 = None

               try:
         
                confirmacao_3 = pyautogui.locateOnScreen(janela_aviso_programar_lote, confidence=0.8)

               except ImageNotFoundException:
         
                confirmacao_3 = None             


               if confirmacao_1_2:

                 print("🟨 Janela de aviso de edição de OS programadas detectada")
                 logging.info("🟨 Janela de aviso de edição de OS programadas detectada")
                 time.sleep(5)
                 pyautogui.click(posicao_10)
                 time.sleep(2)
                 pyautogui.click(posicao_35)


               if confirmacao_3:
                  
                  
                  print("🟨 Janela de aviso de substituição de lote de OS detectada")
                  logging.info("🟨 Janela de aviso de substituição de lote de OS detectada")
                  time.sleep(5)
                  #pyautogui.click(posicao_10)
                  #time.sleep(2)
                  pyautogui.click(posicao_35)
                  time.sleep(15)
                   

                  

        
               if confirmacao_2:
                  
                  print("🟨 Janela de programação de lote de OS detectada")
                  logging.info("🟨 Janela de programação de lote de OS detectada")
                  time.sleep(2)


                  pyautogui.click(posicao_24)
                  time.sleep(2)
                  pyautogui.write('01')
                  time.sleep(2)
                  pyautogui.hotkey('enter')
                  time.sleep(2)
                  
                  
                   
                  pyautogui.doubleClick(posicao_25) 
                  time.sleep(2)
                  pyautogui.write(f'{amanha:%d/%m/%Y}')
                  time.sleep(2)
                  pyautogui.hotkey('enter')
                  time.sleep(2)

                  

                  pyautogui.doubleClick(posicao_26)
                  time.sleep(5)
                  pyautogui.write('31/12/2026')
                  time.sleep(5)
                  pyautogui.hotkey('enter')
                  time.sleep(2)
                   
                  

                  pyautogui.click(posicao_27)
                  time.sleep(5)
                  pyautogui.write('30')
                  time.sleep(5)
                  pyautogui.hotkey('enter')
                  time.sleep(2)                
                  pyautogui.click(posicao_23)
                  time.sleep(10)


                  try:
         
                    confirmacao_contrato = pyautogui.locateOnScreen(janela_aviso_contrato_programar, confidence=0.8)
 
                  except ImageNotFoundException:
         
                    confirmacao_contrato = None

                  if confirmacao_contrato:
                         
                    print("🟨 Janela de aviso de OS com contrato informado detectada")
                    logging.info("🟨 Janela de aviso de OS com contrato informado detectada")
                    time.sleep(5)
                    pyautogui.click(posicao_32)
                    time.sleep(5)

                  try:

                    confirmacao_reprog =  pyautogui.locateOnScreen(janela_reprogramacao_os, confidence=0.8)

                  except ImageNotFoundException:

                    confirmacao_reprog =  None       
                   
                  if confirmacao_reprog:
                         
                    print("🟨 Janela de reprogramação de OS detectada")
                    logging.info("🟨 Janela de reprogramação de OS detectada")
                    time.sleep(5)
                    pyautogui.click(posicao_41)

                    x, y = posicao_41
                    while pyautogui.pixel(x,y) == rgb_posicao_41:
                      print("⌛ Esperando mudança visual...")
                      logging.info("⌛ Esperando mudança visual...")
                      time.sleep(1)
           
                    print("✅ Tela carregada!")
                    logging.info("✅ Tela carregada!")

                    time.sleep(2)    

                  inicio = time.time()
                   
                  while True:


                      try:
         
                       confirmacao_4_2 = pyautogui.locateOnScreen(janela_aviso_contrato_programar, confidence=0.8)
 
                      except ImageNotFoundException:
         
                       confirmacao_4_2 = None

                       if confirmacao_4_2:
                         
                         print("🟨 Janela de aviso de OS com contrato informado detectada")
                         logging.info("🟨 Janela de aviso de OS com contrato informado detectada")
                         time.sleep(5)
                         pyautogui.click(posicao_32)
                         time.sleep(5)

       

                      try:
         
                       confirmacao_4 = pyautogui.locateOnScreen(janela_confirm_programar_final, confidence=0.9)
                       
 
                      except ImageNotFoundException:
         
                       confirmacao_4 = None
                       

                      if confirmacao_4:
                          
                          print("🟨 Janela de confirmação de programação de lote de OS detectada")
                          logging.info("🟨 Janela de confirmação de programação de lote de OS detectada")
                          time.sleep(2)
                          pyautogui.click(posicao_38)
                          time.sleep(2)

                          inicio = time.time()

                          while True:

                                  
                      
                           try:
         
                             confirmacao_5 = pyautogui.locateOnScreen(janela_confirm_programar_final, confidence=0.8)
                            
 
                           except ImageNotFoundException:
         
                              confirmacao_5 = None
                             

                           try:
         
                             confirmacao_6 = pyautogui.locateOnScreen(janela_operacao_efetuada_sucesso, confidence=0.8)
                             
 
                           except ImageNotFoundException:
         
                              confirmacao_6 = None
                            


                           if confirmacao_5:
                             
                             print("🟨 Janela de confirmação de programação de lote de OS detectada")
                             logging.info("🟨 Janela de confirmação de programação de lote de OS detectada")
                             time.sleep(2)
                             pyautogui.click(posicao_38)
                             time.sleep(2)

                           
                           if confirmacao_6:
                             
                             print(f"🟨 programação do lote {idx + 1} efetuado com sucesso")
                             logging.info(f"🟨 programação do lote {idx + 1} efetuado com sucesso")
                             time.sleep(2)
                             pyautogui.click(posicao_39)
                             time.sleep(2)
                             flag_sucesso = 1 

                             break



                           print("⌛ aguardando confirmação final de programação do lote")
                           logging.info("⌛ aguardando confirmação final de programação do lote")
                           flag_travamento = verificar_travamento_eqm()
                           if flag_travamento:
                             inicio = time.time()                           
                           flag_erro = verificar_erro_eqm()
                           if flag_erro == 1:
                             inicio = time.time()
                             break
                           time.sleep(intervalo_seg)
                           pyautogui.click(posicao_10)
                                               
                      if flag_erro == 1:
                        inicio = time.time()
                        break
                      if flag_sucesso == 1 :
                        time.sleep(2)
                        break


                      if time.time() - inicio > timeout_seg:

                        flag_janela_oculta = verificar_janela_oculta(janela_confirm_programar_final)

                        if flag_janela_oculta == 0:
                        
                         print("⏱️ Tempo limite atingido. Abortando seleção")
                         logging.info("⏱️ Tempo limite atingido. Abortando seleção")
                         tirar_print()
                         time.sleep(10)
                         sys.exit()
                        
               
                      print("⌛ aguardando janela de confirmação de programação de lote de OS...")
                      logging.info("⌛ aguardando janela de confirmação de programação de lote de OS...")                      
                      flag_travamento = verificar_travamento_eqm()
                      if flag_travamento:
                        inicio = time.time()
                      flag_erro = verificar_erro_eqm()
                      if flag_erro:
                        inicio = time.time()
                        break                      
                      time.sleep(intervalo_seg)
                      pyautogui.click(posicao_10)


               if flag_sucesso == 1 :
                  time.sleep(2)
                  break          
              
              #  if time.time() - inicio > (timeout_seg/2):
              #     flag_janela_oculta = verificar_janela_oculta(janela_programar_lote)

               if time.time() - inicio > timeout_seg:
                  
                  
                 flag_janela_oculta = verificar_janela_oculta(janela_programar_lote)

                 if flag_janela_oculta == 0:
                        
                    print("⏱️ Tempo limite atingido. Abortando seleção")
                    logging.info("⏱️ Tempo limite atingido. Abortando seleção")
                    tirar_print()
                    sys.exit()
               
               
               print("⌛ aguardando janela de programação de lote de OS...")
               logging.info("⌛ aguardando janela de programação de lote de OS...")
               flag_travamento = verificar_travamento_eqm()
               if flag_travamento:
                inicio = time.time()               
               flag_erro = verificar_erro_eqm()
               if flag_erro:
                 inicio = time.time()
                 pyautogui.click(posicao_10)
                 time.sleep(5)
                 pyautogui.hotkey('ctrl','a')
                 time.sleep(5)
                 pyautogui.click(posicao_13)
                 time.sleep(5)
                 pyautogui.click(posicao_22)
                 break
               time.sleep(intervalo_seg)
               pyautogui.click(posicao_10)
               
        
    
        
        
        if flag_sucesso == 1 :
          time.sleep(2)
          break       

        # if time.time() - inicio > (timeout_seg/2):
        #   flag_janela_oculta = verificar_janela_oculta(janela_confirm_programar)

        if time.time() - inicio > timeout_seg:

          flag_janela_oculta = verificar_janela_oculta(janela_confirm_programar)

          if flag_janela_oculta == 0:
                        
           print("⏱️ Tempo limite atingido. Abortando seleção")
           logging.info("⏱️ Tempo limite atingido. Abortando seleção")
           tirar_print()
           sys.exit()
        

        

        print("⌛ Aguardando janela de confirmação de programação de OS...")
        logging.info("⌛ Aguardando janela de confirmação de programação de OS...")
        pyautogui.click(posicao_10)
        flag_travamento = verificar_travamento_eqm()
        if flag_travamento:
          inicio = time.time()
        flag_erro = verificar_erro_eqm()
        if flag_erro == 1:
          pyautogui.click(posicao_10)
          time.sleep(5)
          pyautogui.hotkey('ctrl','a')
          time.sleep(5)
          pyautogui.click(posicao_13)
          time.sleep(5)
          pyautogui.click(posicao_22)
          flag_erro = 0        
        time.sleep(intervalo_seg)
        


                



# === rotina do robô ===
  

# === rotina do robô ===
def processar_lotes(df_os, num_lotes, label, start_lote=1):

    # Usar para testar rotinas: 1 para pular a rotina
    pular1 = 0
    pular2 = 0
    pular3 = 0
    pular4 = 0
    pular5 = 0

    for idx in range(start_lote - 1, num_lotes):

        print(f"\n=== Iniciando lote {idx + 1}/{num_lotes} [{label}] ===")
        logging.info(
            f"\n=== Iniciando lote {idx + 1}/{num_lotes} [{label}] ==="
        )

        if pular1 == 1:
            print("🛑 Interrupção manual 1 detectada. Pulando etapa.")
        else:
            print("\n=== rotina abrir_janela_selecao ===")
            logging.info("\n=== rotina abrir_janela_selecao ===")
            abrir_janela_selecao()

        if pular2 == 1:
            print("🛑 Interrupção manual 2 detectada. Pulando etapa.")
        else:
            print("\n=== rotina abrir_selecao_colar_os ===")
            logging.info("\n=== rotina abrir_selecao_colar_os ===")
            abrir_selecao_colar_os(df_os, idx)

        time.sleep(2)

        # === desbloquear o lote de OS ===
        if pular3 == 1:
            print("🛑 Interrupção manual 3 detectada. Pulando etapa.")
        else:
            print("\n=== rotina desbloquear_os ===")
            logging.info("\n=== rotina desbloquear_os ===")
            desbloquear_os()

        time.sleep(2)

        # Resultado inicial para evitar variável não inicializada
        resultado_edicao = RESULTADO_EDICAO_SUCESSO

        if pular4 == 1:
            print("🛑 Interrupção manual 4 detectada. Pulando etapa.")
        else:
            print("\n=== rotina editar_os ===")
            logging.info("\n=== rotina editar_os ===")

            tentativa_desbloqueio = 0

            while True:

                resultado_edicao = editar_os(label)

                # Edição concluída normalmente
                if resultado_edicao == RESULTADO_EDICAO_SUCESSO:
                    print("✅ Edição do lote concluída com sucesso.")
                    logging.info("Edição do lote concluída com sucesso.")
                    break

                # Contrato não vigente, recurso bloqueado
                # ou outro impedimento definitivo
                if resultado_edicao == RESULTADO_EDICAO_PULAR_LOTE:
                    print(
                        "🛑 Impedimento detectado durante a edição. "
                        "Pulando o lote."
                    )
                    logging.warning(
                        "Impedimento detectado durante a edição. "
                        "Pulando o lote."
                    )
                    break

                # O EQM informou que a OS continua bloqueada
                if (
                    resultado_edicao
                    == RESULTADO_EDICAO_REPETIR_DESBLOQUEIO
                ):
                    tentativa_desbloqueio += 1

                    print(
                        f"🟨 Repetindo o desbloqueio do lote. "
                        f"Tentativa {tentativa_desbloqueio}/"
                        f"{MAX_TENTATIVAS_DESBLOQUEIO}."
                    )
                    logging.warning(
                        f"Repetindo o desbloqueio do lote. "
                        f"Tentativa {tentativa_desbloqueio}/"
                        f"{MAX_TENTATIVAS_DESBLOQUEIO}."
                    )

                    if (
                        tentativa_desbloqueio
                        >= MAX_TENTATIVAS_DESBLOQUEIO
                    ):
                        print(
                            "🛑 Limite de tentativas de desbloqueio "
                            "atingido. O lote será pulado."
                        )
                        logging.error(
                            "Limite de tentativas de desbloqueio "
                            "atingido. O lote será pulado."
                        )

                        tirar_print()

                        resultado_edicao = (
                            RESULTADO_EDICAO_PULAR_LOTE
                        )
                        break

                    time.sleep(5)

                    print("\n=== repetindo rotina desbloquear_os ===")
                    logging.info(
                        "\n=== repetindo rotina desbloquear_os ==="
                    )

                    desbloquear_os()

                    time.sleep(5)

                    print("\n=== repetindo rotina editar_os ===")
                    logging.info(
                        "\n=== repetindo rotina editar_os ==="
                    )

        time.sleep(2)

        if (
            pular5
            or resultado_edicao == RESULTADO_EDICAO_PULAR_LOTE
        ):
            print(
                "🛑 Interrupção detectada. "
                "Pulando rotina programar_os."
            )
            logging.warning(
                "Rotina programar_os ignorada para este lote."
            )
        else:
            print("\n=== rotina programar_os ===")
            logging.info("\n=== rotina programar_os ===")
            programar_os(idx)

def processar_lotes_desprogramar(df_os, num_lotes, start_lote=1):
  
  
  # usar para testar rotinas | 1 para pular rotina
  pular1 = 0
  pular2 = 0
  pular3 = 0
  pular4 = 0
  

  for idx in range(start_lote-1,num_lotes):
   
   

   print(f"\n=== Iniciando lote {idx+1}/{num_lotes}  ===")
   logging.info(f"\n=== Iniciando lote {idx+1}/{num_lotes}  ===")

  

   if pular1 == 1:
    print("🛑 Interrupção manual 1 detectada. Pulando etapa.")
   else:
    abrir_janela_selecao()

   
   if pular2 == 1:
    print("🛑 Interrupção manual 2 detectada. Pulando etapa.")
   else:
    abrir_selecao_colar_os(df_os, idx)

   time.sleep(2)

# === desbloquear o lote de OS ===

   if pular3 == 1:
    print("🛑 Interrupção manual 3 detectada. Pulando etapa.")
   else:
    desbloquear_os()

   time.sleep(2)

   
   if pular4 == 1:
    print("🛑 Interrupção manual 4 detectada. Pulando etapa.")
   else:
    desprogramar_os()
       


if num_lotes_LV > 0:
    processar_lotes(df_LV, num_lotes_LV, "LV",start_lote=1)

if num_lotes_LM > 0:
    processar_lotes(df_LM, num_lotes_LM, "LM",start_lote=1)  


if num_lotes_LEVE > 0:
    processar_lotes(df_LEVE, num_lotes_LEVE, "LEVE",start_lote=1)    
    
if num_lotes_REDES > 0:
    processar_lotes(df_REDES, num_lotes_REDES, "REDES",start_lote=1)





    


     
  




# if num_lotes_DESPROG >0:
#     processar_lotes_desprogramar(df_DESPROG, num_lotes_DESPROG,start_lote=10)       

