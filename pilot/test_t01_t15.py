from copy import deepcopy

# Syntetické identifikátory. U1 je účet uvažovaný k deaktivaci.
users = ['U1','U2','U3','U4','U5']
stations = {'PC01':'complete','PC02':'complete','PC03':'unavailable'}
jobs = [('S01','PC02','Export faktur','U1'),
        ('S02','SRV01','Měsíční uzávěrka','U1'),
        ('S03','SRV02','Vlastník SQL jobu','U1'),
        ('S05','PC01','Jiná služba','U2')]
admins = {'ERP':{'U1'},'Archiv':{'U1','U2'}}
def impact(uid):
    hits = {key for key,host,job,owner in jobs if owner == uid}
    others = {app:sorted(ids-{uid}) for app,ids in admins.items() if uid in ids}
    return sorted(hits), others, sorted(h for h,s in stations.items() if s!='complete')
inputs = deepcopy((users,stations,jobs,admins))
result = impact('U1')
assert result == (['S01','S02','S03'],{'ERP':[],'Archiv':['U2']},['PC03'])
assert impact('U2') == (['S05'],{'Archiv':['U1']},['PC03'])
assert inputs == (users,stations,jobs,admins)
print('T01',result)

# Každá dvojice znamená člen -> skupina. Cyklus A/B je záměrný.
edges = [('U1','A'),('A','B'),('B','A'),('B','Vyroba'),
         ('U3','Vyroba'),('U3','Zakaz'),('U4','Sprava')]
def token(u):
    seen = {u,'Everyone','Ctenari'}
    todo = list(seen)
    while todo:
        x = todo.pop()
        for member,group in edges:
            if x == member and group not in seen:
                seen.add(group)
                todo.append(group)
    return seen

share = [('E1','+','Everyone','R'),('E2','+','Vyroba','RW'),
         ('E3','+','Sprava','RWD')]
ntfs = [('F1','-','Zakaz','R'),('F2','+','Ctenari','R'),
        ('F3','+','Vyroba','W'),('F4','+','Sprava','RWD')]
original = deepcopy((share,ntfs))
after = [ace for ace in share if ace[0]!='E1']
def allows(acl,ids,op):
    for key,sign,group,rights in acl:
        if group in ids and op in rights:
            return sign=='+'
    return False

def evaluate(u,acl,fs=ntfs):
    if u=='U5' or fs is None or acl is None:
        return '???'
    ids = token(u)
    return ''.join(op if allows(acl,ids,op) and allows(fs,ids,op) else '-'
                   for op in 'RWD')

expected = {'U1':('RW-','RW-'),'U2':('R--','---'),'U3':('-W-','-W-'),
            'U4':('RWD','RWD'),'U5':('???','???')}
actual = {u:(evaluate(u,share),evaluate(u,after)) for u in users}
assert expected == actual
assert evaluate('U4',after,None)=='???'
assert evaluate('U4',None)=='???'
assert 'Everyone' in token('U2') and 'Vyroba' in token('U1')
assert (share,ntfs)==original
assert sum(y=='?' for pair in actual.values() for word in pair for y in word)==6
print('T15',actual)
