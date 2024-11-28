def lista_atendimentos(atendimento, cursor):
    if not atendimento:
      return          
   
    sql = f'''      
      SELECT at.cd_paciente FROM atendime AT WHERE  at.cd_atendimento = :atendimento AND at.cd_convenio IN(47,54)      
      '''     
 
    cursor.execute(sql,{"atendimento": atendimento})
    resultado = cursor.fetchall() 
    return [row[0] for row in resultado]
  

def orcamento_pac(cd_paciente, cursor):    
    if not cd_paciente:
        return   
        
    placeholders = ', '.join([f':p{n}' for n in range(len(cd_paciente))])
    
    sql = f''' 
        SELECT COUNT(*)
        FROM DBAMV.VDIC_HMSC_ORCAMENTO_PAC V
        WHERE V.CD_PAC_LOCALIZADO IN ({placeholders})
        AND V.DT_REFERENCIA BETWEEN TRUNC(ADD_MONTHS(TRUNC(SYSDATE), -6), 'MM') 
                              AND TRUNC(SYSDATE)
    '''
    
    # Construção de parâmetros vinculados ao placeholders
    params = {f'p{n}': value for n, value in enumerate(cd_paciente)}
    
    try:
        cursor.execute(sql,params)
        resultado = cursor.fetchall()
        return resultado
    except Exception as e:
        print('Erro ao executar a consulta:', e)
        return
    finally:
        cursor.close()
