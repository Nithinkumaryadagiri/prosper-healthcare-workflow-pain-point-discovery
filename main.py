"""Healthcare Workflow Pain Point Discovery. Synthetic data only."""
def score_step(step):
    return round(step["monthly_volume"]/1000*(step["avg_delay_days"]*2+step["manual_minutes"]/10+step["error_rate"]*20),2)

def discover(steps):
    scored=[]
    for s in steps:
        item=dict(s); item["pain_score"]=score_step(s)
        item["opportunity"]="automate with voice agent plus human review" if s["error_rate"]>0.08 else "automate with voice agent"
        item["owner"]="product" if s["manual_minutes"]>=15 else "operations"
        scored.append(item)
    ranked=sorted(scored,key=lambda x:-x["pain_score"])
    return {"ranked":ranked,"top_opportunity":ranked[0] if ranked else None,
            "total_monthly_manual_hours":round(sum(s["monthly_volume"]*s["manual_minutes"]/60 for s in steps),1)}

def demo():
    steps=[
      {"workflow":"claims","step":"claim status calls","monthly_volume":8000,"avg_delay_days":3,"manual_minutes":12,"error_rate":0.05},
      {"workflow":"prior_auth","step":"requirement checks","monthly_volume":4000,"avg_delay_days":6,"manual_minutes":25,"error_rate":0.12},
      {"workflow":"eligibility","step":"coverage checks","monthly_volume":12000,"avg_delay_days":1,"manual_minutes":8,"error_rate":0.03},
      {"workflow":"scheduling","step":"appointment booking","monthly_volume":6000,"avg_delay_days":2,"manual_minutes":10,"error_rate":0.04},
    ]
    return discover(steps)

if __name__=='__main__':
    print(demo())
