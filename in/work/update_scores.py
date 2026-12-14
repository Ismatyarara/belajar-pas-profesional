from pathlib import Path

p = Path('outputs/index.html')
s = p.read_text(encoding='utf-8')
css_old = '.result-top p+p{margin-top:8px}.tips{padding-left:22px;color:#34445d}'
css_new = '.result-top p+p{margin-top:8px}.score-list{display:grid;gap:13px;margin:18px 0 24px}.score-row{display:grid;grid-template-columns:1fr auto;gap:7px 14px;align-items:center}.score-label{font-weight:720;color:#34445d}.score-value{font-size:13px;font-weight:750;color:#52617a}.score-track{grid-column:1/-1;height:10px;background:#edf1f8;border-radius:99px;overflow:hidden}.score-bar{height:100%;border-radius:99px;background:linear-gradient(90deg,#596df3,#39b99c)}.score-note{font-size:13px;color:var(--muted);margin-top:-12px;margin-bottom:22px}.tips{padding-left:22px;color:#34445d}'
if css_old not in s:
    raise SystemExit('Could not find score CSS location')
s = s.replace(css_old, css_new, 1)
start = s.index('const winnerHtml=winners.map')
end = s.index('<ul class="tips">', start)
old = s[start:end]
new = '''const winnerHtml=winners.map(k=>`<strong>${icons[k]} ${labels[k]}</strong>`).join(' dan ');const name=document.getElementById('name').value.trim();const result=document.getElementById('resultCard');const scoreRows=Object.keys(counts).map(k=>`<div class="score-row"><span class="score-label">${icons[k]} ${labels[k]}</span><span class="score-value">${counts[k]} dari 8</span><div class="score-track" role="img" aria-label="${labels[k]}: ${counts[k]} dari 8"><div class="score-bar" style="width:${counts[k]/8*100}%"></div></div></div>`).join('');const scoreNote=winners.length>1?`Skor tertinggi seri pada ${winners.map(k=>labels[k]).join(' dan ')}. Kamu mungkin nyaman memakai beberapa cara.`:`Skor tertinggi menunjukkan kecenderungan ${labels[winner]}. Coba tips ini dan lihat mana yang paling membantumu.`;result.innerHTML=`<div class="result-top"><div class="emoji">${winners.map(k=>icons[k]).join(' ')}</div><p>Hasil kuis untuk ${escapeHtml(name)}</p><h2>Kecenderunganmu: ${winnerHtml}</h2><p>Berikut rincian skor dari 8 jawabanmu.</p></div><h3>Rincian skor</h3><div class="score-list">${scoreRows}</div><p class="score-note">${scoreNote} Kuis ini refleksi ringan, bukan tes ilmiah.</p><h3>Ide belajar yang bisa dicoba</h3>'''
if old not in s:
    raise SystemExit('Could not find score block')
s = s.replace(old, new, 1)
p.write_text(s, encoding='utf-8')
print(f'Updated {p}: {len(s)} characters')
