import os, json
base='data/models'
results=[]
for root, dirs, files in os.walk(base):
    for f in files:
        if f=='delia.json':
            path=os.path.join(root,f)
            try:
                d=json.load(open(path))
            except Exception as e:
                continue
            first_timeline=None
            tl=d.get('timeline')
            if isinstance(tl,list) and tl:
                first_timeline=tl[0].get('date')
            results.append((path,d.get('season_start_date'),d.get('first_weather_date_used') or first_timeline,d.get('latest_weather_date'), d.get('current_cumulative_dd')))

for item in sorted(results):
    print(item)
