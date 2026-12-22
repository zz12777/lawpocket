"""從全國法規資料庫開放資料（中文法規_法律資料檔 FalV.xml）產生 laws.js。

下載：https://data.gov.tw/dataset/18289（法務部，政府資料開放授權條款－第1版，每月更新）
用法：python3 tools/build_laws.py 路徑/FalV.xml
輸出：laws.js（與 index.html 放在同一層）
要增減收錄的法規，改下方 LAWS 清單即可。
"""
import json, re, sys, xml.etree.ElementTree as ET
from pathlib import Path

# 收錄範圍：創作者、自由工作者、一人公司最常用到的法律
LAWS = ['民法', '著作權法', '商標法', '營業秘密法', '消費者保護法', '個人資料保護法', '公平交易法',
        '民事訴訟法', '鄉鎮市調解條例', '法律扶助法', '勞動基準法', '商業登記法', '公司法']

def main(src):
    root = ET.parse(src).getroot()
    m = re.match(r'(\d+)/(\d+)/(\d+)', root.get('UpdateDate', ''))
    update = f'{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}' if m else ''
    laws = {}
    for law in root.findall('法規'):
        name = (law.findtext('法規名稱') or '').strip()
        if name not in LAWS or (law.findtext('廢止註記') or '').strip():
            continue
        pcode = (law.findtext('法規網址') or '').split('pcode=')[-1].strip()
        arts, chap = [], ''
        for el in law.find('法規內容'):
            if el.tag == '編章節':
                chap = re.sub(r'\s+', ' ', el.text or '').strip()
            elif el.tag == '條文':
                no = re.sub(r'\s+', '', el.findtext('條號') or '')          # 例：第247-1條
                flno = re.sub(r'^第|條$', '', no)                           # 例：247-1
                arts.append([flno, chap, (el.findtext('條文內容') or '').strip()])
        laws[name] = {'pcode': pcode, 'date': (law.findtext('最新異動日期') or '').strip(), 'arts': arts}
    missing = [n for n in LAWS if n not in laws]
    if missing:
        sys.exit(f'找不到：{missing}')
    data = {'update': update, 'source': '全國法規資料庫開放資料（法務部，政府資料開放授權條款－第1版）',
            'laws': [{'name': n, **laws[n]} for n in LAWS]}
    out = Path(__file__).resolve().parent.parent / 'laws.js'
    out.write_text('// 自動產生，請勿手改。來源與產生方式見 tools/build_laws.py\nwindow.LAW_FULL = '
                   + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    total = sum(len(v['arts']) for v in laws.values())
    print(f'資料日期 {update}，{len(laws)} 部法律、{total} 條，寫入 {out}（{out.stat().st_size/1e6:.2f} MB）')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'FalV.xml')
