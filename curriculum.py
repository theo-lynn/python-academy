"""The Python Academy curriculum - Python fundamentals for machine learning.

Each lesson is a dict:
    id           unique id, "m{module}_{n}"  (capstones end in "_ch")
    title        short title
    kind         "lesson" (default) or "challenge"
    concept      HTML walkthrough shown in the lesson pane
    example      runnable demo code (optional; hidden if empty)
    instructions HTML telling the learner what to build
    starter      code pre-filled in the editor
    solution     reference solution
    expects      variable the checker compares (default "result")
    setup        code run BEFORE the learner's code (provides "given" variables)
    check_code   code run AFTER the learner's code to exercise what they defined
                 and assign `result` (used to grade class/function exercises)
    provides     HTML note describing what's in the namespace
    hint         optional nudge

Audience: someone comfortable with variables, loops, if/else and simple
functions (e.g. from physics scripts) who wants the intermediate + OOP concepts
that machine-learning code relies on. Examples mix physics framing with the
occasional ML-flavoured motivation.
"""
from __future__ import annotations

MODULES = []


MODULES.append({
    "id": "m1",
    "title": "1 · Idioms & Gotchas",
    "summary": "The everyday Python habits that small scripts let you skip.",
    "lessons": [
        {
            "id": "m1_1",
            "title": "f-strings",
            "provides": "Given: <code>mass</code> = 2.0, <code>velocity</code> = 3.0",
            "setup": "mass = 2.0\nvelocity = 3.0",
            "concept": '''
<p>An <b>f-string</b> (formatted string literal) drops values straight into
text. Put an <code>f</code> before the quotes and wrap expressions in
<code>{ }</code>. A <code>:</code> inside the braces adds formatting -
<code>:.2f</code> means "2 decimal places", <code>:.1%</code> a percentage.</p>
<pre>name = "Ada"
f"{name} ran {3} sims"        # 'Ada ran 3 sims'
f"pi is about {3.14159:.2f}"  # 'pi is about 3.14'</pre>
''',
            "example": '''speed = 9.80665
print(f"g = {speed:.2f} m/s^2")
print(f"{0.8765:.1%} accuracy")''',
            "instructions": '''
<p>Using an f-string, build <code>result</code> = the text
<code>"KE = 9.0 J"</code>, where the number is the kinetic energy
<code>0.5 * mass * velocity**2</code> formatted to <b>1 decimal place</b>.</p>
''',
            "starter": "result = ...\nresult",
            "solution": 'result = f"KE = {0.5 * mass * velocity**2:.1f} J"',
            "hint": "Inside the braces: 0.5 * mass * velocity**2, then :.1f for one decimal.",
        },
        {
            "id": "m1_2",
            "title": "Truthiness",
            "provides": "Given: <code>items</code> = [0, 7, '', 'go', [], [1, 2], None]",
            "setup": "items = [0, 7, '', 'go', [], [1, 2], None]",
            "concept": '''
<p>Every Python value is either "truthy" or "falsy" in a boolean context.
<b>Falsy</b>: <code>0</code>, <code>0.0</code>, <code>""</code>, empty
containers (<code>[]</code>, <code>{}</code>, <code>()</code>),
<code>None</code> and <code>False</code>. Everything else is truthy.</p>
<p>This is why <code>if my_list:</code> means "if the list is non-empty" -
idiomatic Python rarely writes <code>if len(my_list) > 0:</code>.</p>
''',
            "example": '''for v in [0, 42, "", "x", [], None]:
    print(v, "->", bool(v))''',
            "instructions": '''
<p>Build <code>result</code>: a list of booleans, one per item in
<code>items</code>, giving each item's truthiness (use <code>bool(x)</code>).</p>
''',
            "starter": "result = []\nfor x in items:\n    result.append(...)\nresult",
            "solution": "result = []\nfor x in items:\n    result.append(bool(x))",
            "hint": "bool(x) returns True/False following the truthiness rules.",
        },
        {
            "id": "m1_3",
            "title": "is vs ==",
            "provides": "Given: <code>a = [1, 2, 3]</code>, <code>b = [1, 2, 3]</code>, <code>c = a</code>",
            "setup": "a = [1, 2, 3]\nb = [1, 2, 3]\nc = a",
            "concept": '''
<p><code>==</code> asks "are these <b>equal in value</b>?".
<code>is</code> asks "are these <b>the very same object</b> in memory?".</p>
<p><code>a</code> and <code>b</code> hold equal lists, but they are two separate
objects. <code>c = a</code> makes <code>c</code> another name for the same
object as <code>a</code>. Use <code>is</code> only for <code>None</code> checks
(<code>x is None</code>) and identity - never for comparing values.</p>
''',
            "example": '''x = [1, 2]
y = [1, 2]
print(x == y, x is y)   # True False''',
            "instructions": '''
<p>Build <code>result</code> = the tuple
<code>(a == b, a is b, a is c)</code>.</p>
''',
            "starter": "result = ...\nresult",
            "solution": "result = (a == b, a is b, a is c)",
            "hint": "Equal values but different objects; c is the same object as a.",
        },
        {
            "id": "m1_4",
            "title": "Mutability & aliasing",
            "provides": "Given: <code>original</code> = [10, 20, 30]",
            "setup": "original = [10, 20, 30]",
            "concept": '''
<p>The classic beginner bug. Assignment <b>never copies</b> a list -
<code>b = a</code> just makes a second name for the same list, so mutating one
mutates the other.</p>
<pre>a = [1, 2, 3]
b = a
b.append(99)
print(a)        # [1, 2, 3, 99]  <-- surprise!</pre>
<p>To get an independent copy, use <code>a.copy()</code> or <code>list(a)</code>.
This bites constantly in ML when you accidentally share data between
train/test splits.</p>
''',
            "example": '''a = [1, 2, 3]
b = a.copy()
b.append(99)
print("a:", a, " b:", b)''',
            "instructions": '''
<p>Make a <b>copy</b> of <code>original</code>, append <code>40</code> to the
copy, and leave <code>original</code> untouched. Set <code>result</code> =
<code>original</code> (it should still be <code>[10, 20, 30]</code>).</p>
''',
            "starter": "# copy first, then append to the copy\nresult = original\nresult",
            "solution": "copy = original.copy()\ncopy.append(40)\nresult = original",
            "hint": "If you append to original itself (or an alias), this check fails. Copy with original.copy().",
        },
        {
            "id": "m1_5",
            "title": "Unpacking & star",
            "provides": "Given: <code>readings</code> = [3, 1, 4, 1, 5, 9]",
            "setup": "readings = [3, 1, 4, 1, 5, 9]",
            "concept": '''
<p>You can assign several names at once, and swap without a temp variable:</p>
<pre>x, y = 1, 2
x, y = y, x          # swap</pre>
<p>A <b>star</b> target soaks up the middle (or the rest):</p>
<pre>first, *middle, last = [10, 20, 30, 40]
# first=10, middle=[20, 30], last=40</pre>
''',
            "example": '''head, *tail = [1, 2, 3, 4]
print(head, tail)''',
            "instructions": '''
<p>Using star unpacking on <code>readings</code>, build <code>result</code> =
the tuple <code>(first, middle, last)</code> where <code>first</code> is the
first element, <code>last</code> the last, and <code>middle</code> a list of
everything in between.</p>
''',
            "starter": "first, *middle, last = ...\nresult = (first, middle, last)\nresult",
            "solution": "first, *middle, last = readings\nresult = (first, middle, last)",
            "hint": "first, *middle, last = readings",
        },
        {
            "id": "m1_6",
            "title": "Slicing",
            "provides": "Given: <code>data</code> = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]",
            "setup": "data = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]",
            "concept": '''
<p>Slicing is <code>seq[start:stop:step]</code> - <code>stop</code> is
exclusive, any part is optional.</p>
<pre>data[2:5]     # items 2,3,4
data[:3]      # first three
data[-2:]     # last two
data[::2]     # every second item
data[::-1]    # reversed</pre>
''',
            "example": '''nums = [10, 20, 30, 40, 50]
print(nums[1:4])
print(nums[::-1])''',
            "instructions": '''
<p>Using a slice, build <code>result</code> = every <b>second</b> element of
<code>data</code> starting at index 0 (i.e. <code>[0, 2, 4, 6, 8]</code>).</p>
''',
            "starter": "result = data[...]\nresult",
            "solution": "result = data[::2]",
            "hint": "A step of 2: data[::2].",
        },
        {
            "id": "m1_ch",
            "title": "Challenge · Reading summary",
            "kind": "challenge",
            "provides": "Given: <code>samples</code> = [2.0, 4.0, 6.0, 8.0, 10.0]",
            "setup": "samples = [2.0, 4.0, 6.0, 8.0, 10.0]",
            "concept": '''
<p><b>The brief.</b> You are sketching a quick-look summary of a downsampled
signal - without disturbing the original readings.</p>
<p>No walk-through. Combine slicing, star-unpacking, <code>len</code> and an
f-string. Everything came from Module 1.</p>
<p><b>Done when</b> <code>result</code> is the string
<code>"first=2.0, last=10.0, n=3"</code>, built from <i>every other</i> sample.</p>
''',
            "example": "",
            "instructions": '''
<p>Take every second value of <code>samples</code> (giving
<code>[2.0, 6.0, 10.0]</code>), then build <code>result</code> = the f-string
<code>"first=2.0, last=10.0, n=3"</code> using the first and last of that subset
and how many elements it has. Do not mutate <code>samples</code>.</p>
''',
            "starter": "# slice every other sample, unpack first/last, count, format\nresult = ...\nresult",
            "solution": 'subset = samples[::2]\nfirst, *_, last = subset\nresult = f"first={first}, last={last}, n={len(subset)}"',
            "hint": "subset = samples[::2]; then first, *_, last = subset; then an f-string with len(subset).",
        },
    ],
})

MODULES.append({
    "id": "m2",
    "title": "2 · Collections",
    "summary": "Lists, tuples, dicts and sets - and when to reach for each.",
    "lessons": [
        {
            "id": "m2_1",
            "title": "List methods",
            "provides": "Given: <code>stack</code> = [1, 2, 3]",
            "setup": "stack = [1, 2, 3]",
            "concept": '''
<p>Lists are ordered, mutable sequences. Key methods mutate the list
<b>in place</b> (and return <code>None</code>):</p>
<pre>xs.append(v)       # add to the end
xs.insert(i, v)    # insert before index i
xs.pop()           # remove & return the last
xs.remove(v)       # remove first matching value</pre>
''',
            "example": '''xs = [2, 3]
xs.append(4)
xs.insert(0, 1)
print(xs)          # [1, 2, 3, 4]''',
            "instructions": '''
<p>Starting from <code>stack</code>: append <code>4</code>, then insert
<code>0</code> at the front (index 0). Set <code>result</code> =
<code>stack</code> (it should be <code>[0, 1, 2, 3, 4]</code>).</p>
''',
            "starter": "# append, then insert at the front\nresult = stack\nresult",
            "solution": "stack.append(4)\nstack.insert(0, 0)\nresult = stack",
            "hint": "stack.append(4) then stack.insert(0, 0).",
        },
        {
            "id": "m2_2",
            "title": "Tuples",
            "provides": "Given: <code>point</code> = (3, 4)",
            "setup": "point = (3, 4)",
            "concept": '''
<p>A <b>tuple</b> is an immutable sequence - you cannot change it after
creation. They are perfect for fixed records (an x,y point, an RGB colour) and
are what functions use to return several values at once.</p>
<pre>p = (3, 4)
x, y = p          # unpack
# p[0] = 9        # TypeError - tuples are immutable</pre>
''',
            "example": '''color = (255, 128, 0)
r, g, b = color
print(r, g, b)''',
            "instructions": '''
<p>Unpack <code>point</code> into <code>x</code> and <code>y</code>, then build
<code>result</code> = the tuple <code>(x, y, x + y)</code> (so
<code>(3, 4, 7)</code>).</p>
''',
            "starter": "x, y = point\nresult = ...\nresult",
            "solution": "x, y = point\nresult = (x, y, x + y)",
            "hint": "Unpack then build a 3-tuple.",
        },
        {
            "id": "m2_3",
            "title": "Dictionaries",
            "provides": "Given: <code>prices</code> = {'widget': 9.99, 'gadget': 19.5}",
            "setup": "prices = {'widget': 9.99, 'gadget': 19.5}",
            "concept": '''
<p>A <b>dict</b> maps keys to values - the workhorse of Python. Index with
<code>d[key]</code>, add/overwrite with <code>d[key] = value</code>, and use
<code>d.get(key, default)</code> to look something up <i>without</i> crashing
when the key is missing.</p>
<pre>d["new"] = 1
d.get("missing", 0)    # 0 instead of KeyError</pre>
''',
            "example": '''d = {"a": 1}
d["b"] = 2
print(d["b"], d.get("z", -1))''',
            "instructions": '''
<p>Add the entry <code>"gizmo": 4.25</code> to <code>prices</code>. Then build
<code>result</code> = the tuple <code>(price of "gizmo", prices.get("doohickey", 0.0))</code>
(so <code>(4.25, 0.0)</code>).</p>
''',
            "starter": '# add gizmo, then build the tuple using .get for the missing key\nresult = ...\nresult',
            "solution": 'prices["gizmo"] = 4.25\nresult = (prices["gizmo"], prices.get("doohickey", 0.0))',
            "hint": "Use prices.get('doohickey', 0.0) for the missing key.",
        },
        {
            "id": "m2_4",
            "title": "Iterating a dict",
            "provides": "Given: <code>scores</code> = {'a': 3, 'b': 5, 'c': 2}",
            "setup": "scores = {'a': 3, 'b': 5, 'c': 2}",
            "concept": '''
<p>Iterate a dict with <code>.items()</code> to get key/value pairs (or
<code>.keys()</code> / <code>.values()</code> for one side). Iteration follows
insertion order.</p>
<pre>for key, value in d.items():
    ...</pre>
''',
            "example": '''d = {"x": 1, "y": 9}
for k, v in d.items():
    print(k, v)''',
            "instructions": '''
<p>Build <code>result</code>: a list of the <code>(key, value)</code> pairs in
<code>scores</code> whose value is <code>&gt;= 3</code>, in iteration order
(so <code>[("a", 3), ("b", 5)]</code>).</p>
''',
            "starter": "result = []\nfor k, v in scores.items():\n    ...\nresult",
            "solution": "result = []\nfor k, v in scores.items():\n    if v >= 3:\n        result.append((k, v))",
            "hint": "Loop scores.items(), keep pairs where v >= 3 as tuples.",
        },
        {
            "id": "m2_5",
            "title": "Sets",
            "provides": "Given: <code>a</code> = [1, 2, 2, 3, 3, 3], <code>b</code> = [3, 4, 5]",
            "setup": "a = [1, 2, 2, 3, 3, 3]\nb = [3, 4, 5]",
            "concept": '''
<p>A <b>set</b> is an unordered collection of <b>unique</b> values. Build one
with <code>set(...)</code>. Sets make de-duplication and membership tests fast,
and support maths:</p>
<pre>set(a) | set(b)    # union
set(a) & set(b)    # intersection
set(a) - set(b)    # difference</pre>
''',
            "example": '''print(set([1, 1, 2, 3]))
print({1, 2, 3} & {2, 3, 4})''',
            "instructions": '''
<p>Build <code>result</code> = the tuple <code>(unique_a, common)</code> where
<code>unique_a</code> is the number of <b>distinct</b> values in <code>a</code>,
and <code>common</code> is the set of values present in <b>both</b> <code>a</code>
and <code>b</code> (so <code>(3, {3})</code>).</p>
''',
            "starter": "result = (..., ...)\nresult",
            "solution": "result = (len(set(a)), set(a) & set(b))",
            "hint": "len(set(a)) counts distinct values; set(a) & set(b) is the intersection.",
        },
        {
            "id": "m2_ch",
            "title": "Challenge · Word frequencies",
            "kind": "challenge",
            "provides": "Given: <code>words</code> = ['red', 'blue', 'red', 'green', 'blue', 'red']",
            "setup": "words = ['red', 'blue', 'red', 'green', 'blue', 'red']",
            "concept": '''
<p><b>The brief.</b> Counting occurrences is the bread and butter of data work
(class balance, vocabulary sizes, ...). Build a frequency table from scratch -
later you will meet <code>collections.Counter</code>, but doing it by hand
cements how dicts accumulate state.</p>
<p><b>Done when</b> <code>result</code> is a dict mapping each distinct word to
how many times it appears in <code>words</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Build <code>result</code>: a dict mapping each word in <code>words</code> to
its count - <code>{"red": 3, "blue": 2, "green": 1}</code>.</p>
''',
            "starter": "result = {}\nfor w in words:\n    ...\nresult",
            "solution": "result = {}\nfor w in words:\n    result[w] = result.get(w, 0) + 1",
            "hint": "result[w] = result.get(w, 0) + 1 inside the loop.",
        },
    ],
})

