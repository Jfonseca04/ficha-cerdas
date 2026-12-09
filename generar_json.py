import openpyxl,json,collections,datetime as dt,sys
wb=openpyxl.load_workbook('/mnt/project-files/sharepoint/Base_La_Lucia_SharePoint.xlsx',read_only=True,data_only=True)
def rows(n):
    r=list(wb[n].iter_rows(values_only=True));return [dict(zip(r[0],x)) for x in r[1:]]
def f(v): return v.strftime('%Y-%m-%d') if isinstance(v,(dt.datetime,dt.date)) else v
C=rows('Cerdas');P=collections.defaultdict(list);M=collections.defaultdict(list)
for p in rows('Partos'):
    P[p['Caravana']].append({'n':p['Numero_Parto'],'fecha':f(p['Fecha_Parto']),'ubic':p['Ubicacion'],'nt':p['Nacidos_Totales'],'nv':p['Nacidos_Vivos'],'nm':p['Nacidos_Muertos'],'mo':p['Momias'],'peso':p['Peso_Camada'],'cc':p['CC_Parto'],'ind':p['Inducida'],'asist':p['Asistida'],'obs':p['Observacion_Parto'],'destete':f(p['Fecha_Destete']),'cc_dest':p['CC_Destete'],'pts':p['Puntos_Perdidos'],'alerta':p['Alerta_Servicio'],'descarte':p['Descarte'],'motivo':p['Motivo_Descarte'],'obs_dest':p['Observacion_Destete']})
for m in rows('Mediciones_CC'):
    M[m['Caravana']].append({'fecha':f(m['Fecha']),'etapa':m['Etapa'],'cc':m['CC'],'paridad':m['Paridad']})
out={}
for c in C:
    k=c['Caravana']
    out[k]={'caravana':k,'genetica':c['Genetica'],'paridad':c['Paridad_Actual'],'ubicacion':c['Ubicacion_Actual'],'sala':c['Sala_Actual'],'estado':c['Estado'],'ultima_etapa':c['Ultima_Etapa'],'fecha_ultima_etapa':f(c['Fecha_Ultima_Etapa']),'ultima_cc':c['Ultima_CC'],'fecha_ultima_cc':f(c['Fecha_Ultima_CC']),'baja':f(c['Fecha_Baja']),'motivo_baja':c['Motivo_Baja'],
     'actualizado':'2026-12-08','partos':sorted(P[k],key=lambda x:x['n'] or 0),'cc':sorted(M[k],key=lambda x:x['fecha'] or '')}
# pick samples: most cc + partos
ok=[o for o in out.values() if len({p['n'] for p in o['partos']})==len(o['partos'])]
sc=sorted(ok,key=lambda o:-(len(o['cc'])*2+len(o['partos'])*3))
samp=[o['caravana'] for o in sc[:12]]+['Z9798','AB-639']
for k in out:
    json.dump(out[k],open(f'/home/user/ficha-cerdas/data/{k}.json','w'),ensure_ascii=False)
print(samp); print(json.dumps(out[samp[0]],ensure_ascii=False)[:1500])
