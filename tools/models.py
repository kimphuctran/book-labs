"""Build the parameter grids used by the standalone labs from the Python models."""
import csv, subprocess, sys, tempfile
from pathlib import Path
from itertools import product

ROOT=Path(__file__).resolve().parents[1]
# Each axis has a Python argument, an on-screen label, options and a default.
# Metrics specify the CSV key, label, unit, multiplier and decimal places.
def axis(key,label,values,default):
    return [key,label,values,default]
def metric(key,label,unit='',scale=1,decimal=2):
    return [key,label,unit,scale,decimal]
def pct(k,n):return metric(k,n,'%',100,2)
def whole(k,n):return metric(k,n,'',1,0)

def spec(slug):
    if slug=='human-ai-co-adaptation':
        return ([axis('cases','Practice days',[4,8,12,16,20,24,28,32,36,40,44,48],24),axis('gap','Extra days without practice',[0,3,7,14,30,60],7)],
          [pct('delayed','Delayed accuracy'),pct('assisted','Assisted accuracy'),pct('transfer','Transfer accuracy'),pct('next_day','Next-day accuracy')], 'schedule',
          'Knowledge starts at 32%. Guided trainees attempt a case before consulting AI with probability 0.85, versus 0.20 for direct advice. The assumed daily decay is 2%.')
    if slug=='reliable-ai-systems':
        return ([axis('shift','Ambient change at D (°C)',list(range(-8,25,2)),12),axis('cooling','Cooling multiplier at D',[0.5,0.75,1,1.25,1.5],1)],
          [metric('heat_rmse','Heat model RMSE',' °C',1,3),metric('raw_rmse','Raw model RMSE',' °C',1,3),metric('persistence_rmse','Persistence RMSE',' °C',1,3)],'site',
          'Each site has 80 test readings. Lower root mean squared error (RMSE) means a closer one-minute forecast. The heat model uses the difference between ambient and machine temperature.')
    if slug=='raids-2026':
        return ([axis('budget','Review slots',[0,5,10,15,20,25,30,35,40,45,50,55,60,65,70,74],30),axis('fee','Cost per review',[0,0.1,0.25,0.5,1,2],0.1)],
          [metric('expected_cost','Total expected cost'),metric('expected_errors','Expected errors'),whole('used','Reviews used')],'rule',
          'There are 74 decisions. Each check takes one slot. The benefit rule reviews only cases where expected error cost avoided exceeds the fee. The uncertainty rule fills slots in order of model error probability.')
    if slug=='explainable-anomalies':
        return ([axis('threshold','Review threshold (points)',[1,2,3,4,5,6,7,8,9,10,11,12,14,16,20,25,30,40,55,65],9)],
          [metric('score','Anomaly score',' pts'),metric('temp_points','Temperature term',' pts'),metric('vib_points','Vibration term',' pts')],'case',
          'A score reaching the threshold triggers review. Compare each reading twice. Fixed assumes half load and adjusted uses the observed load. Temperature and vibration residuals are scaled by 2 °C and 0.25 mm/s.')
    if slug=='raids-2024':
        return ([axis('share-a','Lots from plant A (%)',list(range(5,100,5)),50),axis('gap','Group offset (points)',[0,2,4,6,8,10],8)],
          [metric('ece','Calibration error',' pp',100),metric('brier','Brier score','',1,4),whole('events','Observed events')],'site',
          'There are 50,000 lots in five equally frequent score bins. A is above each forecast and B is below it. Calibration error averages the absolute gaps across bins, in percentage points.')
    if slug=='industry-5':
        return ([axis('penalty','Penalty per heavy pair',[0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,9,10],6),axis('setup','Changeover time (units)',[0,1,2,3,4],1)],
          [metric('objective','Weighted cost'),whole('tardiness','Total tardiness'),whole('finish','Finish time'),whole('heavy_pairs','Heavy pairs')],'order',
          'One time unit is ten minutes. Weighted cost adds the heavy-pair penalty to total tardiness. Job codes show the processing order. The first schedule minimises this cost, using fewer heavy pairs to break a tie.')
    if slug=='safety-reliability':
        return ([axis('miss-cost','Cost per missed fault',[1,5,10,25,50,75,100,150,200,300,500,750,1000],100),axis('demand','Fault probability',[0.001,0.005,0.01,0.02,0.05,0.1],0.01)],
          [metric('loss_per_10000','Loss per 10,000 lots'),metric('miss_given_demand','Miss rate on faults','%',100,4),metric('trip_given_normal','False alarm rate','%',100,5)],'votes_required',
          'The vote label gives the minimum number of alerts and the total channels. The shared fraction is the proportion of each channel’s errors due to a common shock. This classroom cost model cannot certify engineering safety.')
    if slug=='saseiot-2023':
        return ([axis('loss','Packet loss probability',[0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.08,0.1,0.15,0.2],0.05),axis('window','Consecutive misses for outage',[2,3,4,5,6,8],4)],
          [metric('p_any_outage','Outage probability','%',100,5),pct('p_loss_after_loss','Loss after loss'),pct('p_loss_after_success','Loss after success')],'persistence',
          'Labels show persistence, the probability of copying the previous link state. Otherwise a fresh state is drawn at the selected loss rate. Each bar uses the same marginal loss probability over 120 transmissions.')
    if slug=='smart-manufacturing':
        return ([axis('capacity','Inspection slots',list(range(10)),3),axis('risk-factor','Actual risk multiplier',[0.25,0.5,0.75,1,1.25,1.5,2],1)],
          [metric('total_cost','Expected cost'),metric('expected_escapes','Expected escapes'),metric('escape_cost','Escape cost'),metric('review_cost','Review cost')],'policy',
          'Inspection prevents a defective lot escaping. Ranking uses the original estimates. The multiplier changes only the evaluation probabilities, capped at one. Savings-based allocation may leave slots open.')
    if slug=='graphical-models':
        return ([axis('prior','Prior defect probability',[0.001,0.002,0.005,0.01,0.015,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.10],0.02)],
          [metric('break_even_fee','Maximum fee'),pct('post_b_alarm','Risk after B alarms'),metric('cost_with_b','Cost before fee')],'copy',
          'Labels show how often B copies A. Inspection costs 4 units and a missed defect costs 50. The maximum fee is the reduction in expected cost after A has raised an alarm.')
    if slug=='control-charts':
        return ([axis('shift','Upward shift (σ)',[0.05,0.1,0.2,0.25,0.3,0.4,0.5,0.6,0.75,0.9,1,1.25,1.5,2,2.5,3],0.75)],
          [metric('mean_capped','Capped mean run length'),metric('mc_se','Monte Carlo SE'),whole('censored','Censored trials')],'chart',
          'The first pair of bars is the in-control reference. The second pair follows an immediate shift. There are 1,000 trials per condition. A censored trial contributes the horizon of 2,000.')
    raise ValueError(slug)

def generate(slug):
    axes,metrics,label,context=spec(slug)
    table={}
    with tempfile.TemporaryDirectory() as tmp:
        csvname=Path(tmp)/'results.csv'
        for point in product(*(a[2] for a in axes)):
            options=[x for a,value in zip(axes,point) for x in ('--'+a[0],str(value))]
            subprocess.run([sys.executable,'lab.py',*options,'--csv',str(csvname)],cwd=ROOT/slug,check=True,stdout=subprocess.DEVNULL)
            with csvname.open(encoding='utf-8',newline='') as f:
                rows=list(csv.reader(f))
            assert all(m[0] in rows[0] for m in metrics) and label in rows[0]
            key=','.join(str(a[2].index(x)) for a,x in zip(axes,point))
            table[key]=rows[1:]
    return dict(axes=axes,metrics=metrics,label=label,context=context,header=rows[0],table=table)