MODULES.append({
    "id": "m3",
    "title": "3 · Comprehensions",
    "summary": "Build lists, dicts and sets in one readable line.",
    "lessons": [
        {
            "id": "m3_1",
            "title": "List comprehension",
            "provides": "Given: <code>numbers</code> = [1, 2, 3, 4, 5]",
            "setup": "numbers = [1, 2, 3, 4, 5]",
            "concept": '''
<p>A <b>list comprehension</b> builds a list in one expression - it replaces the
"create empty list, loop, append" pattern you have been writing.</p>
<pre>squares = [n * n for n in range(5)]
# same as: squares = []; for n in range(5): squares.append(n*n)</pre>
<p>Read it as: <i>expression</i> for <i>item</i> in <i>iterable</i>.</p>
''',
            "example": '''doubles = [x * 2 for x in [10, 20, 30]]
print(doubles)''',
            "instructions": '''
<p>Using a list comprehension, build <code>result</code> = each number in
<code>numbers</code> <b>cubed</b> (so <code>[1, 8, 27, 64, 125]</code>).</p>
''',
            "starter": "result = [... for n in numbers]\nresult",
            "solution": "result = [n**3 for n in numbers]",
            "hint": "[n**3 for n in numbers].",
        },
        {
            "id": "m3_2",
            "title": "Filtering",
            "provides": "Given: <code>numbers</code> = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]",
            "setup": "numbers = list(range(1, 11))",
            "concept": '''
<p>Add an <code>if</code> at the end to keep only some items:</p>
<pre>[x for x in xs if x &gt; 0]      # only positives</pre>
<p>Expression, then loop, then filter.</p>
''',
            "example": '''odds = [n for n in range(10) if n % 2 == 1]
print(odds)''',
            "instructions": '''
<p>Build <code>result</code> = a list of the <b>even</b> numbers in
<code>numbers</code> (so <code>[2, 4, 6, 8, 10]</code>).</p>
''',
            "starter": "result = [n for n in numbers if ...]\nresult",
            "solution": "result = [n for n in numbers if n % 2 == 0]",
            "hint": "Keep n where n % 2 == 0.",
        },
        {
            "id": "m3_3",
            "title": "Transform with if/else",
            "provides": "Given: <code>temps_c</code> = [-5, 0, 12, 30, -1]",
            "setup": "temps_c = [-5, 0, 12, 30, -1]",
            "concept": '''
<p>An <code>if/else</code> at the <b>front</b> chooses the expression per item
(this is the ternary <code>a if cond else b</code>):</p>
<pre>["+" if n &gt;= 0 else "-" for n in nums]</pre>
<p>Do not confuse it with the trailing <code>if</code> (which <i>filters</i>).
Front = choose a value, back = keep or drop.</p>
''',
            "example": '''labels = ["pass" if s >= 50 else "fail" for s in [70, 30, 55]]
print(labels)''',
            "instructions": '''
<p>Build <code>result</code>: for each temperature in <code>temps_c</code>, the
string <code>"below"</code> if it is <b>less than 0</b>, otherwise
<code>"ok"</code> (so <code>["below", "ok", "ok", "ok", "below"]</code>).</p>
''',
            "starter": 'result = ["below" if ... else "ok" for t in temps_c]\nresult',
            "solution": 'result = ["below" if t < 0 else "ok" for t in temps_c]',
            "hint": "Ternary at the front: 'below' if t < 0 else 'ok'.",
        },
        {
            "id": "m3_4",
            "title": "Dict comprehension",
            "provides": "Given: <code>names</code> = ['Ada', 'Bo', 'Cy']",
            "setup": "names = ['Ada', 'Bo', 'Cy']",
            "concept": '''
<p>Same idea, curly braces, a <code>key: value</code> expression:</p>
<pre>{name: len(name) for name in names}</pre>
''',
            "example": '''sq = {n: n*n for n in range(4)}
print(sq)''',
            "instructions": '''
<p>Build <code>result</code> = a dict mapping each name in <code>names</code> to
its length (so <code>{"Ada": 3, "Bo": 2, "Cy": 3}</code>).</p>
''',
            "starter": "result = {name: ... for name in names}\nresult",
            "solution": "result = {name: len(name) for name in names}",
            "hint": "{name: len(name) for name in names}.",
        },
        {
            "id": "m3_5",
            "title": "Nested comprehension",
            "provides": "Given: <code>matrix</code> = [[1, 2], [3, 4], [5, 6]]",
            "setup": "matrix = [[1, 2], [3, 4], [5, 6]]",
            "concept": '''
<p>Two <code>for</code> clauses flatten nested data. Read them left to right,
outer loop first:</p>
<pre>[x for row in matrix for x in row]</pre>
<p>That is the same order as nested <code>for</code> loops.</p>
''',
            "example": '''pairs = [(i, j) for i in range(2) for j in range(2)]
print(pairs)''',
            "instructions": '''
<p>Flatten <code>matrix</code> into a single list with a nested comprehension:
<code>result</code> = <code>[1, 2, 3, 4, 5, 6]</code>.</p>
''',
            "starter": "result = [x for row in matrix for x in ...]\nresult",
            "solution": "result = [x for row in matrix for x in row]",
            "hint": "Outer loop over rows, inner loop over the row: for row in matrix for x in row.",
        },
        {
            "id": "m3_ch",
            "title": "Challenge · Clean & convert",
            "kind": "challenge",
            "provides": "Given: <code>raw</code> = ['  12 ', '7', ' 3', 'x', '20']",
            "setup": "raw = ['  12 ', '7', ' 3', 'x', '20']",
            "concept": '''
<p><b>The brief.</b> Messy text in, clean numbers out - the most common chore in
any data pipeline. Do it in a single comprehension.</p>
<p>You will combine: a comprehension, a filter condition, the string methods
<code>.strip()</code> and <code>.isdigit()</code>, and <code>int()</code>.</p>
<p><b>Done when</b> <code>result</code> is the list of valid numbers (after
trimming whitespace), each doubled.</p>
''',
            "example": "",
            "instructions": '''
<p>From <code>raw</code>, build <code>result</code>: for every entry that is a
valid number once whitespace is stripped, its integer value times 2 - so
<code>[24, 14, 6, 40]</code>. Entries like <code>"x"</code> are dropped.</p>
''',
            "starter": "result = [... for s in raw if ...]\nresult",
            "solution": "result = [int(s.strip()) * 2 for s in raw if s.strip().isdigit()]",
            "hint": "Filter with s.strip().isdigit(); the value is int(s.strip()) * 2.",
        },
    ],
})


