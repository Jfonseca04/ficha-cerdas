import openpyxl,json,collections,datetime as dt,csv,os,sys
OUT=sys.argv[1]
def f(v): return v.strftime('%Y-%m-%d') if isinstance(v,(dt.datetime,dt.date)) else v
ET={'Preparto':'Preparto','Servicio':'Servicio','35_dias':'35 días'}
cc=collections.defaultdict(list)
wb=openpyxl.load_workbook('/tmp/rcc/cc.xlsx',read_only=True)
for r in wb['Hoja1'].iter_rows(min_row=2,values_only=True):
    if not r[5]: continue
    cc[str(r[5]).strip()].append({'fecha':f(r[2]),'etapa':ET.get(r[4],r[4]),'cc':r[6],'paridad':r[7+1]})
sp=openpyxl.load_workbook('/mnt/project-files/sharepoint/Base_La_Lucia_SharePoint.xlsx',read_only=True,data_only=True)
def rows(n):
    x=list(sp[n].iter_rows(values_only=True));return [dict(zip(x[0],y)) for y in x[1:]]
P=collections.defaultdict(list);info={}
for p in rows('Partos'):
    P[p['Caravana']].append({'n':p['Numero_Parto'],'fecha':f(p['Fecha_Parto']),'ubic':p['Ubicacion'],'nt':p['Nacidos_Totales'],'nv':p['Nacidos_Vivos'],'nm':p['Nacidos_Muertos'],'mo':p['Momias'],'peso':p['Peso_Camada'],'cc':p['CC_Parto'],'ind':p['Inducida'],'asist':p['Asistida'],'obs':p['Observacion_Parto'],'destete':None,'cc_dest':p['CC_Destete'],'pts':p['Puntos_Perdidos'],'alerta':p['Alerta_Servicio'],'descarte':None,'motivo':None,'obs_dest':None})
for c in rows('Cerdas'): info[c['Caravana']]=c
SIG={'Preparto':('destete',0),'Servicio':('d35',0),'35 días':('preparto',1)}
os.makedirs(OUT+'/data',exist_ok=True)
with open(OUT+'/cerdas.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh);w.writerow(['name','paridad','ultima_etapa','etapa_sig','paridad_sig','caliper_ant','fecha_ant','ubicacion'])
    for k in sorted({str(x) for x in set(cc)|set(P)|set(info) if x}):
        if not k: continue
        m=sorted(cc.get(k,[]),key=lambda x:x['fecha'] or '');ps=sorted(P.get(k,[]) or P.get(int(k) if k.isdigit() else k,[]),key=lambda x:x['n'] or 0);i=info.get(k) or (info.get(int(k)) if k.isdigit() else None) or {}
        last=m[-1] if m else None
        par=(last['paridad'] if last else None) or i.get('Paridad_Actual')
        ub=i.get('Ubicacion_Actual') or (ps[-1]['ubic'] if ps else None)
        d={'caravana':k,'genetica':i.get('Genetica'),'paridad':par,'ubicacion':ub,'sala':i.get('Sala_Actual'),'estado':'Activa',
           'ultima_etapa':last['etapa'] if last else i.get('Ultima_Etapa'),'fecha_ultima_etapa':last['fecha'] if last else f(i.get('Fecha_Ultima_Etapa')),
           'ultima_cc':last['cc'] if last else None,'fecha_ultima_cc':last['fecha'] if last else None,'baja':None,'motivo_baja':None,'actualizado':'2026-12-10','partos':ps,'cc':m}
        json.dump(d,open(f"{OUT}/data/{k}.json",'w'),ensure_ascii=False)
        if last:
            sig,inc=SIG.get(last['etapa'],('preparto',1))
            y,mo,da=last['fecha'].split('-')
            w.writerow([k,par,last['etapa'],sig,(par or 0)+inc,last['cc'],f'{da}/{mo}/{y[2:]}',ub or ''])
print(len(os.listdir(OUT+'/data')))
