from pathlib import Path
from shutil import copy2
from hashlib import sha256
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from openpyxl import load_workbook

root = Path(__file__).resolve().parents[1]
for folder in ['data/raw', 'data/processed', 'tables', 'figures']:
    (root / folder).mkdir(parents=True, exist_ok=True)
source = Path(sys.argv[1])
raw = root / 'data/raw' / source.name
if source.resolve() != raw.resolve():
    if raw.exists() and raw.read_bytes() != source.read_bytes():
        raise ValueError('Snapshot berbeda; jangan timpa file raw.')
    copy2(source, raw)
print('SHA-256:', sha256(raw.read_bytes()).hexdigest())
w = load_workbook(raw, data_only=False)
print('Worksheet:', w.sheetnames, 'Dimensi:', w['Sheet'].dimensions)
a = pd.read_excel(raw, sheet_name='Sheet', dtype=str, keep_default_na=False)
print('Null/kosong:', a.isin(['', '-']).sum().sum(), 'Duplikat:', a.duplicated().sum())
assert a.shape == (4, 14) and a.columns[:2].tolist() == ['No', 'Komoditas (Rp)']
assert a['No'].tolist() == ['I', '1', '2', '3']
assert not a.isin(['', '-']).any().any()
labels = ['Minyak Goreng Curah', 'Minyak Goreng Kemasan Bermerk 1', 'Minyak Goreng Kemasan Bermerk 2']
assert a.iloc[1:, 1].tolist() == labels
b = a.iloc[1:].melt(id_vars=['No', 'Komoditas (Rp)'], var_name='Tanggal', value_name='Harga')
b = b.rename(columns={'Komoditas (Rp)': 'Kategori_Minyak'})
b['Tanggal'] = pd.to_datetime(b['Tanggal'].str.replace(' ', '', regex=False), format='%d/%m/%Y')
b['Bulan'] = b['Tanggal'].dt.strftime('%Y-%m')
assert b['Harga'].str.fullmatch(r'\d{1,3}(,\d{3})*').all()
b['Harga'] = b['Harga'].str.replace(',', '', regex=False).astype(int)
b = b[['Tanggal', 'Bulan', 'Kategori_Minyak', 'Harga']].sort_values(['Bulan', 'Kategori_Minyak'])
assert len(b) == 36 and not b.duplicated(['Bulan', 'Kategori_Minyak']).any()
assert b.groupby('Kategori_Minyak')['Bulan'].nunique().eq(12).all() and b['Harga'].gt(0).all()
assert sorted(b['Bulan'].unique()) == pd.period_range('2025-01','2025-12',freq='M').astype(str).tolist()
for _, row in b.iterrows():
    old = a.loc[a['Komoditas (Rp)'].eq(row.Kategori_Minyak)]
    col = next(c for c in a.columns[2:] if pd.to_datetime(c.replace(' ',''),format='%d/%m/%Y') == row.Tanggal)
    assert int(old[col].iloc[0].replace(',','')) == row.Harga
b.to_csv(root/'data/processed/harga_minyak.csv', index=False)
p = b.pivot(index='Bulan', columns='Kategori_Minyak', values='Harga')[labels]
s = p.agg(['mean','median','min','max','std']).T
s['range'] = s['max']-s['min']; s['CV'] = 100*s['std']/s['mean']
q1=p.quantile(.25); q3=p.quantile(.75); iqr=q3-q1
out = (p.lt(q1-1.5*iqr) | p.gt(q3+1.5*iqr)).sum()
quality=pd.DataFrame({'Q1':q1,'Q3':q3,'IQR':iqr,'Batas_bawah':q1-1.5*iqr,'Batas_atas':q3+1.5*iqr,'Outlier':out})
delta=p.diff(); pct=p.pct_change()*100
spread=pd.DataFrame({'Kemasan 1 - Curah':p.iloc[:,1]-p.iloc[:,0],'Kemasan 2 - Curah':p.iloc[:,2]-p.iloc[:,0],'Kemasan 1 - Kemasan 2':p.iloc[:,1]-p.iloc[:,2]})
ma=p.rolling(3).mean()
for name,t in [('statistik',s),('outlier',quality),('perubahan_rupiah',delta),('perubahan_persen',pct),('selisih',spread),('harga_bulanan',p),('moving_average',ma)]:
    t.to_csv(root/'tables'/f'{name}.csv')
print(s.to_string()); print(quality.to_string()); print(delta.to_string()); print(pct.to_string()); print(spread.describe().to_string()); print(p.to_string()); print('MA',ma.to_string())
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
short=['Curah','Kemasan Bermerk 1','Kemasan Bermerk 2']; months=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
colors=['#26486a','#7b4541','#52735b']; fmt=FuncFormatter(lambda x,pos:f'{x:,.0f}'.replace(',','.'))
def save(fig,name):
    fig.tight_layout(); fig.savefig(root/'figures'/f'{name}.png',dpi=220,bbox_inches='tight'); plt.close(fig)
fig,ax=plt.subplots(figsize=(7,3.6))
for i,k in enumerate(labels): ax.plot(months,p[k],marker='o',label=short[i],color=colors[i],linewidth=1.7)
ax.set_ylabel('Harga (Rp/liter)'); ax.yaxis.set_major_formatter(fmt); ax.grid(axis='y',alpha=.25); ax.legend(loc='lower center',bbox_to_anchor=(.5,-.25),ncol=3,fontsize=8,frameon=False); save(fig,'tren')
fig,ax=plt.subplots(figsize=(7,3.3)); bars=ax.bar(short,s['mean'],color=colors,width=.55); ax.set_ylim(0,24000); ax.set_ylabel('Harga (Rp/liter)'); ax.yaxis.set_major_formatter(fmt); ax.bar_label(bars,labels=[f'{v:,.0f}'.replace(',','.') for v in s['mean']],padding=3); ax.grid(axis='y',alpha=.2); save(fig,'rata_rata')
fig,axes=plt.subplots(3,1,figsize=(7,5),sharex=True,sharey=True)
for i,ax in enumerate(axes):
    ax.bar(months[1:],delta.iloc[1:,i],color=colors[i]); ax.axhline(0,color='black',linewidth=.7); ax.set_title(short[i],loc='left',fontsize=10); ax.set_ylim(-800,450); ax.grid(axis='y',alpha=.2); ax.yaxis.set_major_formatter(fmt)
fig.supylabel('Perubahan (Rp/liter)',fontsize=10); save(fig,'perubahan')
fig,ax=plt.subplots(figsize=(7,3.4)); ax.boxplot([p[k] for k in labels],tick_labels=short,patch_artist=False); ax.set_ylabel('Harga (Rp/liter)'); ax.yaxis.set_major_formatter(fmt); ax.grid(axis='y',alpha=.2); save(fig,'distribusi')
fig,ax=plt.subplots(figsize=(7,3.3))
for i,k in enumerate(labels): ax.plot(months,ma[k],marker='o',label=short[i],color=colors[i]);
ax.set_ylabel('Harga (Rp/liter)'); ax.yaxis.set_major_formatter(fmt); ax.grid(axis='y',alpha=.2); ax.legend(loc='lower center',bbox_to_anchor=(.5,-.25),ncol=3,fontsize=8,frameon=False); save(fig,'moving_average')