MODULES.append({
    "id": "m4",
    "title": "4 · Functions, Properly",
    "summary": "Arguments, defaults, *args/**kwargs, scope and purity.",
    "lessons": [
        {
            "id": "m4_1",
            "title": "Return values",
            "concept": '''
<p>A function packages reusable logic. <code>return</code> hands a value back;
returning several comma-separated values actually returns a <b>tuple</b>, which
the caller can unpack.</p>
<pre>def stats(xs):
    return min(xs), max(xs)

lo, hi = stats([3, 1, 9])</pre>
''',
            "example": '''def divide(a, b):
    return a // b, a % b

q, r = divide(17, 5)
print(q, r)''',
            "instructions": '''
<p>Define a function <code>extremes(xs)</code> that returns a tuple of the
<b>minimum and maximum</b> of <code>xs</code>, i.e. <code>(min, max)</code>.
(The checker will call it for you.)</p>
''',
            "starter": "def extremes(xs):\n    return ...",
            "solution": "def extremes(xs):\n    return min(xs), max(xs)",
            "check_code": "result = extremes([4, 1, 7, 3])",
            "hint": "return min(xs), max(xs) - that comma makes a tuple.",
        },
        {
            "id": "m4_2",
            "title": "Default arguments",
            "concept": '''
<p>Parameters can have <b>defaults</b>, used when the caller omits them:</p>
<pre>def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Ada")            # 'Hello, Ada!'
greet("Bo", "Hi")       # 'Hi, Bo!'</pre>
''',
            "example": '''def power(base, exp=2):
    return base ** exp

print(power(5), power(5, 3))''',
            "instructions": '''
<p>Define <code>greet(name, greeting="Hello")</code> that returns
<code>"{greeting}, {name}!"</code>. So <code>greet("Ada")</code> gives
<code>"Hello, Ada!"</code> and <code>greet("Bo", "Hi")</code> gives
<code>"Hi, Bo!"</code>.</p>
''',
            "starter": 'def greet(name, greeting="Hello"):\n    return ...',
            "solution": 'def greet(name, greeting="Hello"):\n    return f"{greeting}, {name}!"',
            "check_code": 'result = (greet("Ada"), greet("Bo", "Hi"))',
            "hint": 'Default value: greeting="Hello"; return an f-string.',
        },
        {
            "id": "m4_3",
            "title": "Calling with keywords",
            "provides": "Given: a function <code>box(width, height, depth)</code> returning their product.",
            "setup": "def box(width, height, depth):\n    return width * height * depth",
            "concept": '''
<p>You can pass arguments <b>by name</b> (keyword arguments). This makes calls
self-documenting and order-independent.</p>
<pre>box(width=2, height=3, depth=4)
box(depth=4, height=3, width=2)   # same thing</pre>
''',
            "example": '''def rect(w, h):
    return w * h

print(rect(h=3, w=5))''',
            "instructions": '''
<p>Call the provided <code>box</code> function using <b>keyword arguments</b>
(in any order) with <code>width=2</code>, <code>height=3</code>,
<code>depth=4</code>, and assign the volume to <code>result</code> (=24).</p>
''',
            "starter": "result = box(...)\nresult",
            "solution": "result = box(depth=4, width=2, height=3)",
            "hint": "box(width=2, height=3, depth=4) - names, in any order.",
        },
        {
            "id": "m4_4",
            "title": "*args",
            "concept": '''
<p><code>*args</code> collects any number of <b>positional</b> arguments into a
tuple, so your function accepts a variable number of inputs.</p>
<pre>def total(*nums):
    return sum(nums)

total(1, 2, 3)    # 6
total()           # 0</pre>
''',
            "example": '''def longest(*words):
    return max(words, key=len)

print(longest("a", "abc", "ab"))''',
            "instructions": '''
<p>Define <code>total(*nums)</code> that returns the sum of all arguments passed
(and <code>0</code> when none are).</p>
''',
            "starter": "def total(*nums):\n    return ...",
            "solution": "def total(*nums):\n    return sum(nums)",
            "check_code": "result = (total(1, 2, 3), total(), total(10))",
            "hint": "Inside, nums is a tuple - return sum(nums).",
        },
        {
            "id": "m4_5",
            "title": "**kwargs",
            "concept": '''
<p><code>**kwargs</code> collects extra <b>keyword</b> arguments into a dict.
Frameworks use this constantly to pass through optional settings.</p>
<pre>def tag(**attrs):
    return attrs            # a dict

tag(color="red", size=3)    # {'color': 'red', 'size': 3}</pre>
''',
            "example": '''def describe(**attrs):
    return list(attrs.keys())

print(describe(x=1, y=2))''',
            "instructions": '''
<p>Define <code>to_pairs(**attrs)</code> that returns a <b>sorted</b> list of the
<code>(key, value)</code> pairs it was given. So
<code>to_pairs(z=1, a=2)</code> returns <code>[("a", 2), ("z", 1)]</code>.</p>
''',
            "starter": "def to_pairs(**attrs):\n    return ...",
            "solution": "def to_pairs(**attrs):\n    return sorted(attrs.items())",
            "check_code": "result = to_pairs(z=1, a=2)",
            "hint": "attrs is a dict; sorted(attrs.items()) sorts by key.",
        },
        {
            "id": "m4_6",
            "title": "Scope & pure functions",
            "provides": "Given: <code>base</code> = [1, 2, 3]",
            "setup": "base = [1, 2, 3]",
            "concept": '''
<p>Names assigned inside a function are <b>local</b> - they do not leak out, and
plain assignment never changes an outer variable. A <b>pure</b> function depends
only on its arguments and does not mutate them or any global state. Pure
functions are easier to test and reason about - prize them in ML code.</p>
<p>Watch the aliasing trap from Module 1: appending to a list argument mutates
the caller's list. Return a <i>new</i> list instead.</p>
''',
            "example": '''x = 10
def f():
    x = 99       # local only
    return x
print(f(), x)    # 99 10''',
            "instructions": '''
<p>Define a <b>pure</b> function <code>with_extra(xs, value)</code> that returns
a <b>new</b> list equal to <code>xs</code> with <code>value</code> appended -
<i>without</i> mutating <code>xs</code>. (The checker confirms <code>base</code>
is left unchanged.)</p>
''',
            "starter": "def with_extra(xs, value):\n    return ...",
            "solution": "def with_extra(xs, value):\n    return xs + [value]",
            "check_code": "result = (with_extra(base, 4), base)",
            "hint": "xs + [value] builds a new list; xs.append(value) would mutate the original.",
        },
        {
            "id": "m4_ch",
            "title": "Challenge · Flexible summary",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> Write one function that takes any number of measurements
plus an optional label, and returns a one-line summary.</p>
<p>You will combine: <code>*args</code>, a keyword argument with a default,
<code>len</code>/<code>sum</code>, and an f-string.</p>
<p><b>Done when</b> <code>summary(1, 2, 3)</code> returns
<code>"data: n=3, sum=6"</code> and <code>summary(5, label="x")</code> returns
<code>"x: n=1, sum=5"</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>summary(*values, label="data")</code> that returns
<code>f"{label}: n={count}, sum={total}"</code> where count is how many values
were passed and total is their sum.</p>
''',
            "starter": 'def summary(*values, label="data"):\n    return ...',
            "solution": 'def summary(*values, label="data"):\n    return f"{label}: n={len(values)}, sum={sum(values)}"',
            "check_code": 'result = (summary(1, 2, 3), summary(5, label="x"))',
            "hint": "label is a keyword-only default after *values; use len(values) and sum(values).",
        },
    ],
})

MODULES.append({
    "id": "m5",
    "title": "5 · Lambdas & Functional Tools",
    "summary": "Small inline functions and the helpers that take them.",
    "lessons": [
        {
            "id": "m5_1",
            "title": "lambda",
            "concept": '''
<p>A <b>lambda</b> is a one-expression anonymous function. These two are
equivalent:</p>
<pre>def square(x):
    return x * x

square = lambda x: x * x</pre>
<p>Lambdas shine when you need a quick function to hand to another function
(next lessons).</p>
''',
            "example": '''cube = lambda x: x ** 3
print(cube(4))''',
            "instructions": '''
<p>Create a lambda that squares its argument, assign it to <code>square</code>,
then set <code>result = square(9)</code> (=81).</p>
''',
            "starter": "square = lambda x: ...\nresult = square(9)\nresult",
            "solution": "square = lambda x: x * x\nresult = square(9)",
            "hint": "lambda x: x * x.",
        },
        {
            "id": "m5_2",
            "title": "sorted with a key",
            "provides": "Given: <code>words</code> = ['pear', 'fig', 'banana', 'kiwi']",
            "setup": "words = ['pear', 'fig', 'banana', 'kiwi']",
            "concept": '''
<p><code>sorted(iterable, key=func)</code> sorts by the value <code>func</code>
returns for each item, instead of the item itself. Add
<code>reverse=True</code> for descending.</p>
<pre>sorted(words, key=len)        # by length
sorted(nums, reverse=True)     # big to small</pre>
''',
            "example": '''print(sorted(["bb", "a", "ccc"], key=len))''',
            "instructions": '''
<p>Build <code>result</code> = <code>words</code> sorted by <b>length</b>
(shortest first). Equal lengths keep their original order.</p>
''',
            "starter": "result = sorted(words, key=...)\nresult",
            "solution": "result = sorted(words, key=len)",
            "hint": "key=len.",
        },
        {
            "id": "m5_3",
            "title": "key with a lambda",
            "provides": "Given: <code>people</code> = [('Ada', 36), ('Bo', 22), ('Cy', 29)]",
            "setup": "people = [('Ada', 36), ('Bo', 22), ('Cy', 29)]",
            "concept": '''
<p>When the sort key is "the second element" or "the price field", a lambda
expresses it inline:</p>
<pre>sorted(people, key=lambda p: p[1])     # by the 2nd item</pre>
''',
            "example": '''pts = [(1, 5), (3, 1), (2, 9)]
print(sorted(pts, key=lambda p: p[1]))''',
            "instructions": '''
<p>Build <code>result</code> = <code>people</code> sorted by <b>age</b> (the
second item of each tuple), youngest first.</p>
''',
            "starter": "result = sorted(people, key=lambda p: ...)\nresult",
            "solution": "result = sorted(people, key=lambda p: p[1])",
            "hint": "key=lambda p: p[1] picks the age.",
        },
        {
            "id": "m5_4",
            "title": "map",
            "provides": "Given: <code>temps_c</code> = [0, 20, 37]",
            "setup": "temps_c = [0, 20, 37]",
            "concept": '''
<p><code>map(func, iterable)</code> applies <code>func</code> to every item. It
is lazy, so wrap it in <code>list(...)</code> to see the results.</p>
<pre>list(map(lambda x: x * 2, [1, 2, 3]))   # [2, 4, 6]</pre>
<p>(A comprehension does the same job and many find it clearer -
<code>[f(x) for x in xs]</code>.)</p>
''',
            "example": '''print(list(map(str.upper, ["a", "b"])))''',
            "instructions": '''
<p>Using <code>map</code> with a lambda, convert each Celsius value in
<code>temps_c</code> to Fahrenheit (<code>c * 9/5 + 32</code>). Build
<code>result</code> as a <b>list</b> (so <code>[32.0, 68.0, 98.6]</code>).</p>
''',
            "starter": "result = list(map(lambda c: ..., temps_c))\nresult",
            "solution": "result = list(map(lambda c: c * 9/5 + 32, temps_c))",
            "hint": "lambda c: c * 9/5 + 32, wrapped in list(map(...)).",
        },
        {
            "id": "m5_5",
            "title": "filter",
            "provides": "Given: <code>nums</code> = [4, 7, 10, 13, 16]",
            "setup": "nums = [4, 7, 10, 13, 16]",
            "concept": '''
<p><code>filter(func, iterable)</code> keeps the items for which
<code>func</code> returns truthy. Also lazy - wrap in <code>list(...)</code>.</p>
<pre>list(filter(lambda n: n &gt; 0, xs))</pre>
''',
            "example": '''print(list(filter(lambda n: n > 10, [5, 12, 8, 20])))''',
            "instructions": '''
<p>Using <code>filter</code> with a lambda, build <code>result</code> = a list
of the <b>even</b> values in <code>nums</code> (so <code>[4, 10, 16]</code>).</p>
''',
            "starter": "result = list(filter(lambda n: ..., nums))\nresult",
            "solution": "result = list(filter(lambda n: n % 2 == 0, nums))",
            "hint": "lambda n: n % 2 == 0.",
        },
        {
            "id": "m5_6",
            "title": "zip, enumerate, any/all",
            "provides": "Given: <code>a</code> = [1, 2, 3], <code>b</code> = [10, 20, 30]",
            "setup": "a = [1, 2, 3]\nb = [10, 20, 30]",
            "concept": '''
<p>Three everyday helpers:</p>
<ul>
  <li><code>zip(a, b)</code> pairs items up: <code>(1, 10), (2, 20), ...</code></li>
  <li><code>enumerate(xs)</code> yields <code>(index, item)</code></li>
  <li><code>any(...)</code> / <code>all(...)</code> test truthiness across an iterable</li>
</ul>
<pre>for i, x in enumerate(xs):
    ...
all(n &gt; 0 for n in xs)</pre>
''',
            "example": '''for i, (x, y) in enumerate(zip([1, 2], [9, 8])):
    print(i, x, y)
print(all(n > 0 for n in [1, 2, 3]))''',
            "instructions": '''
<p>Using <code>zip</code>, build <code>result</code> = a list of the pairwise
sums of <code>a</code> and <code>b</code> (so <code>[11, 22, 33]</code>).</p>
''',
            "starter": "result = [x + y for x, y in zip(a, b)]\nresult",
            "solution": "result = [x + y for x, y in zip(a, b)]",
            "hint": "Loop the pairs: for x, y in zip(a, b).",
        },
        {
            "id": "m5_ch",
            "title": "Challenge · Leaderboard",
            "kind": "challenge",
            "provides": "Given: <code>scores</code> = [('Ada', 88), ('Bo', 72), ('Cy', 95), ('Di', 72)]",
            "setup": "scores = [('Ada', 88), ('Bo', 72), ('Cy', 95), ('Di', 72)]",
            "concept": '''
<p><b>The brief.</b> Turn raw (name, score) pairs into a numbered leaderboard,
highest score first.</p>
<p>You will combine: <code>sorted</code> with a <code>key</code> lambda and
<code>reverse</code>, <code>enumerate</code> with a start, tuple unpacking, and
an f-string - inside one comprehension.</p>
<p><b>Done when</b> <code>result</code> is
<code>["1. Cy", "2. Ada", "3. Bo", "4. Di"]</code>. Ties keep their original
order.</p>
''',
            "example": "",
            "instructions": '''
<p>Build <code>result</code>: a list of <code>"rank. name"</code> strings,
sorted by score descending and numbered from 1 - i.e.
<code>["1. Cy", "2. Ada", "3. Bo", "4. Di"]</code>.</p>
''',
            "starter": "ranked = sorted(scores, key=lambda p: ..., reverse=True)\nresult = [... for i, (name, _) in enumerate(ranked, start=1)]\nresult",
            "solution": 'ranked = sorted(scores, key=lambda p: p[1], reverse=True)\nresult = [f"{i}. {name}" for i, (name, _) in enumerate(ranked, start=1)]',
            "hint": "Sort by p[1] reverse=True, then enumerate(ranked, start=1) and format each as f'{i}. {name}'.",
        },
    ],
})

MODULES.append({
    "id": "m6",
    "title": "6 · Type Hints",
    "summary": "Annotate your code the way real ML codebases do.",
    "lessons": [
        {
            "id": "m6_1",
            "title": "Annotating a function",
            "concept": '''
<p><b>Type hints</b> document the types a function expects and returns. Python
does not enforce them at runtime - they are for humans, editors and tools - but
every serious codebase uses them.</p>
<pre>def add(a: int, b: int) -> int:
    return a + b</pre>
<p>The annotations are stored on <code>add.__annotations__</code>.</p>
''',
            "example": '''def repeat(text: str, times: int) -> str:
    return text * times

print(repeat("ab", 3))''',
            "instructions": '''
<p>Define <code>add(a: int, b: int) -> int</code> that returns <code>a + b</code>,
<b>with the type annotations</b>. (The checker verifies the return value and
that you annotated the return type as <code>int</code>.)</p>
''',
            "starter": "def add(a: int, b: int) -> int:\n    return ...",
            "solution": "def add(a: int, b: int) -> int:\n    return a + b",
            "check_code": 'result = (add(2, 3), add.__annotations__.get("return"))',
            "hint": "The -> int after the parentheses is the return annotation.",
        },
        {
            "id": "m6_2",
            "title": "Container types",
            "concept": '''
<p>Annotate what is <i>inside</i> a container with the built-in generics:</p>
<pre>def mean(xs: list[float]) -> float: ...
def counts(d: dict[str, int]) -> int: ...</pre>
<p>(Older code imports <code>List</code>, <code>Dict</code> from
<code>typing</code>; modern Python uses the lowercase built-ins.)</p>
''',
            "example": '''def first(xs: list[int]) -> int:
    return xs[0]
print(first([7, 8, 9]))''',
            "instructions": '''
<p>Define <code>mean(xs: list[float]) -> float</code> that returns the average
of <code>xs</code> (sum divided by length).</p>
''',
            "starter": "def mean(xs: list[float]) -> float:\n    return ...",
            "solution": "def mean(xs: list[float]) -> float:\n    return sum(xs) / len(xs)",
            "check_code": "result = mean([2.0, 4.0, 6.0])",
            "hint": "sum(xs) / len(xs).",
        },
        {
            "id": "m6_3",
            "title": "Optional / None",
            "concept": '''
<p>A value that might be missing is typed as <code>X | None</code> (older style:
<code>Optional[X]</code>). It is a clear signal to callers that they must handle
the <code>None</code> case.</p>
<pre>def first_or_none(xs: list) -> int | None:
    return xs[0] if xs else None</pre>
''',
            "example": '''def find(xs: list, target) -> int | None:
    return xs.index(target) if target in xs else None
print(find([1, 2, 3], 2), find([1], 9))''',
            "instructions": '''
<p>Define <code>first_or_none(xs)</code> that returns the first element of
<code>xs</code>, or <code>None</code> if <code>xs</code> is empty. So
<code>first_or_none([9, 8])</code> is <code>9</code> and
<code>first_or_none([])</code> is <code>None</code>.</p>
''',
            "starter": "def first_or_none(xs) -> int | None:\n    return ...",
            "solution": "def first_or_none(xs) -> int | None:\n    return xs[0] if xs else None",
            "check_code": "result = (first_or_none([9, 8]), first_or_none([]))",
            "hint": "xs[0] if xs else None - the empty list is falsy.",
        },
        {
            "id": "m6_ch",
            "title": "Challenge · Typed normalize",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> Feature scaling in miniature: divide every value by the
largest so the result lands in <code>(0, 1]</code> - and type it properly.</p>
<p>You will combine: type hints, <code>max</code>, and a comprehension.</p>
<p><b>Done when</b> <code>normalize([2.0, 4.0, 8.0])</code> returns
<code>[0.25, 0.5, 1.0]</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>normalize(xs: list[float]) -> list[float]</code> that returns a
new list with each value divided by the maximum of <code>xs</code> (assume
<code>xs</code> is non-empty with a positive max).</p>
''',
            "starter": "def normalize(xs: list[float]) -> list[float]:\n    ...",
            "solution": "def normalize(xs: list[float]) -> list[float]:\n    m = max(xs)\n    return [x / m for x in xs]",
            "check_code": "result = normalize([2.0, 4.0, 8.0])",
            "hint": "Find max(xs) once, then [x / m for x in xs].",
        },
    ],
})


