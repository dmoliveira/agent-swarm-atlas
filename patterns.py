"""Small deterministic coordination experiments. Run python3 patterns.py [1-18]."""
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
import sys


def vote():
    answers = ['A', 'B', 'B']
    winner, count = Counter(answers).most_common(1)[0]
    assert count > len(answers)/2 and winner == 'B'
    return f'{answers} -> {winner}. If A is correct the majority still loses.'


def debate():
    estimates = [17, 19]
    challenge = '3 * 6'
    revised = [3 * 6 for _ in estimates]
    assert revised == [18, 18]
    return f'{estimates} -> peers check {challenge} -> {revised}'


def mixture():
    layer = [set(['author', 'date']), set(['date', 'license'])]
    synthesis = set.union(*layer)
    assert len(synthesis) == 3
    return f'two proposals -> merged fields {sorted(synthesis)}'


def board():
    facts = {'package'}
    rules = [({'version'}, 'license'), ({'package'}, 'version')]
    trace = []
    while True:
        ready = [out for needs, out in rules if needs <= facts and out not in facts]
        if not ready:
            break
        trace.extend(ready)
        facts.update(ready)
    assert trace == ['version', 'license']
    return f'package enables {trace}'


def traces():
    trail = [0, 0]
    trail[1] += 2
    chosen = max(range(2), key=trail.__getitem__)
    trail = [x * 0.5 for x in trail]
    assert chosen == 1 and trail[1] == 1
    return f'follow marked route {chosen}, then decay marks to {trail}'


def auction():
    bids = {'fast': (9, 6), 'cheap': (7, 1)}
    def choose(weight):
        return max(bids, key=lambda x: bids[x][0] - weight*bids[x][1])
    assert choose(0) != choose(1)
    return f'quality only -> {choose(0)}, quality minus cost -> {choose(1)}'


def contract():
    proposals = {'a': 7, 'b': 3, 'c': None}
    offers = [k for k in proposals if proposals[k] is not None]
    award = min(offers, key=proposals.get)
    assert award == 'b'
    return f'call -> {proposals} -> award {award} -> {award} reports completion'


def evolve():
    pool = [1, 2]
    history = []
    for _ in range(3):
        parent = min(pool, key=lambda x: abs(4-x))
        history.append(parent)
        pool = [parent, parent-1, parent+1]
    assert history == [2, 3, 4]
    return f'select and mutate toward target 4 -> {history}'


def recursive():
    def solve(xs):
        if len(xs) == 1:
            return xs[0]
        mid = len(xs)//2
        return solve(xs[:mid]) + solve(xs[mid:])
    result = solve([2, 3, 5, 7])
    assert result == 17
    return f'two nested splits, four leaves -> sum {result}'


def actor():
    mailbox = deque([3, -1, 5])
    state = 0
    while mailbox:
        state += mailbox.popleft()
    assert state == 7
    return f'one owner handles three messages -> state {state}'


def pubsub():
    topics = {'ready': ['editor', 'logger'], 'error': ['operator']}
    inbox = {agent: ['ready'] for agent in topics['ready']}
    assert 'operator' not in inbox
    return f'publish ready -> {inbox}'


def memory():
    store = {}
    def write(version, value):
        store[('library', version)] = (value, 'reviewer')
    write(1, 'old')
    write(2, 'new')
    value, source = store['library', 2]
    assert value == 'new'
    return f'new session reads v2 -> {value} from {source}'


def review():
    candidate = lambda x: x*x
    counterexample = next(x for x in [2, 3] if candidate(x) != 2*x)
    assert counterexample == 3
    return f'square matches doubling at 2, reviewer rejects at {counterexample}'


def tournament():
    pool = ['A', 'B', 'C', 'D']
    score = dict(zip(pool, [3, 1, 4, 2]))
    rounds = []
    while len(pool) > 1:
        pool = [max(pair, key=score.get) for pair in zip(pool[::2], pool[1::2])]
        rounds.append(pool)
    assert pool == ['C']
    return f'pairwise knockout -> {rounds}'


def topology():
    def route(confidence):
        return ['draft'] + (['review'] if confidence < .8 else []) + ['editor']
    assert len(route(.5)) > len(route(.9))
    return f'low confidence {route(.5)}, high {route(.9)}'


def speculate():
    gate = Barrier(2, timeout=5)
    def predict():
        gate.wait()
        return {'a': 42}
    with ThreadPoolExecutor(1) as pool:
        future = pool.submit(predict)
        gate.wait()
        predicted = future.result()
    def resolve(actual):
        return predicted[actual] if actual in predicted else 'recompute'
    assert resolve('a') == 42 and resolve('b') == 'recompute'
    return f'read-only prefetch, match -> {resolve("a")}, miss -> {resolve("b")}'


def durable():
    import sqlite3
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as folder:
        path = folder + '/journal'
        db = sqlite3.connect(path)
        db.execute('create table done(step text primary key)')
        db.execute("insert into done values ('fetch')")
        db.commit()
        db.close()
        db = sqlite3.connect(path)
        remaining = [s for s in ['fetch','review'] if not db.execute(
            'select 1 from done where step=?', (s,)).fetchone()]
        db.close()
    assert remaining == ['review']
    return f'reopen journal -> pending {remaining}'


def learn():
    values = [[0., 0.], [0., 0.]]
    for actions in [(0, 1), (1, 1), (1, 1)]:
        reward = int(actions == (1, 1))
        for q, action in zip(values, actions):
            q[action] += .5*(reward-q[action])
    assert values == [[0., .75], [0., .75]]
    return f'shared reward -> two bandit value tables {values}'


if __name__ == '__main__':
    demos = [vote, debate, mixture, board, traces, auction, contract, evolve,
             recursive, actor, pubsub, memory, review, tournament, topology,
             speculate, durable, learn]
    if sys.argv[1:] and sys.argv[1:] not in [[str(n)] for n in range(1, 19)]:
        sys.exit('Run python3 patterns.py [1-18]')
    for n, demo in enumerate(demos, 1):
        if not sys.argv[1:] or int(sys.argv[1]) == n:
            print(f'{n:02} {demo.__name__} | {demo()}')
