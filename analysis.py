import pandas as pd
import numpy as np

np.random.seed(42)
dias = pd.date_range(start='2025-10-01', periods=30, freq='D')
horas = np.arange(24)

# calcula o consumo de energia de 1 hora específica
def simular_consumo(dia, hora):
    # Toda hora começa com um consumo mínimo de 0.5 kW.
    consumo_base = 0.5 
    fator_iluminacao = 0
    fator_hvac = 0
    fator_computadores = 0
    
    # Horário Comercial (8h às 18h)
    if 8 <= hora <= 18:
        fator_computadores = 1.5 + np.random.rand() * 0.5 
        
        fator_iluminacao = 0.2 
        
        fator_hvac = 1.0 + np.random.rand() * 0.3
        
        if 18 < hora <= 22:
            fator_hvac = 0.5 
            
    if dia.weekday() >= 5:
        fator_computadores = 0.1 
        fator_hvac = 0.1
        fator_iluminacao = 0.05
        
    consumo_total = consumo_base + fator_iluminacao + fator_hvac + fator_computadores
    
    return consumo_total

# Geração dos dados de consumo do mês
dados = []
for dia in dias:
    for hora in horas:
        consumo_kW = simular_consumo(dia, hora)
        dados.append({
            'Data': dia + pd.Timedelta(hours=hora),
            'Dia_Semana': dia.day_name(),
            'Hora': hora,
            'Consumo_kW': consumo_kW
        })

df = pd.DataFrame(dados)
df['Consumo_kWh'] = df['Consumo_kW'] * 1 

# Cálculo do desperdício    
consumo_iluminacao_desnecessario_kW = 0.2
horas_desnecessarias_dia = 24 - 10
dias_uteis = df['Dia_Semana'].apply(lambda x: x not in ['Saturday', 'Sunday']).sum() / 24
dias_fim_semana = df['Dia_Semana'].apply(lambda x: x in ['Saturday', 'Sunday']).sum() / 24

desperdicio_iluminacao_kWh = (consumo_iluminacao_desnecessario_kW * horas_desnecessarias_dia * dias_uteis) + \
                             (consumo_iluminacao_desnecessario_kW * 24 * dias_fim_semana)


consumo_hvac_desnecessario_kW = 0.5 
desperdicio_hvac_kWh = consumo_hvac_desnecessario_kW * 4 * dias_uteis

desperdicio_total_kWh = desperdicio_iluminacao_kWh + desperdicio_hvac_kWh

custo_kwh = 0.80
economia_anual_estimada = (desperdicio_total_kWh * 12) * custo_kwh

emissao_co2_por_kwh = 0.4
reducao_co2_anual_kg = (desperdicio_total_kWh * 12) * emissao_co2_por_kwh

total_consumo_mes = df['Consumo_kWh'].sum()
total_custo_mes = total_consumo_mes * custo_kwh

resultados = {
    "Total_Consumo_Mes_kWh": total_consumo_mes,
    "Total_Custo_Mes_R$": total_custo_mes,
    "Desperdicio_Total_Mes_kWh": desperdicio_total_kWh,
    "Desperdicio_Iluminacao_Mes_kWh": consumo_iluminacao_desnecessario_kW * horas_desnecessarias_dia * dias_uteis,
    "Desperdicio_HVAC_Mes_kWh": consumo_hvac_desnecessario_kW * 4 * dias_uteis,
    "Economia_Anual_Estimada_R$": economia_anual_estimada,
    "Reducao_CO2_Anual_kg": reducao_co2_anual_kg
}

df_resultados = pd.DataFrame(list(resultados.items()), columns=['Métrica', 'Valor'])

df_resultados.to_csv('resultados_analise.csv', index=False)
df.to_csv('dados_simulados.csv', index=False)

print("Análise concluída.")