MODULES.append({
    "id": "m7",
    "title": "7 · Iterators & Generators",
    "summary": "Lazy sequences - the mental model behind data loaders.",
    "lessons": [
        {
            "id": "m7_1",
            "title": "Iterators",
            "provides": "Given: <code>letters</code> = ['a', 'b', 'c']",
            "setup": "letters = ['a', 'b', 'c']",
            "concept": '''
<p>An <b>iterable</b> is anything you can loop over. <code>iter(x)</code> turns
it into an <b>iterator</b>, and <code>next(it)</code> pulls the next value (and
raises <code>StopIteration</code> when exhausted). A <code>for</code> loop is
just this, automated.</p>
<pre>it = iter([10, 20])
next(it)    # 10
next(it)    # 20</pre>
''',
            "example": '''it = iter("hi")
print(next(it), next(it))''',
            "instructions": '''
<p>Make an iterator from <code>letters</code>, then pull the first two values
with <code>next</code>. Build <code>result</code> = the tuple
<code>(first, second)</code> (so <code>("a", "b")</code>).</p>
''',
            "starter": "it = iter(letters)\nresult = (..., ...)\nresult",
            "solution": "it = iter(letters)\nfirst = next(it)\nsecond = next(it)\nresult = (first, second)",
            "hint": "iter(letters), then next(it) twice.",
        },
        {
            "id": "m7_2",
            "title": "Generator functions",
            "concept": '''
<p>A function that uses <b>yield</b> is a <b>generator</b>: each
<code>yield</code> hands back a value and pauses, resuming where it left off on
the next request. Values are produced <b>lazily</b>, one at a time, instead of
all at once.</p>
<pre>def countdown(n):
    while n &gt; 0:
        yield n
        n -= 1

list(countdown(3))   # [3, 2, 1]</pre>
''',
            "example": '''def first_n(n):
    i = 0
    while i < n:
        yield i
        i += 1
print(list(first_n(4)))''',
            "instructions": '''
<p>Define a generator <code>countdown(n)</code> that yields
<code>n, n-1, ..., 1</code>. (The checker does <code>list(countdown(4))</code>
and expects <code>[4, 3, 2, 1]</code>.)</p>
''',
            "starter": "def countdown(n):\n    while n > 0:\n        yield ...\n        n -= 1",
            "solution": "def countdown(n):\n    while n > 0:\n        yield n\n        n -= 1",
            "check_code": "result = list(countdown(4))",
            "hint": "yield n, then decrement n, while n > 0.",
        },
        {
            "id": "m7_3",
            "title": "Generator expressions",
            "provides": "Given: <code>nums</code> = [1, 2, 3, 4]",
            "setup": "nums = [1, 2, 3, 4]",
            "concept": '''
<p>A <b>generator expression</b> looks like a list comprehension but with
parentheses - and it is lazy, computing values only as needed. Passing one
straight into <code>sum</code>/<code>max</code>/<code>any</code> avoids building
a throwaway list.</p>
<pre>sum(x * x for x in nums)        # no list created</pre>
''',
            "example": '''gen = (n * 10 for n in [1, 2, 3])
print(next(gen))
print(sum(n for n in range(5)))''',
            "instructions": '''
<p>Using a generator expression (no list!), build <code>result</code> = the sum
of the <b>squares</b> of <code>nums</code> (so <code>30</code>).</p>
''',
            "starter": "result = sum(... for n in nums)\nresult",
            "solution": "result = sum(n * n for n in nums)",
            "hint": "sum(n * n for n in nums) - parentheses, no brackets.",
        },
        {
            "id": "m7_4",
            "title": "Lazy & infinite",
            "concept": '''
<p>Because generators produce values on demand, they can be <b>infinite</b> -
you just take what you need. <code>itertools.islice(gen, k)</code> grabs the
first <code>k</code>.</p>
<pre>import itertools
list(itertools.islice(naturals(), 5))</pre>
''',
            "example": '''import itertools
def evens():
    n = 0
    while True:
        yield n
        n += 2
print(list(itertools.islice(evens(), 4)))''',
            "instructions": '''
<p>Define an infinite generator <code>naturals()</code> yielding
<code>1, 2, 3, ...</code> forever. Then build <code>result</code> = a list of
its first <b>5</b> values using <code>itertools.islice</code> (so
<code>[1, 2, 3, 4, 5]</code>).</p>
''',
            "starter": "import itertools\ndef naturals():\n    n = 1\n    while True:\n        yield n\n        n += 1\n\nresult = list(itertools.islice(naturals(), ...))\nresult",
            "solution": "import itertools\ndef naturals():\n    n = 1\n    while True:\n        yield n\n        n += 1\n\nresult = list(itertools.islice(naturals(), 5))",
            "hint": "islice(naturals(), 5) takes the first five before the infinite loop runs away.",
        },
        {
            "id": "m7_5",
            "title": "Cumulative generator",
            "concept": '''
<p>Generators are great for streaming transforms - read one value, emit one
value, keep a little state. Here we emit the running total.</p>
<pre>def running_total(xs):
    total = 0
    for x in xs:
        total += x
        yield total</pre>
''',
            "example": '''def doubled(xs):
    for x in xs:
        yield x * 2
print(list(doubled([1, 2, 3])))''',
            "instructions": '''
<p>Define a generator <code>running_total(xs)</code> that yields the cumulative
sum as it walks <code>xs</code>. So <code>list(running_total([1, 2, 3, 4]))</code>
is <code>[1, 3, 6, 10]</code>.</p>
''',
            "starter": "def running_total(xs):\n    total = 0\n    for x in xs:\n        ...\n        yield total",
            "solution": "def running_total(xs):\n    total = 0\n    for x in xs:\n        total += x\n        yield total",
            "check_code": "result = list(running_total([1, 2, 3, 4]))",
            "hint": "Keep a total, add x, then yield total each step.",
        },
        {
            "id": "m7_ch",
            "title": "Challenge · Mini batch loader",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> ML training feeds data in <i>batches</i>. Write a generator
that chops a list into fixed-size chunks - a one-screen version of a PyTorch
<code>DataLoader</code>.</p>
<p>You will combine: generators, <code>range</code> with a step, and slicing.</p>
<p><b>Done when</b> <code>list(batches([1, 2, 3, 4, 5], 2))</code> is
<code>[[1, 2], [3, 4], [5]]</code> (the last batch may be short).</p>
''',
            "example": "",
            "instructions": '''
<p>Define a generator <code>batches(xs, size)</code> that yields successive
sub-lists of <code>xs</code> of length <code>size</code> (the final one may be
shorter).</p>
''',
            "starter": "def batches(xs, size):\n    for i in range(0, len(xs), size):\n        yield ...",
            "solution": "def batches(xs, size):\n    for i in range(0, len(xs), size):\n        yield xs[i:i + size]",
            "check_code": "result = list(batches([1, 2, 3, 4, 5], 2))",
            "hint": "Step through indices with range(0, len(xs), size) and yield the slice xs[i:i+size].",
        },
    ],
})

MODULES.append({
    "id": "m8",
    "title": "8 · Classes 101",
    "summary": "Bundle data and behaviour - the foundation of OOP.",
    "lessons": [
        {
            "id": "m8_1",
            "title": "__init__ and attributes",
            "concept": '''
<p>A <b>class</b> is a blueprint for objects that carry their own data
(<b>attributes</b>) and behaviour (<b>methods</b>). The
<code>__init__</code> method runs when you create an instance;
<code>self</code> is that instance, and you store data on it with
<code>self.whatever = ...</code>.</p>
<pre>class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p = Particle(3, 4)
p.x      # 3</pre>
''',
            "example": '''class Dog:
    def __init__(self, name):
        self.name = name

print(Dog("Rex").name)''',
            "instructions": '''
<p>Define a class <code>Particle</code> whose <code>__init__</code> takes
<code>x</code> and <code>y</code> and stores them as <code>self.x</code> and
<code>self.y</code>. (The checker builds <code>Particle(3, 4)</code> and reads
both back.)</p>
''',
            "starter": "class Particle:\n    def __init__(self, x, y):\n        self.x = ...\n        self.y = ...",
            "solution": "class Particle:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y",
            "check_code": "p = Particle(3, 4)\nresult = (p.x, p.y)",
            "hint": "Store both: self.x = x and self.y = y.",
        },
        {
            "id": "m8_2",
            "title": "Methods",
            "concept": '''
<p>A <b>method</b> is a function defined inside the class; its first parameter is
always <code>self</code>, through which it reads the instance's attributes.</p>
<pre>class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h</pre>
''',
            "example": '''class Square:
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side ** 2
print(Square(5).area())''',
            "instructions": '''
<p>Define <code>Rectangle</code> with <code>__init__(self, w, h)</code> and a
method <code>area(self)</code> returning <code>w * h</code>. (Checker:
<code>Rectangle(3, 4).area()</code> = 12.)</p>
''',
            "starter": "class Rectangle:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    def area(self):\n        return ...",
            "solution": "class Rectangle:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    def area(self):\n        return self.w * self.h",
            "check_code": "result = Rectangle(3, 4).area()",
            "hint": "Inside area, return self.w * self.h.",
        },
        {
            "id": "m8_3",
            "title": "State & independent instances",
            "concept": '''
<p>Methods can <b>change</b> an instance's state, and every instance keeps its
<b>own</b> attributes - two objects do not share data.</p>
<pre>class Counter:
    def __init__(self):
        self.count = 0
    def tick(self):
        self.count += 1</pre>
''',
            "example": '''class Bag:
    def __init__(self):
        self.items = []
    def add(self, x):
        self.items.append(x)
b = Bag(); b.add(1); b.add(2)
print(b.items)''',
            "instructions": '''
<p>Define <code>Counter</code> with <code>self.count = 0</code>, a method
<code>tick()</code> that adds 1, and a method <code>get()</code> returning the
count. (Checker makes two counters, ticks one twice and the other once, and
expects <code>(2, 1)</code> - proving they are independent.)</p>
''',
            "starter": "class Counter:\n    def __init__(self):\n        self.count = 0\n    def tick(self):\n        ...\n    def get(self):\n        return self.count",
            "solution": "class Counter:\n    def __init__(self):\n        self.count = 0\n    def tick(self):\n        self.count += 1\n    def get(self):\n        return self.count",
            "check_code": "a = Counter()\nb = Counter()\na.tick()\na.tick()\nb.tick()\nresult = (a.get(), b.get())",
            "hint": "tick does self.count += 1; each instance has its own count.",
        },
        {
            "id": "m8_4",
            "title": "Methods using attributes",
            "concept": '''
<p>Real classes compute things from their stored data. A 2-D vector can report
its own magnitude using <code>math.sqrt</code>.</p>
<pre>import math
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2)</pre>
''',
            "example": '''import math
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def dist_to_origin(self):
        return math.hypot(self.x, self.y)
print(Point(3, 4).dist_to_origin())''',
            "instructions": '''
<p>Define <code>Vector2D</code> with <code>x</code>, <code>y</code> and a method
<code>magnitude(self)</code> returning <code>sqrt(x**2 + y**2)</code>. (Checker:
<code>Vector2D(3, 4).magnitude()</code> = 5.0.)</p>
''',
            "starter": "import math\nclass Vector2D:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def magnitude(self):\n        return ...",
            "solution": "import math\nclass Vector2D:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def magnitude(self):\n        return math.sqrt(self.x**2 + self.y**2)",
            "check_code": "result = Vector2D(3, 4).magnitude()",
            "hint": "math.sqrt(self.x**2 + self.y**2).",
        },
        {
            "id": "m8_ch",
            "title": "Challenge · Bank account",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> Model a bank account that protects itself from overdrafts -
a small object that owns its state and the rules around it.</p>
<p>You will combine: <code>__init__</code> with a default, methods that mutate
state, and a guard condition.</p>
<p><b>Done when</b> starting from 100, depositing 50, withdrawing 30, then
attempting to withdraw 1000 (which must be refused) leaves the balance at
<b>120</b>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>BankAccount</code> with <code>__init__(self, balance=0)</code>,
methods <code>deposit(amount)</code> and <code>withdraw(amount)</code>, and a
<code>balance</code> attribute. A withdrawal larger than the balance should do
nothing (no overdraft).</p>
''',
            "starter": "class BankAccount:\n    def __init__(self, balance=0):\n        self.balance = balance\n    def deposit(self, amount):\n        ...\n    def withdraw(self, amount):\n        ...",
            "solution": "class BankAccount:\n    def __init__(self, balance=0):\n        self.balance = balance\n    def deposit(self, amount):\n        self.balance += amount\n    def withdraw(self, amount):\n        if amount <= self.balance:\n            self.balance -= amount",
            "check_code": "a = BankAccount(100)\na.deposit(50)\na.withdraw(30)\na.withdraw(1000)\nresult = a.balance",
            "hint": "Guard the withdrawal: only subtract if amount <= self.balance.",
        },
    ],
})

MODULES.append({
    "id": "m9",
    "title": "9 · Dunder Methods",
    "summary": "Make your objects behave like built-in types.",
    "lessons": [
        {
            "id": "m9_1",
            "title": "__repr__",
            "concept": '''
<p>"Dunder" (double-underscore) methods hook into Python's syntax.
<code>__repr__</code> defines how your object shows up in the console and in
lists - aim for an unambiguous, often code-like string.</p>
<pre>class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __repr__(self):
        return f"Point({self.x}, {self.y})"</pre>
''',
            "example": '''class Tag:
    def __init__(self, name):
        self.name = name
    def __repr__(self):
        return f"<Tag {self.name}>"
print(repr(Tag("x")))''',
            "instructions": '''
<p>Define <code>Point</code> with <code>x</code>, <code>y</code> and a
<code>__repr__</code> returning <code>"Point(x, y)"</code>. (Checker:
<code>repr(Point(1, 2))</code> = <code>"Point(1, 2)"</code>.)</p>
''',
            "starter": 'class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def __repr__(self):\n        return ...',
            "solution": 'class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def __repr__(self):\n        return f"Point({self.x}, {self.y})"',
            "check_code": "result = repr(Point(1, 2))",
            "hint": 'Return f"Point({self.x}, {self.y})".',
        },
        {
            "id": "m9_2",
            "title": "__eq__",
            "concept": '''
<p>By default <code>==</code> on your objects means "same object" (identity).
<code>__eq__</code> lets you define value equality.</p>
<pre>def __eq__(self, other):
    return self.x == other.x and self.y == other.y</pre>
''',
            "example": '''class C:
    def __init__(self, v):
        self.v = v
    def __eq__(self, other):
        return self.v == other.v
print(C(1) == C(1), C(1) == C(2))''',
            "instructions": '''
<p>Define <code>Point</code> with <code>x</code>, <code>y</code> and an
<code>__eq__</code> that is True when both coordinates match. (Checker expects
<code>(Point(1,2)==Point(1,2), Point(1,2)==Point(3,4))</code> =
<code>(True, False)</code>.)</p>
''',
            "starter": "class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def __eq__(self, other):\n        return ...",
            "solution": "class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def __eq__(self, other):\n        return self.x == other.x and self.y == other.y",
            "check_code": "result = (Point(1, 2) == Point(1, 2), Point(1, 2) == Point(3, 4))",
            "hint": "Compare both coordinates with and.",
        },
        {
            "id": "m9_3",
            "title": "__add__",
            "concept": '''
<p><code>__add__</code> defines the <code>+</code> operator. Returning a new
object of the same class keeps things clean and chainable - this is how NumPy
arrays let you write <code>a + b</code>.</p>
<pre>def __add__(self, other):
    return Vector2D(self.x + other.x, self.y + other.y)</pre>
''',
            "example": '''class N:
    def __init__(self, v):
        self.v = v
    def __add__(self, other):
        return N(self.v + other.v)
print((N(2) + N(3)).v)''',
            "instructions": '''
<p>Define <code>Vector2D</code> with <code>x</code>, <code>y</code> and an
<code>__add__</code> that returns a <b>new</b> <code>Vector2D</code> with the
components summed. (Checker: <code>v = Vector2D(1,2) + Vector2D(3,4)</code> then
<code>(v.x, v.y)</code> = <code>(4, 6)</code>.)</p>
''',
            "starter": "class Vector2D:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def __add__(self, other):\n        return ...",
            "solution": "class Vector2D:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    def __add__(self, other):\n        return Vector2D(self.x + other.x, self.y + other.y)",
            "check_code": "v = Vector2D(1, 2) + Vector2D(3, 4)\nresult = (v.x, v.y)",
            "hint": "Return a new Vector2D(self.x + other.x, self.y + other.y).",
        },
        {
            "id": "m9_4",
            "title": "__len__ and __getitem__",
            "concept": '''
<p><code>__len__</code> makes <code>len(obj)</code> work; <code>__getitem__</code>
makes <code>obj[i]</code> work (and even makes the object iterable).</p>
<pre>def __len__(self):    return len(self.items)
def __getitem__(self, i): return self.items[i]</pre>
''',
            "example": '''class Deck:
    def __init__(self, cards):
        self.cards = cards
    def __len__(self):
        return len(self.cards)
print(len(Deck(["A", "K", "Q"])))''',
            "instructions": '''
<p>Define <code>Playlist</code> taking a list of <code>songs</code>, with
<code>__len__</code> (number of songs) and <code>__getitem__</code> (song at an
index). (Checker: for <code>Playlist(["a","b","c"])</code>,
<code>(len(p), p[1])</code> = <code>(3, "b")</code>.)</p>
''',
            "starter": "class Playlist:\n    def __init__(self, songs):\n        self.songs = songs\n    def __len__(self):\n        return ...\n    def __getitem__(self, i):\n        return ...",
            "solution": "class Playlist:\n    def __init__(self, songs):\n        self.songs = songs\n    def __len__(self):\n        return len(self.songs)\n    def __getitem__(self, i):\n        return self.songs[i]",
            "check_code": 'p = Playlist(["a", "b", "c"])\nresult = (len(p), p[1])',
            "hint": "Delegate to the inner list: len(self.songs) and self.songs[i].",
        },
        {
            "id": "m9_ch",
            "title": "Challenge · Money type",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> Build a small <code>Money</code> value type that adds with
<code>+</code>, compares with <code>==</code>, and prints as currency - the kind
of self-respecting object you wish every codebase had.</p>
<p>You will combine: <code>__init__</code>, <code>__add__</code>,
<code>__eq__</code> and <code>__repr__</code> with number formatting.</p>
<p><b>Done when</b> <code>Money(10.5) + Money(4.25)</code> prints as
<code>"$14.75"</code> and equals <code>Money(14.75)</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>Money</code> with an <code>amount</code>, an <code>__add__</code>
returning a new <code>Money</code> with summed amounts, an <code>__eq__</code>
comparing amounts, and a <code>__repr__</code> returning
<code>f"${amount:.2f}"</code>.</p>
''',
            "starter": "class Money:\n    def __init__(self, amount):\n        self.amount = amount\n    def __add__(self, other):\n        ...\n    def __eq__(self, other):\n        ...\n    def __repr__(self):\n        ...",
            "solution": 'class Money:\n    def __init__(self, amount):\n        self.amount = amount\n    def __add__(self, other):\n        return Money(self.amount + other.amount)\n    def __eq__(self, other):\n        return self.amount == other.amount\n    def __repr__(self):\n        return f"${self.amount:.2f}"',
            "check_code": "total = Money(10.5) + Money(4.25)\nresult = (repr(total), total == Money(14.75))",
            "hint": "__add__ returns Money(sum); __repr__ returns f\"${self.amount:.2f}\".",
        },
    ],
})


MODULES.append({
    "id": "m10",
    "title": "10 · Class vs Instance Attributes",
    "summary": "Shared data, alternate constructors and static helpers.",
    "lessons": [
        {
            "id": "m10_1",
            "title": "Class attributes",
            "concept": '''
<p>An attribute set in the <b>class body</b> (not in <code>__init__</code>) is
<b>shared</b> by every instance - ideal for constants. Attributes set on
<code>self</code> are <b>per-instance</b>.</p>
<pre>class Dog:
    species = "Canis familiaris"   # shared
    def __init__(self, name):
        self.name = name           # per-instance</pre>
''',
            "example": '''class Planet:
    gravity = 9.81
    def __init__(self, name):
        self.name = name
print(Planet("Earth").gravity)''',
            "instructions": '''
<p>Define <code>Dog</code> with a class attribute
<code>species = "Canis familiaris"</code> and an <code>__init__</code> storing
<code>self.name</code>. (Checker reads <code>(d.name, d.species, Dog.species)</code>.)</p>
''',
            "starter": 'class Dog:\n    species = ...\n    def __init__(self, name):\n        self.name = name',
            "solution": 'class Dog:\n    species = "Canis familiaris"\n    def __init__(self, name):\n        self.name = name',
            "check_code": 'd = Dog("Rex")\nresult = (d.name, d.species, Dog.species)',
            "hint": "species sits in the class body, above __init__.",
        },
        {
            "id": "m10_2",
            "title": "A shared counter",
            "concept": '''
<p>Because a class attribute is shared, you can use one to count how many
instances exist - increment it (via the class name) inside
<code>__init__</code>.</p>
<pre>class Widget:
    count = 0
    def __init__(self):
        Widget.count += 1</pre>
''',
            "example": '''class Node:
    made = 0
    def __init__(self):
        Node.made += 1
Node(); Node()
print(Node.made)''',
            "instructions": '''
<p>Define <code>Widget</code> with a class attribute <code>count = 0</code>,
incremented in <code>__init__</code> via <code>Widget.count</code>. (Checker
creates three widgets and expects <code>Widget.count</code> = 3.)</p>
''',
            "starter": "class Widget:\n    count = 0\n    def __init__(self):\n        ...",
            "solution": "class Widget:\n    count = 0\n    def __init__(self):\n        Widget.count += 1",
            "check_code": "Widget()\nWidget()\nWidget()\nresult = Widget.count",
            "hint": "Increment the class attribute: Widget.count += 1.",
        },
        {
            "id": "m10_3",
            "title": "@classmethod",
            "concept": '''
<p>A <code>@classmethod</code> receives the class as <code>cls</code> instead of
an instance. Its main use is <b>alternate constructors</b> -
<code>cls(...)</code> builds an instance.</p>
<pre>@classmethod
def from_fahrenheit(cls, f):
    return cls((f - 32) * 5/9)</pre>
''',
            "example": '''class Pt:
    def __init__(self, x):
        self.x = x
    @classmethod
    def origin(cls):
        return cls(0)
print(Pt.origin().x)''',
            "instructions": '''
<p>Define <code>Temperature</code> with <code>__init__(self, celsius)</code> and
a <code>@classmethod from_fahrenheit(cls, f)</code> that returns a
<code>Temperature</code> from a Fahrenheit value (<code>(f-32)*5/9</code>).
(Checker: <code>Temperature.from_fahrenheit(212).celsius</code> = 100.0.)</p>
''',
            "starter": "class Temperature:\n    def __init__(self, celsius):\n        self.celsius = celsius\n    @classmethod\n    def from_fahrenheit(cls, f):\n        return ...",
            "solution": "class Temperature:\n    def __init__(self, celsius):\n        self.celsius = celsius\n    @classmethod\n    def from_fahrenheit(cls, f):\n        return cls((f - 32) * 5/9)",
            "check_code": "result = Temperature.from_fahrenheit(212).celsius",
            "hint": "Return cls((f - 32) * 5/9).",
        },
        {
            "id": "m10_4",
            "title": "@staticmethod",
            "concept": '''
<p>A <code>@staticmethod</code> takes neither <code>self</code> nor
<code>cls</code> - it is just a plain function grouped under the class because
it belongs there conceptually.</p>
<pre>@staticmethod
def add(a, b):
    return a + b</pre>
''',
            "example": '''class MathTools:
    @staticmethod
    def double(x):
        return x * 2
print(MathTools.double(21))''',
            "instructions": '''
<p>Define <code>MathUtils</code> with a <code>@staticmethod add(a, b)</code>
returning <code>a + b</code>. (Checker: <code>MathUtils.add(2, 3)</code> = 5.)</p>
''',
            "starter": "class MathUtils:\n    @staticmethod\n    def add(a, b):\n        return ...",
            "solution": "class MathUtils:\n    @staticmethod\n    def add(a, b):\n        return a + b",
            "check_code": "result = MathUtils.add(2, 3)",
            "hint": "No self/cls parameter - just (a, b).",
        },
        {
            "id": "m10_ch",
            "title": "Challenge · Circle toolkit",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> One class that pulls together a shared constant, an
instance method, and an alternate constructor.</p>
<p>You will combine: a class attribute, a method using it, and a
<code>@classmethod</code>.</p>
<p><b>Done when</b> <code>Circle.unit()</code> builds a radius-1 circle whose
<code>area()</code> rounds to <code>3.14159</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>Circle</code> with class attribute <code>pi = 3.14159</code>,
<code>__init__(self, radius)</code>, a method <code>area()</code> returning
<code>pi * radius**2</code>, and a <code>@classmethod unit(cls)</code> returning
a circle of radius 1.</p>
''',
            "starter": "class Circle:\n    pi = 3.14159\n    def __init__(self, radius):\n        self.radius = radius\n    def area(self):\n        return ...\n    @classmethod\n    def unit(cls):\n        return ...",
            "solution": "class Circle:\n    pi = 3.14159\n    def __init__(self, radius):\n        self.radius = radius\n    def area(self):\n        return Circle.pi * self.radius ** 2\n    @classmethod\n    def unit(cls):\n        return cls(1)",
            "check_code": "c = Circle.unit()\nresult = round(c.area(), 5)",
            "hint": "area uses Circle.pi * self.radius**2; unit returns cls(1).",
        },
    ],
})

