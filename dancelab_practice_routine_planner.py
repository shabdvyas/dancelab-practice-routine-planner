"""Practice Routine Planner - balanced weekly dance training plans."""
from collections import defaultdict

CATEGORIES={"Technique":0.30,"Choreography":0.30,"Conditioning":0.15,"Flexibility":0.10,"Freestyle":0.15}
DRILLS={
 "Technique":["pliés & tendus","turn drills","footwork ladders","isolation combos"],
 "Choreography":["learn 8 counts","clean transitions","full-out runs","mirror work"],
 "Conditioning":["core circuit","jump training","ankle strength","cardio groove"],
 "Flexibility":["hip openers","hamstring flow","back mobility","split progression"],
 "Freestyle":["cypher rounds","musicality games","texture exploration","battle prep"],
}

def plan_week(minutes_per_day=60, days=5, week_number=1):
    deload = week_number % 4 == 0
    factor = 0.6 if deload else 1.0
    plan=[]
    for day in range(days):
        blocks=[]
        for i,(cat,share) in enumerate(CATEGORIES.items()):
            mins=round(minutes_per_day*share*factor/5)*5
            drill=DRILLS[cat][(day+i)%len(DRILLS[cat])]
            blocks.append((cat,drill,mins))
        plan.append(blocks)
    return plan, deload

def summarise(plan):
    totals=defaultdict(int)
    for day in plan:
        for cat,_,mins in day: totals[cat]+=mins
    return dict(totals)

def demo():
    print("=== Practice Routine Planner ===")
    for week in (1,4):
        plan,deload=plan_week(60,5,week)
        print(f"\nWeek {week}{' (DELOAD -60% volume)' if deload else ''}:")
        for d,blocks in enumerate(plan,1):
            total=sum(m for _,_,m in blocks)
            print(f" Day {d} ({total} min): " + ", ".join(f"{c} {m}m [{dr}]" for c,dr,m in blocks))
        totals=summarise(plan)
        print(" Weekly totals:", totals, "| grand total", sum(totals.values()), "min")

if __name__=="__main__":
    demo()
