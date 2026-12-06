"""Ranked call list: score every flagged Free workspace 0-100 and give each a call priority and a one-line reason.
Usage: python rank2.py <workspaces.csv> <reply_intent_labels.csv> <out.csv>
Outcome columns (converted_to_paid, converted_plan, conversion_date) are dropped before scoring."""
import pandas as pd, sys
d=pd.read_csv(sys.argv[1]); r=pd.read_csv(sys.argv[2]); out=sys.argv[3]
X=d.drop(columns=['converted_to_paid','converted_plan','conversion_date'])
r['reply_received_date']=pd.to_datetime(r.reply_received_date)
dnc=set(r[r.do_not_contact].account_id)
last=r.sort_values(['reply_received_date','reply_id']).groupby('account_id').tail(1).set_index('account_id')
REPLY_PTS={'ready_to_buy':25,'evaluating':10,'wrong_contact':5,'not_now':0,'not_interested':0,'none':0}
SHORT={'ready_to_buy':'asking to buy','evaluating':'while evaluating','wrong_contact':'with a referral',
       'not_now':'"not now"','not_interested':'"not interested"'}
OPEN={'ready_to_buy':'open with the quote they asked for','evaluating':'answer their question and offer a demo',
      'wrong_contact':'ask for the person they named','not_now':'ask when to check back',
      'not_interested':'ask what changed since their no','none':''}
ORDER=['P1 Call now','P2 Email, then call','P3 Nurture','P4 Not ready','Do not contact','Education','Personal email']
def tier(v,cuts):
    for lo,p in cuts:
        if v>=lo: return p
    return 0
def pl(n,w): return f"{n} {w}" if n==1 else f"{n} {w}s"
rows=[]
for _,a in X.iterrows():
    aid=a.account_id; li=last.loc[aid] if aid in last.index else None
    intent=li.intent_label if li is not None else 'none'
    p=dict(seat_pts=0,wau_pts=0,teamspace_pts=0,integration_pts=0,pages_pts=0,pricing_pts=0)
    if a.domain_type=='company':
        p['seat_pts']=tier(a.company_domain_seats,[(20,35),(5,11)])
        p['wau_pts']=tier(a.weekly_active_users,[(20,20),(5,4)])
        p['teamspace_pts']=tier(a.teamspaces,[(5,15),(3,4)])
        p['integration_pts']=tier(a.integrations_connected,[(3,15)])
        p['pages_pts']=tier(a.pages_created_30d,[(300,10),(100,3)])
        p['pricing_pts']=5 if (a.pricing_page_visits_30d>=5 and a.company_domain_seats>=20) else 0
    usage=sum(p.values())
    reply_pts=REPLY_PTS[intent] if a.domain_type=='company' else 0
    if aid in dnc: pri='Do not contact'; score=0
    elif a.domain_type in ('university','k12_school'): pri='Education'; score=0
    elif a.domain_type=='personal': pri='Personal email'; score=0
    else:
        score=min(100,usage+reply_pts)
        pri='P1 Call now' if score>=70 else 'P2 Email, then call' if score>=40 else 'P3 Nurture' if score>=15 else 'P4 Not ready'
    team=f"{pl(a.company_domain_seats,'seat')}, {pl(a.weekly_active_users,'weekly user')}, {pl(a.integrations_connected,'integration')}"
    rep=f"; replied {SHORT[intent]} ({li.reply_received_date:%d %b})" if li is not None else ''
    if pri=='Do not contact': why="Asked to be removed from outreach: never call or email."
    elif pri=='Education': why=f"School domain ({a.company_domain}); schools converted 0 of 227, so no rep time."
    elif pri=='Personal email': why=f"Personal email ({a.company_domain}); personal workspaces converted 0 of 307, so no rep time."
    else:
        verb={'P1 Call now':'Call','P2 Email, then call':'Email first','P3 Nurture':'Automated nurture','P4 Not ready':'Not ready'}[pri]
        why=f"{verb}: {team}{rep}"
        if pri in ('P1 Call now','P2 Email, then call') and OPEN[intent]: why+=f"; {OPEN[intent]}"
        elif pri=='P3 Nurture' and intent=='ready_to_buy': why+='; send pricing by email'
        why+='.'
    rows.append(dict(account_id=aid,call_score=score,call_priority=pri,reason=why,usage_points=usage,reply_points=reply_pts,
        latest_reply_label='' if intent=='none' else intent,latest_reply_date=li.reply_received_date.date().isoformat() if li is not None else '',
        do_not_contact=aid in dnc,**p))
R=pd.DataFrame(rows).merge(X,on='account_id')
R['_o']=R.call_priority.map({k:i for i,k in enumerate(ORDER)})
R=R.sort_values(['call_score','_o','weekly_active_users','company_domain_seats'],ascending=[False,True,False,False]).reset_index(drop=True)
R.insert(0,'rank',range(1,len(R)+1))
cols=['rank','call_score','call_priority','reason','account_id','workspace_name','company_domain','domain_type','industry','country','rep_owner',
 'usage_points','reply_points','latest_reply_label','latest_reply_date','do_not_contact',
 'seat_pts','wau_pts','teamspace_pts','integration_pts','pages_pts','pricing_pts',
 'company_domain_seats','weekly_active_users','teamspaces','integrations_connected','pages_created_30d','pricing_page_visits_30d','last_active_date']
R[cols].to_csv(out,index=False)