MODULES.append({
    "id": "m11",
    "title": "11 · Inheritance & Composition",
    "summary": "Reuse behaviour by subclassing - or by holding other objects.",
    "lessons": [
        {
            "id": "m11_1",
            "title": "Subclassing",
            "concept": '''
<p>A <b>subclass</b> automatically inherits the attributes and methods of its
parent. Write <code>class Child(Parent):</code>.</p>
<pre>class Animal:
    def __init__(self, name):
        self.name = name
    def name_upper(self):
        return self.name.upper()

class Dog(Animal):
    pass        # inherits everything</pre>
''',
            "example": '''class Base:
    def hello(self):
        return "hi"
class Sub(Base):
    pass
print(Sub().hello())''',
            "instructions": '''
<p>Define <code>Animal</code> with <code>__init__(self, name)</code> and a method
<code>name_upper()</code> returning the name uppercased. Then define
<code>Dog(Animal)</code> that adds nothing (<code>pass</code>). (Checker:
<code>Dog("Rex").name_upper()</code> = <code>"REX"</code>.)</p>
''',
            "starter": "class Animal:\n    def __init__(self, name):\n        self.name = name\n    def name_upper(self):\n        return self.name.upper()\n\nclass Dog(Animal):\n    ...",
            "solution": "class Animal:\n    def __init__(self, name):\n        self.name = name\n    def name_upper(self):\n        return self.name.upper()\n\nclass Dog(Animal):\n    pass",
            "check_code": 'result = Dog("Rex").name_upper()',
            "hint": "Dog inherits __init__ and name_upper; its body is just pass.",
        },
        {
            "id": "m11_2",
            "title": "Overriding",
            "concept": '''
<p>A subclass can <b>override</b> a method by redefining it - its version wins
for instances of the subclass.</p>
<pre>class Animal:
    def speak(self):
        return "..."
class Dog(Animal):
    def speak(self):
        return "Woof"</pre>
''',
            "example": '''class Shape:
    def name(self):
        return "shape"
class Circle(Shape):
    def name(self):
        return "circle"
print(Shape().name(), Circle().name())''',
            "instructions": '''
<p>Define <code>Animal</code> with <code>speak()</code> returning
<code>"..."</code>, and <code>Dog(Animal)</code> overriding <code>speak()</code>
to return <code>"Woof"</code>. (Checker:
<code>(Animal().speak(), Dog().speak())</code> = <code>("...", "Woof")</code>.)</p>
''',
            "starter": 'class Animal:\n    def speak(self):\n        return "..."\n\nclass Dog(Animal):\n    def speak(self):\n        return ...',
            "solution": 'class Animal:\n    def speak(self):\n        return "..."\n\nclass Dog(Animal):\n    def speak(self):\n        return "Woof"',
            "check_code": "result = (Animal().speak(), Dog().speak())",
            "hint": "Redefine speak in Dog to return 'Woof'.",
        },
        {
            "id": "m11_3",
            "title": "super()",
            "concept": '''
<p><code>super()</code> calls the parent's version of a method - most often in
<code>__init__</code>, so the subclass extends rather than replaces the parent's
setup.</p>
<pre>class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)   # parent sets self.name
        self.breed = breed</pre>
''',
            "example": '''class A:
    def __init__(self, x):
        self.x = x
class B(A):
    def __init__(self, x, y):
        super().__init__(x)
        self.y = y
b = B(1, 2); print(b.x, b.y)''',
            "instructions": '''
<p>Define <code>Animal</code> with <code>__init__(self, name)</code>, then
<code>Dog(Animal)</code> with <code>__init__(self, name, breed)</code> that calls
<code>super().__init__(name)</code> and stores <code>self.breed</code>. (Checker:
for <code>Dog("Rex","Lab")</code>, <code>(d.name, d.breed)</code> =
<code>("Rex","Lab")</code>.)</p>
''',
            "starter": "class Animal:\n    def __init__(self, name):\n        self.name = name\n\nclass Dog(Animal):\n    def __init__(self, name, breed):\n        super().__init__(name)\n        self.breed = ...",
            "solution": "class Animal:\n    def __init__(self, name):\n        self.name = name\n\nclass Dog(Animal):\n    def __init__(self, name, breed):\n        super().__init__(name)\n        self.breed = breed",
            "check_code": 'd = Dog("Rex", "Lab")\nresult = (d.name, d.breed)',
            "hint": "Call super().__init__(name) first, then set self.breed.",
        },
        {
            "id": "m11_4",
            "title": "Composition",
            "concept": '''
<p>Inheritance is "<b>is-a</b>" (a Dog is an Animal). <b>Composition</b> is
"<b>has-a</b>" - an object holds other objects and delegates to them. Often it
is the more flexible choice.</p>
<pre>class Car:
    def __init__(self):
        self.engine = Engine()   # a Car HAS an Engine
    def start(self):
        return self.engine.start()</pre>
''',
            "example": '''class Pen:
    def write(self):
        return "ink"
class Writer:
    def __init__(self):
        self.pen = Pen()
    def write(self):
        return self.pen.write()
print(Writer().write())''',
            "instructions": '''
<p>Define <code>Engine</code> with a method <code>start()</code> returning
<code>"vroom"</code>. Define <code>Car</code> that creates an
<code>Engine</code> in <code>__init__</code> (as <code>self.engine</code>) and a
<code>start()</code> that delegates to it. (Checker:
<code>Car().start()</code> = <code>"vroom"</code>.)</p>
''',
            "starter": 'class Engine:\n    def start(self):\n        return "vroom"\n\nclass Car:\n    def __init__(self):\n        self.engine = Engine()\n    def start(self):\n        return ...',
            "solution": 'class Engine:\n    def start(self):\n        return "vroom"\n\nclass Car:\n    def __init__(self):\n        self.engine = Engine()\n    def start(self):\n        return self.engine.start()',
            "check_code": "result = Car().start()",
            "hint": "Car delegates: return self.engine.start().",
        },
        {
            "id": "m11_ch",
            "title": "Challenge · Model hierarchy",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> ML libraries are built on class hierarchies: a base
estimator with shared plumbing, and specific models that extend it. Build a tiny
version.</p>
<p>You will combine: a base class, a subclass, <code>super().__init__</code>, an
overridden method, and a new method.</p>
<p><b>Done when</b> a <code>LinearModel("lin", 2)</code> describes itself as
<code>"LinearModel(lin, slope=2)"</code> and <code>predict(5)</code> returns
<code>10</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define base <code>Model</code> with <code>__init__(self, name)</code> and
<code>describe()</code> returning <code>f"Model({name})"</code>. Then
<code>LinearModel(Model)</code> with <code>__init__(self, name, slope)</code>
(call <code>super().__init__(name)</code>, store <code>slope</code>), a method
<code>predict(x)</code> returning <code>slope * x</code>, and an overridden
<code>describe()</code> returning <code>f"LinearModel({name}, slope={slope})"</code>.</p>
''',
            "starter": 'class Model:\n    def __init__(self, name):\n        self.name = name\n    def describe(self):\n        return f"Model({self.name})"\n\nclass LinearModel(Model):\n    def __init__(self, name, slope):\n        ...\n    def predict(self, x):\n        ...\n    def describe(self):\n        ...',
            "solution": 'class Model:\n    def __init__(self, name):\n        self.name = name\n    def describe(self):\n        return f"Model({self.name})"\n\nclass LinearModel(Model):\n    def __init__(self, name, slope):\n        super().__init__(name)\n        self.slope = slope\n    def predict(self, x):\n        return self.slope * x\n    def describe(self):\n        return f"LinearModel({self.name}, slope={self.slope})"',
            "check_code": 'm = LinearModel("lin", 2)\nresult = (m.describe(), m.predict(5))',
            "hint": "super().__init__(name) reuses the base; override describe and add predict.",
        },
    ],
})

MODULES.append({
    "id": "m12",
    "title": "12 · Properties & Encapsulation",
    "summary": "Computed, validated attributes with @property.",
    "lessons": [
        {
            "id": "m12_1",
            "title": "@property",
            "concept": '''
<p><code>@property</code> turns a method into a read-only attribute - accessed
with <b>no parentheses</b>. Use it for values derived from other attributes.</p>
<pre>class Circle:
    def __init__(self, radius):
        self.radius = radius
    @property
    def area(self):
        return math.pi * self.radius ** 2

Circle(2).area      # no ()</pre>
''',
            "example": '''class Box:
    def __init__(self, s):
        self.s = s
    @property
    def volume(self):
        return self.s ** 3
print(Box(2).volume)''',
            "instructions": '''
<p>Define <code>Circle</code> with <code>__init__(self, radius)</code> and a
<code>@property area</code> returning <code>math.pi * radius**2</code>. (Checker:
<code>round(Circle(2).area, 4)</code> = 12.5664.)</p>
''',
            "starter": "import math\nclass Circle:\n    def __init__(self, radius):\n        self.radius = radius\n    @property\n    def area(self):\n        return ...",
            "solution": "import math\nclass Circle:\n    def __init__(self, radius):\n        self.radius = radius\n    @property\n    def area(self):\n        return math.pi * self.radius ** 2",
            "check_code": "result = round(Circle(2).area, 4)",
            "hint": "Decorate area with @property; return math.pi * self.radius ** 2.",
        },
        {
            "id": "m12_2",
            "title": "Setters",
            "concept": '''
<p>Pair a property with a <b>setter</b> to run code when someone assigns to it.
Classic use: expose a value in different units while storing one canonical
form.</p>
<pre>@property
def fahrenheit(self):
    return self.celsius * 9/5 + 32

@fahrenheit.setter
def fahrenheit(self, value):
    self.celsius = (value - 32) * 5/9</pre>
''',
            "example": '''class P:
    def __init__(self, v):
        self._v = v
    @property
    def v(self):
        return self._v
    @v.setter
    def v(self, new):
        self._v = max(0, new)
p = P(5); p.v = -3; print(p.v)''',
            "instructions": '''
<p>Define <code>Temperature</code> storing <code>celsius</code>, with a
<code>fahrenheit</code> property (get: <code>c*9/5+32</code>) and its setter
(set: <code>celsius = (value-32)*5/9</code>). (Checker: set
<code>t.fahrenheit = 212</code> then read <code>t.celsius</code> = 100.0.)</p>
''',
            "starter": "class Temperature:\n    def __init__(self, celsius):\n        self.celsius = celsius\n    @property\n    def fahrenheit(self):\n        return ...\n    @fahrenheit.setter\n    def fahrenheit(self, value):\n        self.celsius = ...",
            "solution": "class Temperature:\n    def __init__(self, celsius):\n        self.celsius = celsius\n    @property\n    def fahrenheit(self):\n        return self.celsius * 9/5 + 32\n    @fahrenheit.setter\n    def fahrenheit(self, value):\n        self.celsius = (value - 32) * 5/9",
            "check_code": "t = Temperature(0)\nt.fahrenheit = 212\nresult = t.celsius",
            "hint": "The setter converts back: self.celsius = (value - 32) * 5/9.",
        },
        {
            "id": "m12_3",
            "title": "Read-only & encapsulation",
            "concept": '''
<p>Storing data in a "private" attribute (by convention, a leading underscore)
and exposing it through a property without a setter makes it <b>read-only</b> -
callers must go through your methods to change it.</p>
<pre>class Account:
    def __init__(self, balance):
        self._balance = balance
    @property
    def balance(self):       # read-only
        return self._balance</pre>
''',
            "example": '''class Box:
    def __init__(self, n):
        self._n = n
    @property
    def n(self):
        return self._n
print(Box(7).n)''',
            "instructions": '''
<p>Define <code>Account</code> storing <code>self._balance</code>, a read-only
<code>balance</code> property, and a <code>deposit(amount)</code> method that
adds to <code>_balance</code>. (Checker: <code>Account(100)</code>, deposit 50,
then <code>balance</code> = 150.)</p>
''',
            "starter": "class Account:\n    def __init__(self, balance):\n        self._balance = balance\n    @property\n    def balance(self):\n        return ...\n    def deposit(self, amount):\n        ...",
            "solution": "class Account:\n    def __init__(self, balance):\n        self._balance = balance\n    @property\n    def balance(self):\n        return self._balance\n    def deposit(self, amount):\n        self._balance += amount",
            "check_code": "a = Account(100)\na.deposit(50)\nresult = a.balance",
            "hint": "Property returns self._balance; deposit mutates self._balance.",
        },
        {
            "id": "m12_ch",
            "title": "Challenge · Vector properties",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> Expose computed geometry on a vector as clean, parenthesis-
free attributes - and have one property build on another.</p>
<p>You will combine: two <code>@property</code> methods, one using the other.</p>
<p><b>Done when</b> <code>Vector2D(3, 4)</code> reports
<code>magnitude</code> 5.0 and <code>is_zero</code> False.</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>Vector2D</code> with <code>x</code>, <code>y</code>, a
<code>@property magnitude</code> (= <code>sqrt(x**2 + y**2)</code>), and a
<code>@property is_zero</code> that is True when the magnitude is 0.</p>
''',
            "starter": "import math\nclass Vector2D:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    @property\n    def magnitude(self):\n        return ...\n    @property\n    def is_zero(self):\n        return ...",
            "solution": "import math\nclass Vector2D:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    @property\n    def magnitude(self):\n        return math.sqrt(self.x**2 + self.y**2)\n    @property\n    def is_zero(self):\n        return self.magnitude == 0",
            "check_code": "v = Vector2D(3, 4)\nresult = (round(v.magnitude, 1), v.is_zero)",
            "hint": "is_zero can read self.magnitude (a property using a property).",
        },
    ],
})

