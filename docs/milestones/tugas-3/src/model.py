from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root = Path(__file__).resolve().parents[1]
labels = ['Minyak Goreng Curah', 'Minyak Goreng Kemasan Bermerk 1', 'Minyak Goreng Kemasan Bermerk 2']
short = ['Curah', 'Kemasan 1', 'Kemasan 2']
p = pd.read_csv(root/'data/processed/harga_minyak.csv').pivot(index='Bulan', columns='Kategori_Minyak', values='Harga')[labels]
p.columns = short
assert p.shape == (12, 3) and not p.isna().any().any()
assert list(p.index) == [f'2025-{i:02}' for i in range(1,13)]
for name in ('tables','figures'):
    (root/name).mkdir(exist_ok=True)
features = pd.DataFrame([{'Bulan':month,'Kategori':c,'Aktual':p.loc[month,c], **{f'lag_{k}':p[c].shift(k).loc[month] for k in (1,2,3)}} for month in p.index for c in short])
features.to_csv(root/'tables/fitur.csv',index=False)
pred = {k:p.shift(1).rolling(k).mean() for k in (1,2,3)}
err = {k:p-pred[k] for k in pred}
def metrics(x):
    a=x.to_numpy();return float(np.abs(a).mean()),float(np.sqrt((a*a).mean()))
val=slice(6,9); test=slice(9,12); train=slice(3,6)
selected=min((2,3),key=lambda k:metrics(err[k].iloc[val])[0]); winner=min((1,2,3),key=lambda k:metrics(err[k].iloc[val])[0])
name={1:'Naive',2:'MA(2)',3:'MA(3)'}
rows=[]
for phase, sl, ks in [('Training (Apr-Jun)',train,(1,2,3)),('Validation',val,(1,2,3)),('Testing',test,(1,selected))]:
    for k in ks:
        mae,rmse=metrics(err[k].iloc[sl]); rows.append([phase,name[k],mae,rmse])
m=pd.DataFrame(rows,columns=['Tahap','Metode','MAE','RMSE']);m.to_csv(root/'tables/metrik.csv',index=False)
segments=[]; details=[]; folds=[]
for c in short:
    for k in (1,selected):
        mae,rmse=metrics(err[k][[c]].iloc[test]);segments.append([c,name[k],mae,rmse])
for phase,sl,ks in [('Validation',val,(1,2,3)),('Testing',test,(1,selected))]:
    for month in p.iloc[sl].index:
        for k in ks:
            folds.append([phase,month,name[k],float(err[k].loc[month].abs().mean())])
            for c in short:
                details.append([phase,month,c,name[k],p.loc[month,c],pred[k].loc[month,c],err[k].loc[month,c]])
pd.DataFrame(segments,columns=['Kategori','Metode','MAE','RMSE']).to_csv(root/'tables/metrik_kategori.csv',index=False)
pd.DataFrame(details,columns=['Tahap','Bulan','Kategori','Metode','Aktual','Prediksi','Residual']).to_csv(root/'tables/prediksi.csv',index=False)
pd.DataFrame(folds,columns=['Tahap','Bulan','Metode','MAE']).to_csv(root/'tables/fold.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(7,3.3)); x=np.arange(2); width=.34
for i,phase in enumerate(['Validation','Testing']):
    vals=[m[(m.Tahap==phase)&(m.Metode==name[k])].MAE.iloc[0] for k in (1,selected)]
    b=ax.bar(x+(i-.5)*width,vals,width,label=phase);ax.bar_label(b,fmt='%.2f',padding=3)
ax.set_xticks(x,['Naïve',name[selected]]);ax.set_ylabel('MAE (Rp/liter)');ax.set_ylim(0, max(m.MAE)*1.15);ax.legend(frameon=False);ax.grid(axis='y',alpha=.2);fig.tight_layout();fig.savefig(root/'figures/metode.png',dpi=220);plt.close(fig)
fig,ax=plt.subplots(figsize=(7,3.3));x=np.arange(3)
for i,c in enumerate(short):ax.bar(x+(i-1)*.23,err[selected][c].iloc[test],.23,label=c)
ax.set_xticks(x,['Okt','Nov','Des']);ax.axhline(0,color='black',lw=.8);ax.set_ylabel('Residual (Rp/liter)');ax.legend(frameon=False);ax.grid(axis='y',alpha=.2);fig.tight_layout();fig.savefig(root/'figures/residual.png',dpi=220);plt.close(fig)
fig,axes=plt.subplots(3,1,figsize=(7,5.6),sharex=True)
for i,ax in enumerate(axes):
    ax.plot(['Okt','Nov','Des'],p.iloc[test,i],marker='o',label='Aktual');ax.plot(['Okt','Nov','Des'],pred[1].iloc[test,i],marker='s',ls='--',label='Naïve');ax.plot(['Okt','Nov','Des'],pred[selected].iloc[test,i],marker='^',ls=':',label=name[selected]);ax.set_title(short[i],loc='left');ax.grid(axis='y',alpha=.2)
axes[0].legend(ncol=3,frameon=False);fig.supylabel('Harga (Rp/liter)');fig.tight_layout();fig.savefig(root/'figures/prediksi.png',dpi=220);plt.close(fig)
print(m.to_string(index=False));print('MA terpilih:',name[selected],'; metode terbaik validasi:',name[winner])
