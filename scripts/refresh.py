"""Refresh public contribution data and recent public repository activity. Stdlib only."""
import os, json, urllib.request, datetime, html, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
def request(url, payload=None):
    data = json.dumps(payload).encode() if payload else None
    req = urllib.request.Request(url, data=data, headers={'Authorization': 'Bearer '+os.environ['GITHUB_TOKEN'], 'Accept': 'application/vnd.github+json', 'Content-Type': 'application/json', 'User-Agent': 'engineering-observatory'})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.load(response)
    if isinstance(result, dict) and result.get('errors'):
        raise RuntimeError('GitHub GraphQL query failed; existing assets retained')
    return result

def render(calendar):
    weeks=calendar['weeks']; width=760; s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="170" viewBox="0 0 760 170"><rect width="760" height="170" rx="8" fill="#182f35"/>']
    palette=['#29423f','#355f4e','#4c9372','#78bf97','#a9ead0']
    for x,week in enumerate(weeks):
        for d in week['contributionDays']:
            count=d['contributionCount']; color=palette[min(4, 0 if count==0 else 1 if count<3 else 2 if count<6 else 3 if count<10 else 4)]
            s.append(f'<rect x="{20+x*13}" y="{39+d["weekday"]*13}" width="10" height="10" rx="2" fill="{color}"><title>{html.escape(d["date"])}: {count} contributions</title></rect>')
    date=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
    s.append(f'<text x="20" y="23" fill="#a9ead0" font-family="Arial" font-size="11">PUBLIC CONTRIBUTION LOG</text><text x="20" y="153" fill="#eef2e9" font-family="Arial" font-size="11">{calendar["totalContributions"]} contributions in API calendar · refreshed {date} UTC</text></svg>')
    return ''.join(s)
def main():
    user=os.environ.get('PROFILE_USER','hsandhu01')
    query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}}}}'
    result=request('https://api.github.com/graphql',{'query':query,'variables':{'login':user}})
    calendar=result['data']['user']['contributionsCollection']['contributionCalendar']
    events=request(f'https://api.github.com/users/{user}/events/public?per_page=50')
    rows=[]; seen=set()
    labels={'PushEvent':'Pushed code','ReleaseEvent':'Published a release','CreateEvent':'Created a ref','PullRequestEvent':'Pull request activity'}
    for event in events:
        name=event['repo']['name']; kind=event['type']
        if kind not in labels or name in seen or name==user+'/'+user: continue
        seen.add(name); rows.append(f'- {event["created_at"][:10]} · {labels[kind]} in [{name}](https://github.com/{name})')
        if len(rows)==4:break
    content='\n'.join(rows) or 'No recent public repository events returned by GitHub.'
    readme=ROOT/'README.md'; old=readme.read_text()
    new,count=re.subn(r'<!-- ACTIVITY:START -->.*?<!-- ACTIVITY:END -->','<!-- ACTIVITY:START -->\n'+content+'\n<!-- ACTIVITY:END -->',old,flags=re.S)
    if count!=1:raise RuntimeError('Expected exactly one activity block')
    experiments = [
        ("Turn the tide computer by hand", "Choose San Francisco and disengage one wheel. Watch its harmonic disappear from the trace.", "https://hsandhu01.github.io/old-brass-brains/"),
        ("Give an imaginary bird a voice", "Open the syrinx pad and change tension while keeping pressure steady. Listen for the pitch change.", "https://hsandhu01.github.io/aviarium/"),
        ("Replay a business decision", "Play a seeded market and explore the decision log in the replay console.", "https://venture-lab-hsandhu.sandhu007.chatgpt.site"),
    ]
    week_index = (datetime.datetime.now(datetime.timezone.utc).date().toordinal() - 1) // 7
    title, prompt, url = experiments[week_index % len(experiments)]
    spotlight = f"<!-- WEEK:START -->\n### {title}\n\n{prompt}\n\n[Try the experiment ↗]({url})\n<!-- WEEK:END -->"
    new, matches = re.subn(r"<!-- WEEK:START -->.*?<!-- WEEK:END -->", spotlight, new, flags=re.S)
    if matches != 1:
        raise RuntimeError("Expected exactly one weekly experiment block")
    graphic=render(calendar)
    # Prepare both outputs before replacing either. On API failure, keep last successful snapshot.
    (ROOT/'assets/contributions.svg').write_text(graphic)
    readme.write_text(new)
if __name__=='__main__': main()