MODULES.append({
    "id": "m13",
    "title": "13 · Dataclasses",
    "summary": "Low-boilerplate classes for holding data.",
    "lessons": [
        {
            "id": "m13_1",
            "title": "@dataclass",
            "concept": '''
<p>The <code>@dataclass</code> decorator auto-generates <code>__init__</code>,
<code>__repr__</code> and <code>__eq__</code> from <b>annotated fields</b> - no
boilerplate. Import it from <code>dataclasses</code>.</p>
<pre>from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int</pre>
''',
            "example": '''from dataclasses import dataclass
@dataclass
class Pair:
    a: int
    b: int
print(Pair(1, 2))''',
            "instructions": '''
<p>Define a <code>@dataclass Point</code> with fields <code>x: int</code> and
<code>y: int</code>. (Checker: <code>p = Point(1, 2)</code> then
<code>(p.x, p.y, p == Point(1, 2))</code> = <code>(1, 2, True)</code> - note you
get <code>==</code> for free.)</p>
''',
            "starter": "from dataclasses import dataclass\n\n@dataclass\nclass Point:\n    x: int\n    y: ...",
            "solution": "from dataclasses import dataclass\n\n@dataclass\nclass Point:\n    x: int\n    y: int",
            "check_code": "p = Point(1, 2)\nresult = (p.x, p.y, p == Point(1, 2))",
            "hint": "Two annotated fields under @dataclass - that's the whole class.",
        },
        {
            "id": "m13_2",
            "title": "Field defaults",
            "concept": '''
<p>Give a field a default with <code>= value</code>, just like function
defaults. Perfect for configuration objects.</p>
<pre>@dataclass
class Config:
    lr: float = 0.01
    epochs: int = 10</pre>
''',
            "example": '''from dataclasses import dataclass
@dataclass
class Opt:
    name: str = "sgd"
    momentum: float = 0.9
print(Opt())''',
            "instructions": '''
<p>Define a <code>@dataclass Config</code> with <code>lr: float = 0.01</code> and
<code>epochs: int = 10</code>. (Checker:
<code>(Config().lr, Config(epochs=5).epochs)</code> = <code>(0.01, 5)</code>.)</p>
''',
            "starter": "from dataclasses import dataclass\n\n@dataclass\nclass Config:\n    lr: float = ...\n    epochs: int = ...",
            "solution": "from dataclasses import dataclass\n\n@dataclass\nclass Config:\n    lr: float = 0.01\n    epochs: int = 10",
            "check_code": "result = (Config().lr, Config(epochs=5).epochs)",
            "hint": "Annotate each field and give it a default with = .",
        },
        {
            "id": "m13_3",
            "title": "Methods & auto-repr",
            "concept": '''
<p>Dataclasses are ordinary classes - you can add normal methods, and you get a
readable <code>__repr__</code> for free (great for debugging tensors of
hyper-parameters).</p>
<pre>@dataclass
class Rectangle:
    w: float
    h: float
    def area(self):
        return self.w * self.h</pre>
''',
            "example": '''from dataclasses import dataclass
@dataclass
class V:
    x: float
    y: float
print(repr(V(1.0, 2.0)))''',
            "instructions": '''
<p>Define a <code>@dataclass Rectangle</code> with <code>w: float</code>,
<code>h: float</code> and a method <code>area()</code> returning
<code>w * h</code>. (Checker: <code>Rectangle(3, 4).area()</code> = 12.)</p>
''',
            "starter": "from dataclasses import dataclass\n\n@dataclass\nclass Rectangle:\n    w: float\n    h: float\n    def area(self):\n        return ...",
            "solution": "from dataclasses import dataclass\n\n@dataclass\nclass Rectangle:\n    w: float\n    h: float\n    def area(self):\n        return self.w * self.h",
            "check_code": "result = Rectangle(3, 4).area()",
            "hint": "Add a normal method below the fields: return self.w * self.h.",
        },
        {
            "id": "m13_ch",
            "title": "Challenge · Training config",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> A realistic ML touch: a typed, defaulted configuration
object with a small helper method - exactly the shape you will write around real
training loops.</p>
<p>You will combine: <code>@dataclass</code>, a required field, defaulted fields,
and a method.</p>
<p><b>Done when</b> <code>TrainConfig("exp1")</code> reports name
<code>"exp1"</code>, lr <code>0.01</code>, epochs <code>10</code>, and
<code>total_steps(100)</code> = <code>1000</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define a <code>@dataclass TrainConfig</code> with <code>name: str</code>,
<code>lr: float = 0.01</code>, <code>epochs: int = 10</code>, and a method
<code>total_steps(self, batches_per_epoch)</code> returning
<code>epochs * batches_per_epoch</code>.</p>
''',
            "starter": "from dataclasses import dataclass\n\n@dataclass\nclass TrainConfig:\n    name: str\n    lr: float = 0.01\n    epochs: int = 10\n    def total_steps(self, batches_per_epoch):\n        return ...",
            "solution": "from dataclasses import dataclass\n\n@dataclass\nclass TrainConfig:\n    name: str\n    lr: float = 0.01\n    epochs: int = 10\n    def total_steps(self, batches_per_epoch):\n        return self.epochs * batches_per_epoch",
            "check_code": 'cfg = TrainConfig("exp1")\nresult = (cfg.name, cfg.lr, cfg.epochs, cfg.total_steps(100))',
            "hint": "Required field first (name), then defaulted fields, then the method.",
        },
    ],
})


MODULES.append({
    "id": "m14",
    "title": "14 · Errors & Exceptions",
    "summary": "Handle the things that go wrong, on purpose.",
    "lessons": [
        {
            "id": "m14_1",
            "title": "try / except",
            "concept": '''
<p>When code might fail, wrap it in <code>try</code>/<code>except</code> to catch
the error instead of crashing.</p>
<pre>try:
    risky()
except ZeroDivisionError:
    # handle it
    ...</pre>
''',
            "example": '''def to_int(s):
    try:
        return int(s)
    except ValueError:
        return -1
print(to_int("7"), to_int("x"))''',
            "instructions": '''
<p>Define <code>safe_div(a, b)</code> that returns <code>a / b</code>, but
returns <code>None</code> if a <code>ZeroDivisionError</code> happens. (Checker:
<code>(safe_div(10, 2), safe_div(1, 0))</code> = <code>(5.0, None)</code>.)</p>
''',
            "starter": "def safe_div(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return ...",
            "solution": "def safe_div(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return None",
            "check_code": "result = (safe_div(10, 2), safe_div(1, 0))",
            "hint": "Return None in the except branch.",
        },
        {
            "id": "m14_2",
            "title": "Catching specific errors",
            "provides": "Given: <code>data</code> = ['10', 'x', '5']",
            "setup": "data = ['10', 'x', '5']",
            "concept": '''
<p>Catch the <b>specific</b> exception you expect - not a blanket
<code>except:</code>, which would hide bugs. <code>int("x")</code> raises
<code>ValueError</code>; skip those and keep going.</p>
''',
            "example": '''total = 0
for s in ["3", "?", "4"]:
    try:
        total += int(s)
    except ValueError:
        pass
print(total)''',
            "instructions": '''
<p>Build <code>result</code>: a list of the integers parsed from
<code>data</code>, silently skipping any entry that is not a valid number (so
<code>[10, 5]</code>).</p>
''',
            "starter": "result = []\nfor s in data:\n    try:\n        ...\n    except ValueError:\n        pass\nresult",
            "solution": "result = []\nfor s in data:\n    try:\n        result.append(int(s))\n    except ValueError:\n        pass",
            "hint": "Try int(s) and append; on ValueError, pass.",
        },
        {
            "id": "m14_3",
            "title": "raise",
            "concept": '''
<p>Use <code>raise</code> to signal that something is wrong - better to fail
loudly at the source than to return a nonsense value.</p>
<pre>if x &lt; 0:
    raise ValueError("x must be non-negative")</pre>
''',
            "example": '''def must_be_even(n):
    if n % 2:
        raise ValueError("not even")
    return n
print(must_be_even(4))''',
            "instructions": '''
<p>Define <code>sqrt_checked(x)</code> that <code>raise</code>s a
<code>ValueError</code> when <code>x &lt; 0</code>, otherwise returns
<code>x ** 0.5</code>. (Checker confirms it returns 3.0 for 9 and raises for
-1.)</p>
''',
            "starter": "def sqrt_checked(x):\n    if x < 0:\n        raise ...\n    return x ** 0.5",
            "solution": 'def sqrt_checked(x):\n    if x < 0:\n        raise ValueError("negative")\n    return x ** 0.5',
            "check_code": "try:\n    sqrt_checked(-1)\n    raised = False\nexcept ValueError:\n    raised = True\nresult = (sqrt_checked(9.0), raised)",
            "hint": "raise ValueError(...) inside the if.",
        },
        {
            "id": "m14_4",
            "title": "Custom exceptions",
            "concept": '''
<p>Define your own exception type by subclassing <code>Exception</code>. It
makes failures self-documenting and lets callers catch exactly your case.</p>
<pre>class OutOfRange(Exception):
    pass</pre>
''',
            "example": '''class TooBig(Exception):
    pass
def check(n):
    if n > 100:
        raise TooBig(n)
    return n
print(check(50))''',
            "instructions": '''
<p>Define a custom exception <code>OutOfRange(Exception)</code> and a function
<code>check_prob(p)</code> that raises it when <code>p &lt; 0</code> or
<code>p &gt; 1</code>, otherwise returns <code>p</code>. (Checker: returns 0.3
for 0.3 and raises for 1.5.)</p>
''',
            "starter": "class OutOfRange(Exception):\n    pass\n\ndef check_prob(p):\n    if p < 0 or p > 1:\n        raise ...\n    return p",
            "solution": 'class OutOfRange(Exception):\n    pass\n\ndef check_prob(p):\n    if p < 0 or p > 1:\n        raise OutOfRange("bad probability")\n    return p',
            "check_code": "try:\n    check_prob(1.5)\n    raised = False\nexcept OutOfRange:\n    raised = True\nresult = (check_prob(0.3), raised)",
            "hint": "Subclass Exception with pass, then raise OutOfRange(...).",
        },
        {
            "id": "m14_5",
            "title": "else & finally",
            "concept": '''
<p>A <code>try</code> can have an <code>else</code> (runs only if no exception)
and a <code>finally</code> (always runs - for cleanup like closing a file).</p>
<pre>try:
    ...
except ValueError:
    ...      # on error
else:
    ...      # on success
finally:
    ...      # always</pre>
''',
            "example": '''def parse(s):
    log = []
    try:
        int(s)
    except ValueError:
        log.append("bad")
    else:
        log.append("good")
    finally:
        log.append("end")
    return log
print(parse("9"))''',
            "instructions": '''
<p>Define <code>attempt(x)</code> that builds a list <code>log</code>: try
<code>int(x)</code>; on <code>ValueError</code> append <code>"fail"</code>; in
<code>else</code> append <code>"ok"</code>; in <code>finally</code> append
<code>"done"</code>; return <code>log</code>. (Checker:
<code>(attempt("5"), attempt("x"))</code> =
<code>(["ok","done"], ["fail","done"])</code>.)</p>
''',
            "starter": 'def attempt(x):\n    log = []\n    try:\n        int(x)\n    except ValueError:\n        log.append("fail")\n    else:\n        ...\n    finally:\n        ...\n    return log',
            "solution": 'def attempt(x):\n    log = []\n    try:\n        int(x)\n    except ValueError:\n        log.append("fail")\n    else:\n        log.append("ok")\n    finally:\n        log.append("done")\n    return log',
            "check_code": 'result = (attempt("5"), attempt("x"))',
            "hint": "else runs on success, finally always runs.",
        },
        {
            "id": "m14_ch",
            "title": "Challenge · Safe mean",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> Averaging an empty list should not silently return nonsense.
Signal it with a custom exception, and provide a forgiving wrapper.</p>
<p>You will combine: a custom exception, <code>raise</code>, and
<code>try</code>/<code>except</code>.</p>
<p><b>Done when</b> <code>safe_mean([2,4,6])</code> is 4.0, and
<code>mean_or_zero([])</code> returns 0.0 (by catching the error).</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>EmptyError(Exception)</code>; <code>safe_mean(xs)</code> that
raises <code>EmptyError</code> when <code>xs</code> is empty else returns
<code>sum(xs)/len(xs)</code>; and <code>mean_or_zero(xs)</code> that returns
<code>safe_mean(xs)</code> but <code>0.0</code> if it raises
<code>EmptyError</code>.</p>
''',
            "starter": "class EmptyError(Exception):\n    pass\n\ndef safe_mean(xs):\n    if not xs:\n        raise ...\n    return sum(xs) / len(xs)\n\ndef mean_or_zero(xs):\n    try:\n        return safe_mean(xs)\n    except EmptyError:\n        return ...",
            "solution": 'class EmptyError(Exception):\n    pass\n\ndef safe_mean(xs):\n    if not xs:\n        raise EmptyError("empty")\n    return sum(xs) / len(xs)\n\ndef mean_or_zero(xs):\n    try:\n        return safe_mean(xs)\n    except EmptyError:\n        return 0.0',
            "check_code": "result = (safe_mean([2, 4, 6]), mean_or_zero([]))",
            "hint": "raise EmptyError when not xs; the wrapper catches it and returns 0.0.",
        },
    ],
})

