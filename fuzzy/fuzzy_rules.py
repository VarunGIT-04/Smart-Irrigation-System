from skfuzzy import control as ctrl
def build_rules(v):
 e,s,r,u=v; rules=[
 ctrl.Rule(s['high'] & r['heavy'],u['none']),ctrl.Rule(s['high'] & r['moderate'],u['none']),ctrl.Rule(s['high'] & r['none'],u['low']),
 ctrl.Rule(s['low'] & r['none'] & e['high'],u['high']),ctrl.Rule(s['low'] & r['none'] & e['medium'],u['high']),ctrl.Rule(s['low'] & r['none'] & e['low'],u['medium']),
 ctrl.Rule(s['medium'] & r['none'] & e['high'],u['medium']),ctrl.Rule(s['medium'] & r['none'] & e['medium'],u['low']),ctrl.Rule(s['medium'] & r['none'] & e['low'],u['low']),
 ctrl.Rule(s['low'] & r['moderate'] & e['high'],u['medium']),ctrl.Rule(s['low'] & r['moderate'] & (e['medium'] | e['low']),u['low']),
 ctrl.Rule(s['low'] & r['heavy'],u['low']),ctrl.Rule(s['medium'] & r['heavy'],u['none']),ctrl.Rule(s['medium'] & r['moderate'],u['low'])]
 # Complete coverage for any residual overlap/gap, while specific rules contribute stronger activations.
 rules += [ctrl.Rule(s['low'] & e['high'],u['high']),ctrl.Rule(s['low'] & e['medium'],u['medium']),ctrl.Rule(s['low'] & e['low'],u['low']),ctrl.Rule(s['medium'] & e['high'],u['medium']),ctrl.Rule(s['medium'] & e['medium'],u['low']),ctrl.Rule(s['medium'] & e['low'],u['low']),ctrl.Rule(s['high'],u['low'])]
 return rules
