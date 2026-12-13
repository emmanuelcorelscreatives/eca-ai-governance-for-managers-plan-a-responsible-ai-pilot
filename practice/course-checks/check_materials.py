"""Offline original-lesson arithmetic and missing-input reference checks."""
import csv
from decimal import Decimal as D
from fractions import Fraction as F
from math import isfinite
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def finite_number(value):
    """A bounded measurement, not a boolean or NaN/Infinity sentinel."""
    if isinstance(value, bool):
        return False
    if isinstance(value, D):
        return value.is_finite()
    if isinstance(value, (int, F)):
        return True
    return isinstance(value, float) and isfinite(value)


def active_minutes(eligible, sent, phases):
    if eligible != 'Yes' or sent is None or len(phases) != 5:
        return None
    if any(not finite_number(x) or x < 0 for x in phases):
        return None
    total = sum(phases)
    return total if finite_number(total) else None


def elapsed_minutes(start, finish):
    if not all(finite_number(x) for x in (start, finish)):
        return None
    if finish < start:
        return None
    minutes = (finish-start)*1440
    return round(minutes, 1) if finite_number(minutes) else None


def rubric20(scores):
    if len(scores) != 4 or any(type(x) is not int or x not in (0, 1, 2) for x in scores):
        return None
    return sum(scores) >= 7 and all(scores[i] > 0 for i in (0, 2, 3))


def segment(eligible, measured, outcomes, minutes=False):
    if any(x is None or isinstance(x, bool) for x in (eligible, measured, outcomes)):
        return None
    try:
        e, n, a = F(eligible), F(measured), F(outcomes)
    except (ValueError, TypeError, ZeroDivisionError):
        return None
    if e.denominator != 1 or n.denominator != 1 or not 0 < n <= e or a < 0:
        return None
    if not minutes and (a.denominator != 1 or a > n):
        return None
    return a/n


def check_examples():
    with Path(__file__).with_name('lesson10-costs.tsv').open(newline='') as f:
        costs = list(csv.DictReader(f, delimiter='\t'))
    assert len(costs) == 13
    total = D(0); new = D(0)
    for line in costs:
        amount = D(line['Quantity'])*D(line['Rate'])*D(line['Cycles'])
        assert amount == D(line['Cost'])
        total += amount
        if line['Budget type'] == 'New spend':
            new += amount
    assert (total, new, total-new) == (D('5388.50'), D(406), D('4982.50'))
    correction = D(240)*D('.4')*D(8)/60*60
    assert correction == 768 and total-480+correction == D('5676.50')
    print('L10: total5388.50; new406; staff4982.50; sensitivity5676.50')
    scenarios = [(300, F(7), F(1)), (200,F(7),F(1)), (300,F(9),F(1)),
                 (300,F('8.5'),F(1)), (300,F(7),F('.6'))]
    expected = [(-270,15),(-420,10),(-570,5),(-495,F('7.5')),(-450,9)]
    for (cases, minutes, usable), (net, hours) in zip(scenarios, expected):
        available = cases*(10-minutes)/60*usable
        assert available == hours and available*30-720 == net
    assert F(480+160+80,40) == 18 and F(36,40) == F(9,10)
    assert (800+120+300+260,1200+220+450+360)==(1480,2230)
    theoretical = [F(200)*(18-x)/60 for x in (17,15,13)]
    assert theoretical == [F(10,3),F(10),F(50,3)]
    assert [x*y for x,y in zip(theoretical,(F(0),F('.5'),F('.75')))] == [0,F(5),F('12.5')]
    print('L11/L12: all five value scenarios, baseline, costs and capacity reconcile')
    resource = next(ROOT.glob('modules/04/lessons/24*/resources/*'))
    rows = [line.split(' | ') for line in resource.read_text().splitlines() if line.startswith(tuple(f'A{i:02} |' for i in range(1,7)))]
    assert len(rows)==6
    assert sum(x[2]=='2' for x in rows)==5 and sum(x[3]=='2' for x in rows)==4
    assert (sum(int(x[4]) for x in rows),sum(int(x[5]) for x in rows))==(53,50)
    assert sum(x[6]=='Yes' for x in rows)==1 and sum(x[7]=='Yes' for x in rows)==0
    assert F(50,53)>F(9,10)
    print('L24: six-case totals53/50; quality5/6 vs4/6; one critical draft; no live acceptance')
    assert sum(F(w,100)*F(x,4) for w,x in zip((25,25,25,20,5),(3,3,3,3,4)))==F('0.7625')
    assert active_minutes('Yes',1,[2,10,3,0,1])==16
    assert active_minutes('Yes',1,[2,None,3,0,1]) is None
    assert elapsed_minutes(45000,F(45000)+F(30,1440))==30
    assert rubric20([2,1,2,2]) is True and rubric20([2,2,0,2]) is False
    assert segment(10,8,6)==F(3,4) and segment(10,9,45,minutes=True)==5
    print('PASS: original-lesson arithmetic and guarded-record reference checks')


if __name__ == '__main__':
    check_examples()