MODULES.append({
    "id": "m15",
    "title": "15 · Files & Context Managers",
    "summary": "Read and write files safely with the with statement.",
    "lessons": [
        {
            "id": "m15_1",
            "title": "Writing a file",
            "provides": "Given: <code>tmp_path</code> - a fresh empty temp directory you can write into.",
            "setup": "import tempfile, os\ntmp_path = tempfile.mkdtemp()",
            "concept": '''
<p>Open a file with <code>with open(path, "w") as f:</code> - the
<code>with</code> block guarantees the file is closed afterwards, even if an
error occurs. <code>"w"</code> means write (and truncate).</p>
<pre>with open(path, "w") as f:
    f.write("hello")</pre>
<p>(<code>os.path.join</code> builds paths portably.)</p>
''',
            "example": '''import os
path = os.path.join(tmp_path, "demo.txt")
with open(path, "w") as f:
    f.write("written!")
print("wrote to", path)''',
            "instructions": '''
<p>Write the text <code>"hello"</code> to a file called
<code>"greeting.txt"</code> inside <code>tmp_path</code> (use
<code>os.path.join(tmp_path, "greeting.txt")</code>). The checker reads it back
and expects <code>"hello"</code>.</p>
''',
            "starter": 'import os\nwith open(os.path.join(tmp_path, "greeting.txt"), "w") as f:\n    f.write(...)',
            "solution": 'import os\nwith open(os.path.join(tmp_path, "greeting.txt"), "w") as f:\n    f.write("hello")',
            "check_code": 'import os\nwith open(os.path.join(tmp_path, "greeting.txt")) as f:\n    result = f.read()',
            "hint": 'Open in "w" mode and f.write("hello").',
        },
        {
            "id": "m15_2",
            "title": "Reading a file",
            "provides": "Given: <code>tmp_path</code> containing <code>data.txt</code> (3 lines).",
            "setup": "import tempfile, os\ntmp_path = tempfile.mkdtemp()\nwith open(os.path.join(tmp_path, 'data.txt'), 'w') as _f:\n    _f.write('line1\\nline2\\nline3')",
            "concept": '''
<p>Open without a mode (or <code>"r"</code>) to read. <code>f.read()</code>
returns the whole file as one string; <code>.splitlines()</code> breaks it into
a list without the newline characters.</p>
<pre>with open(path) as f:
    text = f.read()
lines = text.splitlines()</pre>
''',
            "example": '''import os
with open(os.path.join(tmp_path, "data.txt")) as f:
    print(f.read())''',
            "instructions": '''
<p>Read <code>data.txt</code> from <code>tmp_path</code> and build
<code>result</code> = a list of its lines without trailing newlines (so
<code>["line1", "line2", "line3"]</code>).</p>
''',
            "starter": 'import os\nwith open(os.path.join(tmp_path, "data.txt")) as f:\n    result = ...\nresult',
            "solution": 'import os\nwith open(os.path.join(tmp_path, "data.txt")) as f:\n    result = f.read().splitlines()',
            "hint": "f.read().splitlines() gives the lines without newlines.",
        },
        {
            "id": "m15_3",
            "title": "JSON",
            "provides": "Given: <code>tmp_path</code> - a fresh empty temp directory.",
            "setup": "import tempfile, os\ntmp_path = tempfile.mkdtemp()",
            "concept": '''
<p>The <code>json</code> module saves and loads structured data (dicts/lists) as
text - the default format for configs and APIs.</p>
<pre>import json
with open(path, "w") as f:
    json.dump(obj, f)        # write
with open(path) as f:
    obj = json.load(f)       # read</pre>
''',
            "example": '''import os, json
p = os.path.join(tmp_path, "x.json")
with open(p, "w") as f:
    json.dump([1, 2, 3], f)
with open(p) as f:
    print(json.load(f))''',
            "instructions": '''
<p>Write the dict <code>{"lr": 0.01, "epochs": 10}</code> to
<code>config.json</code> in <code>tmp_path</code> using <code>json.dump</code>.
The checker loads it back and expects that dict.</p>
''',
            "starter": 'import os, json\nconfig = {"lr": 0.01, "epochs": 10}\nwith open(os.path.join(tmp_path, "config.json"), "w") as f:\n    ...',
            "solution": 'import os, json\nconfig = {"lr": 0.01, "epochs": 10}\nwith open(os.path.join(tmp_path, "config.json"), "w") as f:\n    json.dump(config, f)',
            "check_code": 'import os, json\nwith open(os.path.join(tmp_path, "config.json")) as f:\n    result = json.load(f)',
            "hint": "json.dump(config, f) writes the dict as JSON.",
        },
        {
            "id": "m15_4",
            "title": "pathlib",
            "provides": "Given: <code>tmp_path</code> - a fresh empty temp directory.",
            "setup": "import tempfile\ntmp_path = tempfile.mkdtemp()",
            "concept": '''
<p><code>pathlib.Path</code> is the modern way to handle paths. Join with
<code>/</code>, and read/write text in one call.</p>
<pre>from pathlib import Path
p = Path(tmp_path) / "notes.txt"
p.write_text("hi")
p.read_text()       # 'hi'</pre>
''',
            "example": '''from pathlib import Path
p = Path(tmp_path) / "ex.txt"
p.write_text("example")
print(p.read_text())''',
            "instructions": '''
<p>Using <code>pathlib.Path</code>, write <code>"pi=3.14"</code> to
<code>notes.txt</code> in <code>tmp_path</code>, then read it back into
<code>result</code> (so <code>"pi=3.14"</code>).</p>
''',
            "starter": 'from pathlib import Path\np = Path(tmp_path) / "notes.txt"\np.write_text(...)\nresult = p.read_text()\nresult',
            "solution": 'from pathlib import Path\np = Path(tmp_path) / "notes.txt"\np.write_text("pi=3.14")\nresult = p.read_text()',
            "hint": "Path(tmp_path) / 'notes.txt', then write_text / read_text.",
        },
        {
            "id": "m15_5",
            "title": "Your own context manager",
            "concept": '''
<p>Any object with <code>__enter__</code> and <code>__exit__</code> works in a
<code>with</code> statement. <code>__enter__</code> runs at the top (its return
value is bound by <code>as</code>); <code>__exit__</code> runs on the way out -
even if an exception occurred.</p>
<pre>with Tracker() as t:
    ...        # between enter and exit</pre>
''',
            "example": '''class Quiet:
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
with Quiet():
    print("inside")''',
            "instructions": '''
<p>Define a class <code>Tracker</code> with a <code>log</code> list, where
<code>__enter__</code> appends <code>"enter"</code> and returns
<code>self</code>, and <code>__exit__(self, *args)</code> appends
<code>"exit"</code>. (Checker runs a <code>with</code> block that appends
<code>"body"</code>, expecting <code>["enter", "body", "exit"]</code>.)</p>
''',
            "starter": 'class Tracker:\n    def __init__(self):\n        self.log = []\n    def __enter__(self):\n        self.log.append("enter")\n        return self\n    def __exit__(self, *args):\n        ...',
            "solution": 'class Tracker:\n    def __init__(self):\n        self.log = []\n    def __enter__(self):\n        self.log.append("enter")\n        return self\n    def __exit__(self, *args):\n        self.log.append("exit")',
            "check_code": 't = Tracker()\nwith t as tr:\n    tr.log.append("body")\nresult = t.log',
            "hint": "__exit__ appends 'exit'; it runs automatically at the end of the with block.",
        },
        {
            "id": "m15_ch",
            "title": "Challenge · Config round-trip",
            "kind": "challenge",
            "provides": "Given: <code>tmp_path</code> - a fresh empty temp directory.",
            "setup": "import tempfile\ntmp_path = tempfile.mkdtemp()",
            "concept": '''
<p><b>The brief.</b> Persist a model spec to disk and load it straight back -
the save/restore cycle every experiment needs.</p>
<p>You will combine: <code>pathlib</code> and <code>json</code>.</p>
<p><b>Done when</b> <code>result</code> is the <code>"layers"</code> list read
back from the JSON file you wrote.</p>
''',
            "example": "",
            "instructions": '''
<p>Write the dict <code>{"name": "exp", "layers": [8, 4, 1]}</code> to
<code>model.json</code> in <code>tmp_path</code> (use <code>json.dumps</code> +
<code>Path.write_text</code>), read it back (<code>Path.read_text</code> +
<code>json.loads</code>), and set <code>result</code> = the value of
<code>"layers"</code> (so <code>[8, 4, 1]</code>).</p>
''',
            "starter": 'import json\nfrom pathlib import Path\ndata = {"name": "exp", "layers": [8, 4, 1]}\np = Path(tmp_path) / "model.json"\n# write, then read back, then pull out "layers"\nresult = ...\nresult',
            "solution": 'import json\nfrom pathlib import Path\ndata = {"name": "exp", "layers": [8, 4, 1]}\np = Path(tmp_path) / "model.json"\np.write_text(json.dumps(data))\nloaded = json.loads(p.read_text())\nresult = loaded["layers"]',
            "hint": "json.dumps to a string, write_text it; then read_text and json.loads; index ['layers'].",
        },
    ],
})

MODULES.append({
    "id": "m16",
    "title": "16 · Modules & Imports",
    "summary": "Reuse code from the standard library and your own files.",
    "lessons": [
        {
            "id": "m16_1",
            "title": "import",
            "concept": '''
<p>The standard library is huge - reach for it with <code>import</code>. After
<code>import math</code>, use its contents as <code>math.something</code>.</p>
<pre>import math
math.sqrt(144)     # 12.0</pre>
<p>You will also write your own modules: any <code>.py</code> file is a module,
and the <code>if __name__ == "__main__":</code> guard lets a file be both
imported <i>and</i> run as a script.</p>
''',
            "example": '''import math
print(math.pi)
print(math.factorial(5))''',
            "instructions": '''
<p>Import <code>math</code> and set <code>result = math.sqrt(144)</code>
(=12.0).</p>
''',
            "starter": "import math\nresult = ...\nresult",
            "solution": "import math\nresult = math.sqrt(144)",
            "hint": "math.sqrt(144).",
        },
        {
            "id": "m16_2",
            "title": "from ... import",
            "concept": '''
<p>Import specific names directly so you can use them unqualified:</p>
<pre>from math import sqrt, pi
sqrt(9)      # 3.0</pre>
''',
            "example": '''from math import gcd
print(gcd(12, 18))''',
            "instructions": '''
<p>Using <code>from math import factorial</code>, set
<code>result = factorial(5)</code> (=120).</p>
''',
            "starter": "from math import factorial\nresult = ...\nresult",
            "solution": "from math import factorial\nresult = factorial(5)",
            "hint": "After the import, call factorial(5) directly.",
        },
        {
            "id": "m16_3",
            "title": "import as",
            "concept": '''
<p>Alias a module with <code>as</code> to give it a short name. This is exactly
the <code>import numpy as np</code> / <code>import pandas as pd</code> convention
you will use constantly in ML.</p>
<pre>import math as m
m.pow(2, 10)     # 1024.0</pre>
''',
            "example": '''import statistics as stats
print(stats.median([3, 1, 2]))''',
            "instructions": '''
<p>Import <code>math</code> aliased as <code>m</code>, and set
<code>result = m.pow(2, 10)</code> (=1024.0).</p>
''',
            "starter": "import math as m\nresult = ...\nresult",
            "solution": "import math as m\nresult = m.pow(2, 10)",
            "hint": "m.pow(2, 10) returns a float.",
        },
        {
            "id": "m16_4",
            "title": "collections.Counter",
            "provides": "Given: <code>words</code> = ['a', 'b', 'a', 'c', 'a', 'b']",
            "setup": "words = ['a', 'b', 'a', 'c', 'a', 'b']",
            "concept": '''
<p>The <code>collections</code> module has powerful ready-made types.
<code>Counter</code> tallies items, and <code>.most_common(k)</code> returns the
top <code>k</code> as <code>(value, count)</code> pairs.</p>
<pre>from collections import Counter
Counter("banana").most_common(1)    # [('a', 3)]</pre>
''',
            "example": '''from collections import Counter
print(Counter([1, 1, 2, 3, 3, 3]))''',
            "instructions": '''
<p>Using <code>Counter</code>, build <code>result</code> = the single most
common entry in <code>words</code> as returned by <code>most_common(1)</code>
(so <code>[("a", 3)]</code>).</p>
''',
            "starter": "from collections import Counter\nresult = Counter(words).most_common(...)\nresult",
            "solution": "from collections import Counter\nresult = Counter(words).most_common(1)",
            "hint": "Counter(words).most_common(1).",
        },
        {
            "id": "m16_5",
            "title": "random & reproducibility",
            "concept": '''
<p>Randomness in ML must be <b>reproducible</b>. Seeding the generator with
<code>random.seed(n)</code> makes the "random" sequence identical every run -
essential for repeatable experiments.</p>
<pre>import random
random.seed(0)
random.randint(1, 6)    # same value every run</pre>
''',
            "example": '''import random
random.seed(42)
print(random.random())''',
            "instructions": '''
<p>Import <code>random</code>, seed it with <code>0</code>, then set
<code>result = random.randint(1, 6)</code>. (Because of the seed, your value will
match the reference exactly.)</p>
''',
            "starter": "import random\nrandom.seed(0)\nresult = ...\nresult",
            "solution": "import random\nrandom.seed(0)\nresult = random.randint(1, 6)",
            "hint": "Seed first, then random.randint(1, 6).",
        },
        {
            "id": "m16_ch",
            "title": "Challenge · Stdlib toolkit",
            "kind": "challenge",
            "provides": "Given: <code>samples</code> = [4, 8, 15, 16, 23, 42, 8, 16, 16]",
            "setup": "samples = [4, 8, 15, 16, 23, 42, 8, 16, 16]",
            "concept": '''
<p><b>The brief.</b> Profile a small sample using nothing but the standard
library: its most frequent value and its average.</p>
<p>You will combine: <code>collections.Counter</code>, arithmetic, and
<code>round</code>.</p>
<p><b>Done when</b> <code>result</code> is <code>(16, 16.44)</code> - the modal
value and the mean to 2 decimals.</p>
''',
            "example": "",
            "instructions": '''
<p>Build <code>result</code> = the tuple <code>(most_common_value, mean)</code>
where <code>most_common_value</code> is the single most frequent number in
<code>samples</code> (via <code>Counter</code>) and <code>mean</code> is the
average rounded to 2 decimal places.</p>
''',
            "starter": "from collections import Counter\n# most common value, and the mean rounded to 2dp\nresult = ...\nresult",
            "solution": "from collections import Counter\nmost = Counter(samples).most_common(1)[0][0]\nmean = round(sum(samples) / len(samples), 2)\nresult = (most, mean)",
            "hint": "Counter(samples).most_common(1)[0][0] is the modal value; round(sum/len, 2) is the mean.",
        },
    ],
})


MODULES.append({
    "id": "m17",
    "title": "17 · Decorators",
    "summary": "Functions that wrap functions - and how to read @-code.",
    "lessons": [
        {
            "id": "m17_1",
            "title": "Functions are objects",
            "concept": '''
<p>In Python functions are ordinary values: you can store them in variables, put
them in lists, and pass them to other functions. That is what makes
<code>sorted(key=...)</code> and decorators possible.</p>
<pre>def apply(f, x):
    return f(x)

apply(len, "hello")    # 5</pre>
''',
            "example": '''def shout(s):
    return s.upper()
fn = shout
print(fn("hi"))''',
            "instructions": '''
<p>Define <code>apply_twice(f, x)</code> that returns <code>f(f(x))</code>.
(Checker: <code>apply_twice(lambda n: n + 3, 10)</code> = 16.)</p>
''',
            "starter": "def apply_twice(f, x):\n    return ...",
            "solution": "def apply_twice(f, x):\n    return f(f(x))",
            "check_code": "result = apply_twice(lambda n: n + 3, 10)",
            "hint": "Call f on x, then call f on that: f(f(x)).",
        },
        {
            "id": "m17_2",
            "title": "Your first decorator",
            "concept": '''
<p>A <b>decorator</b> takes a function and returns a new function that wraps it -
adding behaviour without touching the original. The <code>@deco</code> line
above a <code>def</code> is shorthand for
<code>func = deco(func)</code>.</p>
<pre>def double_result(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) * 2
    return wrapper

@double_result
def add(a, b):
    return a + b</pre>
''',
            "example": '''def excited(func):
    def wrapper(*a, **k):
        return func(*a, **k) + "!"
    return wrapper

@excited
def greet(name):
    return "hi " + name
print(greet("Ada"))''',
            "instructions": '''
<p>Define a decorator <code>double_result</code> whose wrapper returns
<b>twice</b> the wrapped function's result, and apply it to <code>add(a, b)</code>.
(Checker: <code>add(3, 4)</code> = 14.)</p>
''',
            "starter": "def double_result(func):\n    def wrapper(*args, **kwargs):\n        return ...\n    return wrapper\n\n@double_result\ndef add(a, b):\n    return a + b",
            "solution": "def double_result(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs) * 2\n    return wrapper\n\n@double_result\ndef add(a, b):\n    return a + b",
            "check_code": "result = add(3, 4)",
            "hint": "The wrapper calls func(*args, **kwargs) and multiplies by 2.",
        },
        {
            "id": "m17_3",
            "title": "State on the wrapper",
            "concept": '''
<p>A wrapper can keep its own state - here, counting how many times the function
was called. (Storing it on the wrapper object keeps the example tiny;
real code often uses a closure variable or <code>functools.wraps</code> to
preserve the original's name.)</p>
<pre>def counted(func):
    def wrapper(*a, **k):
        wrapper.calls += 1
        return func(*a, **k)
    wrapper.calls = 0
    return wrapper</pre>
''',
            "example": '''def traced(func):
    def wrapper(*a, **k):
        wrapper.n += 1
        return func(*a, **k)
    wrapper.n = 0
    return wrapper
@traced
def f():
    return 1
f(); f()
print(f.n)''',
            "instructions": '''
<p>Define a decorator <code>counted</code> that adds a <code>.calls</code>
counter (starting at 0), incremented on each call. Apply it to
<code>ping()</code> which returns <code>"pong"</code>. (Checker calls
<code>ping()</code> twice, then checks <code>(ping(), ping.calls)</code> =
<code>("pong", 3)</code>.)</p>
''',
            "starter": 'def counted(func):\n    def wrapper(*args, **kwargs):\n        wrapper.calls += 1\n        return func(*args, **kwargs)\n    wrapper.calls = 0\n    return wrapper\n\n@counted\ndef ping():\n    return "pong"',
            "solution": 'def counted(func):\n    def wrapper(*args, **kwargs):\n        wrapper.calls += 1\n        return func(*args, **kwargs)\n    wrapper.calls = 0\n    return wrapper\n\n@counted\ndef ping():\n    return "pong"',
            "check_code": "ping()\nping()\nresult = (ping(), ping.calls)",
            "hint": "Increment wrapper.calls before delegating; initialise wrapper.calls = 0 before returning.",
        },
        {
            "id": "m17_4",
            "title": "Decorators with arguments",
            "concept": '''
<p>Decorators can take arguments by adding one more layer - a function that
<i>returns</i> a decorator. This is the shape behind
<code>@app.route("/path")</code> and <code>@pytest.mark.parametrize(...)</code>.</p>
<pre>def repeat(n):
    def deco(func):
        def wrapper(*a, **k):
            return [func(*a, **k) for _ in range(n)]
        return wrapper
    return deco

@repeat(3)
def greet():
    return "hi"</pre>
''',
            "example": '''def times(n):
    def deco(func):
        def wrapper(*a, **k):
            return func(*a, **k) * n
        return wrapper
    return deco
@times(5)
def two():
    return 2
print(two())''',
            "instructions": '''
<p>Define <code>repeat(n)</code> - a decorator factory whose wrapper calls the
function <code>n</code> times and returns the results in a list - and apply
<code>@repeat(3)</code> to <code>greet()</code> returning <code>"hi"</code>.
(Checker: <code>greet()</code> = <code>["hi", "hi", "hi"]</code>.)</p>
''',
            "starter": 'def repeat(n):\n    def deco(func):\n        def wrapper(*args, **kwargs):\n            return [... for _ in range(n)]\n        return wrapper\n    return deco\n\n@repeat(3)\ndef greet():\n    return "hi"',
            "solution": 'def repeat(n):\n    def deco(func):\n        def wrapper(*args, **kwargs):\n            return [func(*args, **kwargs) for _ in range(n)]\n        return wrapper\n    return deco\n\n@repeat(3)\ndef greet():\n    return "hi"',
            "check_code": "result = greet()",
            "hint": "Three layers: repeat(n) -> deco(func) -> wrapper; the wrapper builds a list of n calls.",
        },
        {
            "id": "m17_ch",
            "title": "Challenge · Memoize",
            "kind": "challenge",
            "concept": '''
<p><b>The brief.</b> Caching expensive results is everywhere in ML
(feature computation, lookups). Build a <code>memoize</code> decorator that
remembers results per argument - a hand-rolled
<code>functools.lru_cache</code>.</p>
<p>You will combine: a closure holding a dict cache, and a decorator.</p>
<p><b>Done when</b> repeated calls reuse the cache: with the call counter
provided, computing <code>square(4)</code>, <code>square(4)</code>,
<code>square(5)</code> runs the body only <b>twice</b>.</p>
''',
            "example": "",
            "instructions": '''
<p>Define <code>memoize(func)</code> that caches results in a dict keyed by the
argument <code>n</code>, returning the cached value on repeat calls. The
<code>square</code> function (with its body counter) is provided. (Checker:
after square(4), square(4), square(5), <code>(square(4), calls["n"])</code> =
<code>(16, 2)</code>.)</p>
''',
            "starter": 'def memoize(func):\n    cache = {}\n    def wrapper(n):\n        if n not in cache:\n            ...\n        return cache[n]\n    return wrapper\n\ncalls = {"n": 0}\n\n@memoize\ndef square(n):\n    calls["n"] += 1\n    return n * n',
            "solution": 'def memoize(func):\n    cache = {}\n    def wrapper(n):\n        if n not in cache:\n            cache[n] = func(n)\n        return cache[n]\n    return wrapper\n\ncalls = {"n": 0}\n\n@memoize\ndef square(n):\n    calls["n"] += 1\n    return n * n',
            "check_code": 'square(4)\nsquare(4)\nsquare(5)\nresult = (square(4), calls["n"])',
            "hint": "On a miss, compute cache[n] = func(n); always return cache[n].",
        },
    ],
})

MODULES.append({
    "id": "m18",
    "title": "18 · NumPy Thinking",
    "summary": "Array math and broadcasting - the leap from loops to ML.",
    "lessons": [
        {
            "id": "m18_1",
            "title": "Arrays vs lists",
            "provides": "Uses NumPy - start with <code>import numpy as np</code>.",
            "concept": '''
<p>A NumPy <b>array</b> holds numbers in a fixed-type, contiguous block, and
math applies to <b>every element at once</b> - no loop, much faster. This
"vectorised" style is the foundation of all numerical ML.</p>
<pre>import numpy as np
a = np.array([1, 2, 3])
a * 10        # array([10, 20, 30])</pre>
''',
            "example": '''import numpy as np
a = np.array([1, 2, 3, 4])
print(a + 100)''',
            "instructions": '''
<p>Make a NumPy array from <code>[1, 2, 3, 4]</code> and set <code>result</code>
= that array multiplied by 10 (so <code>array([10, 20, 30, 40])</code>).</p>
''',
            "starter": "import numpy as np\na = np.array([1, 2, 3, 4])\nresult = ...\nresult",
            "solution": "import numpy as np\na = np.array([1, 2, 3, 4])\nresult = a * 10",
            "hint": "a * 10 multiplies every element - no loop needed.",
        },
        {
            "id": "m18_2",
            "title": "Elementwise & scalars",
            "provides": "Uses NumPy - start with <code>import numpy as np</code>.",
            "concept": '''
<p>Operations between arrays are elementwise, and a scalar is
<b>broadcast</b> to every element. So scaling a whole feature vector is one
expression.</p>
<pre>prices * 0.9        # 10% off everything</pre>
''',
            "example": '''import numpy as np
print(np.array([1.0, 2.0, 3.0]) ** 2)''',
            "instructions": '''
<p>Given <code>prices = np.array([100.0, 200.0, 50.0])</code>, set
<code>result</code> = the prices after a 10% discount (multiply by 0.9), so
<code>array([90., 180., 45.])</code>.</p>
''',
            "starter": "import numpy as np\nprices = np.array([100.0, 200.0, 50.0])\nresult = ...\nresult",
            "solution": "import numpy as np\nprices = np.array([100.0, 200.0, 50.0])\nresult = prices * 0.9",
            "hint": "prices * 0.9.",
        },
        {
            "id": "m18_3",
            "title": "Broadcasting",
            "provides": "Uses NumPy - start with <code>import numpy as np</code>.",
            "concept": '''
<p><b>Broadcasting</b> lets arrays of different (but compatible) shapes combine.
A 1-D row is stretched across every row of a 2-D array - exactly how you add a
bias vector to a batch of samples.</p>
<pre>matrix (2x3) + row (3,)   # row added to each of the 2 rows</pre>
''',
            "example": '''import numpy as np
m = np.array([[1, 1], [2, 2]])
print(m + np.array([10, 20]))''',
            "instructions": '''
<p>Given <code>a = np.array([[1, 2, 3], [4, 5, 6]])</code> and
<code>b = np.array([10, 20, 30])</code>, set <code>result = a + b</code> (so
<code>[[11, 22, 33], [14, 25, 36]]</code>).</p>
''',
            "starter": "import numpy as np\na = np.array([[1, 2, 3], [4, 5, 6]])\nb = np.array([10, 20, 30])\nresult = ...\nresult",
            "solution": "import numpy as np\na = np.array([[1, 2, 3], [4, 5, 6]])\nb = np.array([10, 20, 30])\nresult = a + b",
            "hint": "a + b - b is broadcast across both rows.",
        },
        {
            "id": "m18_4",
            "title": "Axes",
            "provides": "Uses NumPy - start with <code>import numpy as np</code>.",
            "concept": '''
<p>Reductions like <code>sum</code> and <code>mean</code> take an
<code>axis</code>. <code>axis=0</code> collapses <b>rows</b> (giving a result per
column); <code>axis=1</code> collapses <b>columns</b> (per row). Picking the
right axis is half of working with batches of data.</p>
<pre>m.sum(axis=0)    # column totals
m.sum(axis=1)    # row totals</pre>
''',
            "example": '''import numpy as np
m = np.array([[1, 2], [3, 4]])
print(m.sum(axis=0), m.sum(axis=1))''',
            "instructions": '''
<p>Given <code>m = np.array([[1, 2, 3], [4, 5, 6]])</code>, set
<code>result</code> = the <b>column sums</b> (sum along <code>axis=0</code>), so
<code>array([5, 7, 9])</code>.</p>
''',
            "starter": "import numpy as np\nm = np.array([[1, 2, 3], [4, 5, 6]])\nresult = m.sum(axis=...)\nresult",
            "solution": "import numpy as np\nm = np.array([[1, 2, 3], [4, 5, 6]])\nresult = m.sum(axis=0)",
            "hint": "axis=0 collapses the rows, leaving one number per column.",
        },
        {
            "id": "m18_5",
            "title": "Boolean masking",
            "provides": "Uses NumPy - start with <code>import numpy as np</code>.",
            "concept": '''
<p>Comparing an array gives a boolean array, and indexing with it keeps the
<code>True</code> positions - vectorised filtering, no loop.</p>
<pre>arr[arr &gt; 4]      # only elements above 4</pre>
''',
            "example": '''import numpy as np
a = np.array([1, 5, 2, 8])
print(a[a >= 5])''',
            "instructions": '''
<p>Given <code>arr = np.array([3, 8, 1, 9, 4])</code>, set <code>result</code> =
the elements <b>greater than 4</b> (so <code>array([8, 9])</code>).</p>
''',
            "starter": "import numpy as np\narr = np.array([3, 8, 1, 9, 4])\nresult = arr[...]\nresult",
            "solution": "import numpy as np\narr = np.array([3, 8, 1, 9, 4])\nresult = arr[arr > 4]",
            "hint": "arr[arr > 4].",
        },
        {
            "id": "m18_6",
            "title": "reshape",
            "provides": "Uses NumPy - start with <code>import numpy as np</code>.",
            "concept": '''
<p><code>reshape</code> reorganises the same data into a new shape (rows x
columns). <code>np.arange(n)</code> makes <code>0..n-1</code>. Reshaping is
constant in ML - flattening images, batching, etc.</p>
<pre>np.arange(6).reshape(2, 3)
# [[0, 1, 2],
#  [3, 4, 5]]</pre>
''',
            "example": '''import numpy as np
print(np.arange(12).reshape(3, 4))''',
            "instructions": '''
<p>Set <code>result</code> = the numbers <code>0..5</code> arranged as a
<b>2x3</b> array (use <code>np.arange</code> and <code>reshape</code>), so
<code>[[0, 1, 2], [3, 4, 5]]</code>.</p>
''',
            "starter": "import numpy as np\nresult = np.arange(6).reshape(...)\nresult",
            "solution": "import numpy as np\nresult = np.arange(6).reshape(2, 3)",
            "hint": "np.arange(6).reshape(2, 3).",
        },
        {
            "id": "m18_ch",
            "title": "Challenge · Standardise a feature",
            "kind": "challenge",
            "provides": "Uses NumPy - start with <code>import numpy as np</code>.",
            "concept": '''
<p><b>The grand finale.</b> Standardising (z-scoring) a feature - subtract the
mean, divide by the standard deviation - is one of the most common preprocessing
steps in ML. In NumPy it is a single vectorised line; in plain-Python loop style
it would be a dozen. That contrast <i>is</i> the journey from physics scripts to
ML code.</p>
<p>You will combine: array creation, <code>.mean()</code>, <code>.std()</code>,
and broadcasting.</p>
<p><b>Done when</b> <code>result</code> is the standardised array
<code>(x - mean) / std</code>.</p>
''',
            "example": "",
            "instructions": '''
<p>Given <code>x = np.array([2.0, 4.0, 6.0, 8.0])</code>, set <code>result</code>
= the standardised values <code>(x - x.mean()) / x.std()</code> - one
vectorised expression, no loop.</p>
''',
            "starter": "import numpy as np\nx = np.array([2.0, 4.0, 6.0, 8.0])\nresult = ...\nresult",
            "solution": "import numpy as np\nx = np.array([2.0, 4.0, 6.0, 8.0])\nresult = (x - x.mean()) / x.std()",
            "hint": "(x - x.mean()) / x.std() - subtraction and division broadcast across the array.",
        },
    ],
})


def lesson_index(modules):
    idx = {}
    for module in modules:
        for lesson in module["lessons"]:
            idx[lesson["id"]] = lesson
    return idx
